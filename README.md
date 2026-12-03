# 🔍 OpinionLens : Intelligence Artificielle au Service de l'Expérience Client

**OpinionLens** est une solution complète de **Web Mining** et de **Natural Language Processing (NLP)** conçue pour transformer des milliers d'avis clients non structurés en insights stratégiques actionnables.

Ce projet a été réalisé dans le cadre du module **Strategies d'exploitation des donnees** à l'EMSI Marrakech.

---

## 👥 Équipe de Projet
- **Mahdi EL MESKINI**
- **Rayane EL YOUNASSI**
- **Saad-Eddine IDHAISSOUN**
- **Akram AFFOU**

---

## 🎯 Objectifs du Projet
L'objectif est d'automatiser l'analyse de la satisfaction client pour les plateformes e-commerce à travers :
1. **Analyse de Sentiment** : Classification précise (Positif/Neutre/Négatif) via un modèle Transformer.
2. **Topic Modeling** : Extraction automatique des thématiques abordées (Qualité, Livraison, SAV, etc.).
3. **Explicabilité (XAI)** : Justification des décisions de l'IA grâce à SHAP.
4. **Visualisation Interactive** : Dashboard SaaS haute performance pour le pilotage stratégique.

---

## 🛠️ Stack Technique
- **Langage** : Python 3.10+
- **Modèle de Langage** : DistilCamemBERT (Fine-tuned)
- **Topic Modeling** : BERTopic (UMAP, HDBSCAN, c-TF-IDF)
- **Visualisation** : Streamlit (Interface Premium)
- **Statistiques** : Scipy (Tests de Chi-deux)
- **Explicabilité** : SHAP (Shapley Additive Explanations)

---

## 📂 Structure du Projet
```text
.
├── app.py                        # Dashboard Streamlit (Interface principale)
├── data_ingestion.py             # Ingestion des données
├── dataset_import.py             # Importation de jeux de données
├── web_scraping.py               # Scraping d'avis clients (BeautifulSoup)
├── phase2_cleaning.py            # Nettoyage et lemmatisation NLP
├── phase3a_sentiment.py          # Fine-tuning de DistilCamemBERT
├── phase3b_topics.py             # Modélisation thématique avec BERTopic
├── phase3c_shap.py               # Génération des explications SHAP (XAI)
├── phase3d_statistics.py         # Tests statistiques préliminaires
├── phase4_statistics.py          # Analyses statistiques avancées
├── evaluate_model_real.py        # Évaluation du modèle de sentiment
├── data/                         # Jeux de données enrichis & résultats statistiques
├── visuals/                      # Graphiques et exports HTML/JSON/PNG
├── Screenshots/                  # Captures d'écran du dashboard
├── rapport_opinionlens.ipynb     # Notebook analytique complet
└── rapport_final_opinionlens.tex # Rapport technique LaTeX
```

---

## 🚀 Installation et Utilisation

### 1. Prérequis
Assurez-vous d'avoir Python 3.10+ installé et créez un environnement virtuel :
```bash
python -m venv .venv
# Sur Windows : .venv\Scripts\activate
# Sur Linux/macOS : source .venv/bin/activate
```

### 2. Installation des dépendances
```bash
pip install -r requirements.txt
```

### 3. Lancement du Dashboard (Mode Démonstration)
Pour visualiser directement les résultats finaux :
```bash
streamlit run app.py
```

### 4. Ré-exécution du Pipeline (Optionnel)
Si vous souhaitez ré-entraîner les modèles ou mettre à jour les données :
1. `python data_ingestion.py`
2. `python phase2_cleaning.py`
3. `python phase3a_sentiment.py` (Attention : nécessite un CPU/GPU puissant)
4. `python phase3b_topics.py`
5. `python phase3c_shap.py`
6. `python phase4_statistics.py`

---

## 📸 Aperçu

![Dashboard OpinionLens](Screenshots/Dashboard.png)

---

## 📈 Résultats Obtenus
- **F1-Score (Macro)** : 0.69 (Score robuste sur 3 classes avec données réelles).
- **Thématiques extraites** : 19 thèmes cohérents validés statistiquement.
- **Vitesse d'inférence** : Modèle distillé optimisé pour une utilisation en production.

---

## 📄 Documentation
Le rapport technique complet au format LaTeX (`rapport_final_opinionlens.tex`) ainsi que le notebook d'analyse (`rapport_opinionlens.ipynb`) contiennent toutes les justifications techniques, les interprétations des graphiques et la conclusion du projet.

---
**EMSI Marrakech - Promotion 2026**
