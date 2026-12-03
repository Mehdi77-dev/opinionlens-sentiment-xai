import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import f1_score, accuracy_score
from sklearn.utils.class_weight import compute_class_weight
import torch
from torch import nn
from datasets import Dataset
from transformers import (
    AutoTokenizer, 
    AutoModelForSequenceClassification, 
    TrainingArguments, 
    Trainer,
    EarlyStoppingCallback
)
import os

# ============================================================
# 1. PRÉPARATION DES DONNÉES (SANS LEMMATISATION)
# ============================================================
def prepare_data(file_path="cleaned_reviews.csv"):
    print(f"Chargement des données depuis {file_path}...")
    df = pd.read_csv(file_path)
    
    # On utilise 'cleaned_text' (nettoyé mais PAS lemmatisé)
    # CamemBERT a besoin de la syntaxe complète pour être performant
    df = df.dropna(subset=['cleaned_text'])
    df = df[df['cleaned_text'].str.strip() != '']
    
    def map_rating(rating):
        if rating in [1, 2]: return 0  # Négatif
        elif rating == 3:    return 1  # Neutre
        else:                return 2  # Positif
            
    df['label'] = df['rating'].apply(map_rating)
    print(f"Distribution des classes :\n{df['label'].value_counts(normalize=True)*100}")
    
    return df

# ============================================================
# 2. CUSTOM TRAINER AVEC POIDS DE CLASSES (CLASS WEIGHTS)
# ============================================================
class CustomTrainer(Trainer):
    def __init__(self, class_weights, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.class_weights = class_weights

    def compute_loss(self, model, inputs, return_outputs=False, **kwargs):
        labels = inputs.get("labels")
        # Forward pass
        outputs = model(**inputs)
        logits = outputs.get("logits")
        # Application de la CrossEntropyLoss avec les poids calculés
        loss_fct = nn.CrossEntropyLoss(weight=self.class_weights)
        loss = loss_fct(logits.view(-1, self.model.config.num_labels), labels.view(-1))
        return (loss, outputs) if return_outputs else loss

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    f1 = f1_score(labels, predictions, average='macro')
    acc = accuracy_score(labels, predictions)
    return {'accuracy': acc, 'f1': f1}

# ============================================================
# 3. PIPELINE D'ENTRAÎNEMENT OPTIMISÉ
# ============================================================
def run_sentiment_modeling():
    print("DEMARRAGE DE LA PHASE 3A OPTIMISEE : Objectif F1 > 0.78")
    
    df = prepare_data()
    
    # Calcul des Class Weights pour gérer l'imbalance
    labels_unique = np.unique(df['label'])
    weights = compute_class_weight(
        class_weight='balanced',
        classes=labels_unique,
        y=df['label']
    )
    class_weights = torch.tensor(weights, dtype=torch.float).to("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Poids des classes calculés : {weights}")

    train_df, test_df = train_test_split(
        df, test_size=0.20, random_state=42, stratify=df['label']
    )
    
    model_name = "cmarkea/distilcamembert-base"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    
    def tokenize_function(examples):
        return tokenizer(examples['cleaned_text'], padding="max_length", truncation=True, max_length=128)
    
    train_dataset = Dataset.from_pandas(train_df[['cleaned_text', 'label']]).map(tokenize_function, batched=True)
    test_dataset = Dataset.from_pandas(test_df[['cleaned_text', 'label']]).map(tokenize_function, batched=True)
    
    model = AutoModelForSequenceClassification.from_pretrained(model_name, num_labels=3)
    
    training_args = TrainingArguments(
        output_dir="./results_sentiment_opti",
        eval_strategy="epoch",
        save_strategy="epoch",
        learning_rate=2e-5, # LR bas pour la stabilité
        per_device_train_batch_size=16, 
        per_device_eval_batch_size=16,
        num_train_epochs=4, # Entraînement plus long
        weight_decay=0.01,
        load_best_model_at_end=True, # Sauvegarde du meilleur modèle
        metric_for_best_model="f1",
        logging_dir='./logs',
        report_to="none"
    )
    
    trainer = CustomTrainer(
        class_weights=class_weights,
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=test_dataset,
        compute_metrics=compute_metrics,
        callbacks=[EarlyStoppingCallback(early_stopping_patience=2)]
    )
    
    print("\nLancement de l'entraînement avec CustomTrainer...")
    trainer.train()
    
    # Sauvegarde
    output_model_dir = "models/sentiment_model"
    os.makedirs(output_model_dir, exist_ok=True)
    trainer.save_model(output_model_dir)
    tokenizer.save_pretrained(output_model_dir)
    print(f"Modèle optimisé sauvegardé dans : {output_model_dir}")

if __name__ == "__main__":
    run_sentiment_modeling()
