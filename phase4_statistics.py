import pandas as pd
import scipy.stats as stats
import plotly.express as px
import os

def run_statistics():
    print("DEMARRAGE DE LA PHASE 4 : Validation Statistique (Test du Chi-2)")
    
    file_path = "data/reviews_with_topics.csv"
    if not os.path.exists(file_path):
        print(f"Erreur : Le fichier {file_path} n'existe pas encore. Laisse la Phase 3B se terminer !")
        return
        
    print(f"Chargement des donnees : {file_path}")
    df = pd.read_csv(file_path)
    
    # 1. Exclusion des outliers (Topic -1)
    print("Exclusion du Topic -1 (Avis non classes / Outliers)...")
    df_clean = df[df['Topic'] != -1].copy()
    print(f"-> {len(df_clean)} avis conserves pour l'analyse statistique.")
    
    # 2. Matrice de Cooccurrence
    print("\nGeneration du tableau croise dynamique (Topic_Name vs Rating)...")
    contingency_table = pd.crosstab(df_clean['Topic_Name'], df_clean['rating'])
    
    # 3. Test Statistique (Chi-2)
    print("\nCalcul du test statistique du Chi-Deux (Independance entre Themes et Notes)...")
    chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)
    
    print(f"-> p-value obtenue : {p_value:.3e}")
    if p_value < 0.05:
        print("CONCLUSION : La p-value est < 0.05. La relation est STATISTIQUEMENT SIGNIFICATIVE.")
        print("Cela prouve mathematiquement que certains themes impactent directement la satisfaction client.")
    else:
        print("CONCLUSION : La p-value est >= 0.05. La relation n'est pas significative.")
        
    # 4. Extraction des Pain Points
    print("\nCalcul de la note moyenne pour chaque theme...")
    topic_scores = df_clean.groupby(['Topic', 'Topic_Name']).agg(
        Note_Moyenne=('rating', 'mean'),
        Nombre_Avis=('rating', 'count')
    ).reset_index()
    
    # Tri par note croissante (pour voir les pires en premier)
    topic_scores = topic_scores.sort_values(by='Note_Moyenne')
    
    pain_points = topic_scores[topic_scores['Note_Moyenne'] < 3.0]
    
    print("\n=== POINTS DE FRICTION (PAIN POINTS) IDENTIFIES ===")
    if not pain_points.empty:
        for idx, row in pain_points.iterrows():
            # [ALERTE] remplace l'emoji pour eviter les crashs d'encodage Windows
            print(f"[ALERTE] Theme : {row['Topic_Name']} | Note Moyenne : {row['Note_Moyenne']:.2f} ({row['Nombre_Avis']} avis)")
    else:
        print("Aucun theme n'a une note moyenne strictement inferieure a 3.0. Bravo a l'entreprise !")
        
    # 5. Sauvegarde des donnees pour le Dashboard
    output_scores_path = "data/topic_scores.csv"
    topic_scores.to_csv(output_scores_path, index=False, encoding="utf-8")
    print(f"\nSauvegarde du tableau des scores dans : {output_scores_path}")
    
    # 6. Visualisation Heatmap (Plotly)
    print("\nGeneration de la Heatmap interactive...")
    fig = px.imshow(
        contingency_table, 
        text_auto=True, 
        aspect="auto",
        color_continuous_scale='Reds', # Echelle de rouge logique pour une heatmap d'intensite
        title="Matrice de Cooccurrence : Themes vs Notes (Heatmap)"
    )
    
    output_html_path = "visuals/heatmap_topics_ratings.html"
    fig.write_html(output_html_path)
    print(f"Heatmap HTML exportee avec succes dans : {output_html_path}")

if __name__ == "__main__":
    run_statistics()
