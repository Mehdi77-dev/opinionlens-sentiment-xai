"""
=============================================================================
Phase 3C - Explicabilite du Modele (SHAP) - Version Interactive
=============================================================================
"""

import os
import sys
import shap
import pandas as pd
import numpy as np
import json
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import matplotlib.pyplot as plt

# Force UTF-8 pour la console Windows
sys.stdout.reconfigure(encoding='utf-8')

# -- Configuration --
MODEL_DIR = "models/sentiment_model"
DATA_PATH = "cleaned_reviews.csv"
OUTPUT_DIR = "visuals"

def load_pipeline():
    print("=" * 60)
    print("PHASE 3C : Explicabilite du Modele (SHAP)")
    print("=" * 60)
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
    model.config.id2label = {0: "Negatif", 1: "Neutre", 2: "Positif"}
    model.config.label2id = {"Negatif": 0, "Neutre": 1, "Positif": 2}
    return pipeline("text-classification", model=model, tokenizer=tokenizer, top_k=None, truncation=True, max_length=128)

def sample_reviews(n_per_class=2):
    df = pd.read_csv(DATA_PATH)
    df = df.dropna(subset=['review_text'])
    np.random.seed(42)
    neg = df[df['rating'] == 1].sample(n=n_per_class, random_state=42)
    neu = df[df['rating'] == 3].sample(n=1, random_state=42)
    pos = df[df['rating'] == 5].sample(n=n_per_class, random_state=42)
    sample = pd.concat([neg, neu, pos], ignore_index=True)
    sample['review_text'] = sample['review_text'].apply(lambda x: x[:300])
    return sample

def compute_shap_values(clf_pipeline, texts):
    explainer = shap.Explainer(clf_pipeline)
    return explainer(texts)

def save_shap_assets(shap_values, sample_df):
    print("\n[4/4] Generation des graphiques Matplotlib & Metadonnees...")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    plt.rcParams['font.family'] = 'sans-serif'
    
    metadata = []

    # 1. Generation des Waterfall Plots pour chaque avis
    for i in range(len(sample_df)):
        try:
            plt.figure(figsize=(10, 6))
            # On explique la classe 'Positif'
            shap.plots.waterfall(shap_values[i, :, "Positif"], show=False)
            plt.title("") # Titre vide pour eviter les doublons avec Streamlit
            plt.gcf().patch.set_alpha(0)
            plt.tight_layout()
            img_path = f"visuals/shap_waterfall_{i}.png"
            plt.savefig(img_path, transparent=True, dpi=150)
            plt.close()
            
            # Stockage des infos pour Streamlit
            metadata.append({
                "id": i,
                "text": sample_df.iloc[i]['review_text'],
                "rating": int(sample_df.iloc[i]['rating']),
                "image": img_path
            })
            print(f"   [OK] Waterfall {i} sauvegarde.")
        except Exception as e:
            print(f"   [!] Erreur Waterfall {i}: {e}")

    # 2. Global Bar Chart
    try:
        plt.figure(figsize=(10, 6))
        shap.plots.bar(shap_values[:, :, "Positif"], max_display=10, show=False)
        plt.title("") 
        plt.gcf().patch.set_alpha(0)
        plt.tight_layout()
        plt.savefig("visuals/shap_global_bar.png", transparent=True, dpi=150)
        plt.close()
        print("   [OK] Global Bar chart sauvegarde.")
    except Exception as e:
        print(f"   [!] Erreur Bar Chart : {e}")

    # 3. Sauvegarde des metadonnees JSON
    with open("visuals/shap_meta.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=4)
    print("   [OK] Metadonnees sauvegardees -> visuals/shap_meta.json")

def main():
    clf_pipeline = load_pipeline()
    sample_df = sample_reviews()
    shap_values = compute_shap_values(clf_pipeline, sample_df['review_text'].tolist())
    save_shap_assets(shap_values, sample_df)
    print("\n[DONE] PHASE 3C TERMINEE")

if __name__ == "__main__":
    main()
