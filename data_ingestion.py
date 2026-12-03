import pandas as pd
from datasets import load_dataset

def load_huggingface_data(num_samples=15000):
    """
    Télécharge et formate le dataset amazon_reviews_multi en français.
    """
    print(f"Telechargement des {num_samples} premiers avis depuis Hugging Face...")
    
    # 1. Chargement du dataset via Hugging Face (split train, langue française)
    # L'original 'amazon_reviews_multi' étant désactivé, on utilise le miroir 'mteb'.
    # IMPORTANT : Les données MTEB sont triées par note ! Il faut charger tout le 'train',
    # le mélanger (shuffle), puis sélectionner nos 15 000 lignes pour avoir un jeu équilibré.
    dataset = load_dataset("mteb/amazon_reviews_multi", "fr", split="train")
    dataset = dataset.shuffle(seed=42).select(range(num_samples))
    
    # 2. Conversion en DataFrame Pandas
    df_main = dataset.to_pandas()
    
    # 3. Sélection et renommage des colonnes pertinentes
    # Le dataset mteb contient 'text' (avis) et 'label' (note de 0 à 4)
    # On ajoute une catégorie factice pour maintenir la structure demandée si besoin
    df_main['category'] = 'inconnue'  # Le miroir MTEB ne contient pas les catégories
    df_main['rating'] = df_main['label'] + 1  # Ajustement des notes de 1 à 5
    
    columns_mapping = {
        'text': 'review_text',
        'rating': 'rating',
        'category': 'category'
    }
    
    df_main = df_main[list(columns_mapping.keys())].rename(columns=columns_mapping)
    
    print("\nChargement termine !")
    return df_main

if __name__ == "__main__":
    # Exécution de la fonction
    df_main = load_huggingface_data(15000)
    
    # 4. Vérification de la structure et de la qualité des données
    print("\n--- Informations sur le DataFrame ---")
    df_main.info()
    
    print("\n--- Distribution des notes (rating) ---")
    # value_counts(normalize=True) permet de voir la proportion de chaque classe, c'est très utile en Machine Learning
    distribution = df_main['rating'].value_counts().sort_index()
    distribution_pct = df_main['rating'].value_counts(normalize=True).sort_index() * 100
    
    stats_df = pd.DataFrame({
        'Nombre': distribution,
        'Pourcentage (%)': distribution_pct.round(2)
    })
    print(stats_df)
