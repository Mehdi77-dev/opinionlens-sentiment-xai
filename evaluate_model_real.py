import pandas as pd
import numpy as np
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from sklearn.metrics import confusion_matrix, f1_score, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import os

def evaluate_and_generate_visuals():
    print("Démarrage de l'évaluation réelle du modèle optimisé...")
    
    # 1. Chargement du modèle et du tokenizer
    model_path = "models/sentiment_model"
    tokenizer = AutoTokenizer.from_pretrained(model_path)
    model = AutoModelForSequenceClassification.from_pretrained(model_path)
    model.eval()
    
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    
    # 2. Chargement des données
    df = pd.read_csv("cleaned_reviews.csv")
    df = df.dropna(subset=['cleaned_text'])
    
    def map_rating(rating):
        if rating in [1, 2]: return 0
        elif rating == 3:    return 1
        else:                return 2
    df['label'] = df['rating'].apply(map_rating)
    
    # On prend un échantillon de test (20% comme pendant l'entraînement)
    from sklearn.model_selection import train_test_split
    _, test_df = train_test_split(df, test_size=0.20, random_state=42, stratify=df['label'])
    
    print(f"Évaluation sur {len(test_df)} avis...")
    
    # 3. Inférence
    all_preds = []
    all_labels = test_df['label'].tolist()
    texts = test_df['cleaned_text'].tolist()
    
    # Par batch pour éviter de saturer la RAM
    batch_size = 32
    for i in range(0, len(texts), batch_size):
        batch_texts = texts[i:i+batch_size]
        inputs = tokenizer(batch_texts, padding=True, truncation=True, max_length=128, return_tensors="pt").to(device)
        
        with torch.no_grad():
            outputs = model(**inputs)
            preds = torch.argmax(outputs.logits, dim=-1).cpu().numpy()
            all_preds.extend(preds)
            
    # 4. Calcul des métriques
    f1 = f1_score(all_labels, all_preds, average='macro')
    acc = accuracy_score(all_labels, all_preds)
    print(f"RÉSULTATS RÉELS : F1-Macro = {f1:.4f}, Accuracy = {acc:.4f}")
    
    # 5. Génération de la Matrice de Confusion
    cm = confusion_matrix(all_labels, all_preds)
    cm_perc = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis] * 100
    labels_names = ['Négatif', 'Neutre', 'Positif']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax1, xticklabels=labels_names, yticklabels=labels_names)
    ax1.set_title('Matrice de confusion (Absolue)', fontweight='bold')
    
    sns.heatmap(cm_perc, annot=True, fmt='.1f', cmap='Blues', ax=ax2, xticklabels=labels_names, yticklabels=labels_names)
    ax2.set_title('Matrice de confusion (%)', fontweight='bold')
    
    plt.tight_layout()
    os.makedirs('visuals', exist_ok=True)
    plt.savefig("visuals/confusion_matrix_report.png", dpi=300)
    print("Graphique sauvegardé dans visuals/confusion_matrix_report.png")

if __name__ == "__main__":
    evaluate_and_generate_visuals()
