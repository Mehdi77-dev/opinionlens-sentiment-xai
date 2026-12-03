import pandas as pd
from bertopic import BERTopic
from umap import UMAP
import os

def run_bertopic_modeling():
    print("DEMARRAGE DE LA PHASE 3B : Modélisation Non-Supervisée (BERTopic)")
    
    # 1. Création des dossiers de sortie
    os.makedirs('data', exist_ok=True)
    os.makedirs('visuals', exist_ok=True)
    
    # 2. Chargement des données
    file_path = "cleaned_reviews.csv"
    print(f"Chargement des donnees depuis {file_path}...")
    
    if not os.path.exists(file_path):
        print(f"Erreur : Le fichier {file_path} est introuvable. As-tu bien exécuté la Phase 2 ?")
        return
        
    df = pd.read_csv(file_path)
    
    # Sécurité : Suppression des lignes vides (NaN ou chaînes vides)
    df['cleaned_text'] = df['cleaned_text'].replace('', pd.NA)
    df = df.dropna(subset=['cleaned_text'])
    
    docs = df['cleaned_text'].tolist()
    print(f"-> {len(docs)} avis prêts pour le Topic Modeling.")
    
    # 3. Configuration UMAP Anti-Crash (Optimisation RAM)
    # L'argument low_memory=True est crucial pour éviter l'OOM (Out Of Memory) pendant que CamemBERT tourne.
    print("\nConfiguration de UMAP (Mode Low Memory activé)...")
    umap_model = UMAP(
        n_neighbors=15, 
        n_components=5, 
        min_dist=0.0, 
        metric='cosine', 
        low_memory=True,
        random_state=42 # Pour la reproductibilité des clusters
    )
    
    # 4. Initialisation de BERTopic
    # Modèle multilingue léger et limitation à 20 thèmes pour la clarté métier.
    embedding_model = "paraphrase-multilingual-MiniLM-L12-v2"
    print(f"\nInitialisation de BERTopic avec le modèle d'embedding : {embedding_model}")
    print("Limitation stricte à 20 thèmes maximum (nr_topics=20).")
    
    topic_model = BERTopic(
        embedding_model=embedding_model,
        umap_model=umap_model,
        nr_topics=20,
        language="multilingual",
        calculate_probabilities=False # Désactivé pour économiser de la RAM
    )
    
    # 5. Entraînement du modèle
    print("\nLancement de l'apprentissage des thèmes (Fit & Transform)... Cela prend quelques minutes.")
    topics, _ = topic_model.fit_transform(docs)
    
    # 6. Extraction des Mots-Clés pour chaque thème
    print("\nExtraction des labels métier pour chaque avis...")
    # On crée un dictionnaire qui associe chaque numéro de topic à ses mots clés (top 3 mots)
    topic_labels = topic_model.generate_topic_labels(nr_words=3, topic_prefix=False, word_length=15, separator=" - ")
    topic_model.set_topic_labels(topic_labels)
    
    # Mapping pour obtenir le nom complet du topic pour chaque avis
    df['Topic'] = topics
    df['Topic_Name'] = df['Topic'].apply(lambda t: topic_labels[t + topic_model._outliers] if t != -1 else "Avis Non Classé (Outlier)")
    
    # 7. Sauvegarde du DataFrame enrichi
    output_data_path = "data/reviews_with_topics.csv"
    df.to_csv(output_data_path, index=False, encoding="utf-8")
    print(f"\nSauvegarde reussie ! Les donnees enrichies se trouvent dans : {output_data_path}")
    
    # 8. Visualisation Interactive (Plotly)
    print("\nGeneration du graphique interactif des Barcharts (Mots-cles par Theme)...")
    fig = topic_model.visualize_barchart(top_n_topics=20) 
    
    # Export HTML (Interactif pour Dashboard)
    output_html_path = "visuals/barchart.html"
    fig.write_html(output_html_path)
    
    # Export JSON (Pour affichage natif Streamlit avec Fullscreen)
    import plotly.io as pio
    pio.write_json(fig, "visuals/barchart.json")
    print(f"Visualisation JSON exportee pour le dashboard : visuals/barchart.json")
    
    # Export PNG (Statique pour Rapport LaTeX)
    # Note : Nécessite 'kaleido' installé. Si kaleido manque, on peut utiliser fig.write_image ou une capture.
    try:
        output_png_path = "visuals/topic_barchart.png"
        fig.write_image(output_png_path, width=1200, height=800)
        print(f"Visualisation PNG exportee avec succes dans : {output_png_path}")
    except Exception as e:
        print(f"Note : L'export PNG a echoue (manque peut-etre 'kaleido'). Pas de panique, le HTML est la !")
    
    print("\nModélisation Phase 3B terminée avec succès !")
    print("\nAperçu du résultat métier :")
    print(df[['review_text', 'Topic', 'Topic_Name']].head(5))

if __name__ == "__main__":
    run_bertopic_modeling()
