import pandas as pd
import re
import spacy
from langdetect import detect, LangDetectException
import emoji
import os

# --- 1. FONCTIONS DE NETTOYAGE ---

def is_french(text):
    """
    Détecte la langue d'un texte. Retourne True si c'est du français.
    """
    try:
        if not str(text).strip():
            return False
        return detect(str(text)) == 'fr'
    except LangDetectException:
        # En cas d'erreur (ex: texte composé uniquement de chiffres), on ignore la ligne
        return False

def clean_regex(text):
    """
    Nettoyage brut : minuscules, conversion emojis en texte, suppression HTML, URLs et caractères spéciaux.
    Conserve la ponctuation basique (?, !, ., ,) vitale pour le sentiment.
    """
    text = str(text).lower()
    # ETAPE 1 : Conversion des emojis en texte (ex: 😊 -> ':visage_souriant:')
    # Cela préserve le sentiment véhiculé par les emojis avant le nettoyage.
    text = emoji.demojize(text, language='fr')
    # Supprimer les balises HTML
    text = re.sub(r'<[^>]+>', ' ', text)
    # Supprimer les URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    # Supprimer les caractères spéciaux tout en gardant les lettres, chiffres, espaces et ponctuation basique
    # On garde les accents français grâce à \w (qui inclut é, à, etc.)
    text = re.sub(r'[^\w\s\.\,\!\?]', ' ', text)
    # Supprimer les espaces multiples
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def spacy_lemmatize(texts):
    """
    Applique la lemmatisation et supprime les stop-words de manière optimisée 
    grâce à nlp.pipe() de spaCy.
    """
    print("Chargement du modele linguistique spaCy (fr_core_news_md)...")
    # On désactive NER et Parser pour gagner un maximum de temps (best practice !)
    nlp = spacy.load("fr_core_news_md", disable=["ner", "parser"])
    
    cleaned_texts = []
    
    # nlp.pipe() avec batch_size permet de traiter les textes par lots au lieu d'un par un
    print(f"Traitement NLP (Lemmatisation & Stop-Words) de {len(texts)} avis...")
    for doc in nlp.pipe(texts, batch_size=500):
        # On garde les tokens qui ne sont pas des stop words, et qui sont alphabétiques ou ponctuation
        # On applique la lemmatisation (token.lemma_)
        tokens = [
            token.lemma_ for token in doc 
            if not token.is_stop and not token.is_space
        ]
        # Reconstitution de la phrase nettoyée
        cleaned_texts.append(" ".join(tokens))
        
    return cleaned_texts

# --- 2. PIPELINE PRINCIPALE ---

def run_cleaning_pipeline():
    input_file = "amazon_reviews.csv"
    output_file = "cleaned_reviews.csv"
    
    print("DEMARRAGE DE LA PHASE 2 : DATA PREP & NLP")
    
    # Étape 1 : Chargement des données
    if not os.path.exists(input_file):
        print(f"Erreur : Le fichier {input_file} n'existe pas. As-tu bien lance dataset_import.py ?")
        return
        
    print(f"\nChargement du fichier : {input_file}")
    df = pd.read_csv(input_file)
    print(f"-> {len(df)} avis bruts chargés.")
    
    # Étape 2 : Filtrage de la langue
    print("\nFiltrage des avis non-francophones (langdetect)...")
    df['is_fr'] = df['review_text'].apply(is_french)
    df = df[df['is_fr'] == True].drop(columns=['is_fr'])
    print(f"-> {len(df)} avis conservés après filtrage.")
    
    # Étape 3 : Conversion Emoji + Nettoyage Brut (Regex)
    print("\nConversion Emoji -> Texte + Nettoyage par Regex...")
    df['review_text'] = df['review_text'].apply(clean_regex)
    
    # Étape 4 : Optimisation spaCy
    print("\nLancement du traitement spaCy...")
    df['cleaned_text'] = spacy_lemmatize(df['review_text'].tolist())
    
    # Étape 5 : Nettoyage final (suppression des textes vides post-NLP)
    print("\nSuppression des lignes vides post-traitement...")
    # On gère les espaces vides ou les NaN
    df['cleaned_text'] = df['cleaned_text'].replace('', pd.NA)
    df = df.dropna(subset=['cleaned_text'])
    print(f"-> Taille finale du Dataset : {len(df)} avis propres.")
    
    # Étape 6 : Sauvegarde
    df.to_csv(output_file, index=False, encoding='utf-8')
    print(f"\nTermine ! Le dataset nettoye est sauvegarde dans : {output_file}")
    
    print("\n--- Aperçu du résultat ---")
    print(df[['review_text', 'cleaned_text']].head())

if __name__ == "__main__":
    run_cleaning_pipeline()
