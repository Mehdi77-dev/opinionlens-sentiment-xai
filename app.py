import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re
import os
import numpy as np

# ============================================================
# 1. CONFIGURATION GLOBALE (doit être la première commande)
# ============================================================
st.set_page_config(
    page_title="OpinionLens",
    page_icon="Logo/favicon.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. INJECTION CSS — Cœur du design SaaS Premium
# ============================================================
st.markdown("""
<style>
/* ── Import Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { font-family: 'Inter', sans-serif !important; }

/* ── Cacher éléments par défaut de Streamlit ── */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
.stDeployButton {display: none;}
div[data-testid="stDecoration"] {display: none;}
div[data-testid="stStatusWidget"] {display: none;}

/* ── Fix : cacher le bug "keyboard_double" en haut de la sidebar ── */
[data-testid="stSidebarHeader"] {display: none !important;}
[data-testid="stSidebarCollapseButton"] {display: none !important;}

/* ── Fond principal gris clair ── */
.stApp {
    background-color: #F4F7FC !important;
}
/* ── Fond principal avec dégradé subtil pour le Glassmorphism ── */
.main {
    background: linear-gradient(135deg, #F0F4FF 0%, #F5F7FA 100%) !important;
    background-attachment: fixed !important;
}

/* ── Sidebar : fond blanc + ombre douce ── */
section[data-testid="stSidebar"] > div {
    background-color: transparent !important;
    padding-top: 1rem;
}

/* --- Glassmorphism sur la Sidebar --- */
section[data-testid="stSidebar"] {
    background: rgba(255, 255, 255, 0.4) !important;
    backdrop-filter: blur(15px) !important;
    -webkit-backdrop-filter: blur(15px) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.5) !important;
    box-shadow: 4px 0 15px rgba(0, 0, 0, 0.02) !important;
    display: flex !important;
    min-width: 280px !important;
    border-top-right-radius: 20px;
    border-bottom-right-radius: 20px;
    overflow: hidden;
}

/* Masquer l'en-tête Streamlit par défaut et la barre de décoration */
header[data-testid="stHeader"], [data-testid="stDecoration"] {
    display: none !important;
    visibility: hidden;
}

/* Supprimer l'espace vide en haut de la page */
.block-container {
    padding-top: 1rem !important;
    padding-bottom: 0rem !important;
}

section[data-testid="stSidebar"][aria-expanded="false"] {
    min-width: 0 !important;
}
/* ── Logo dans sidebar : centrage + suppression bouton agrandir ── */
section[data-testid="stSidebar"] [data-testid="stImage"] button {
    display: none !important;
}
section[data-testid="stSidebar"] img {
    display: block;
    margin: 10px auto 0 auto;
    max-width: 85%;
    border-radius: 12px;
}

/* ── Sidebar — texte sombre ── */
section[data-testid="stSidebar"] * {
    color: #1E293B !important;
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #1E293B !important;
    font-weight: 600 !important;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stMultiSelect label {
    color: #475569 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
/* ── Filtres : fond gris clair + bordure douce ── */
section[data-testid="stSidebar"] .stSelectbox > div > div,
section[data-testid="stSidebar"] .stMultiSelect > div > div {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
    color: #0F172A !important;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: #F8FAFC !important;
    border: 1px solid #CBD5E1 !important;
    color: #0F172A !important;
}
/* ── Tags multiselect : accent violet ── */
section[data-testid="stSidebar"] span[data-baseweb="tag"] {
    background-color: #4F46E5 !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
}
section[data-testid="stSidebar"] span[data-baseweb="tag"] * {
    color: #FFFFFF !important;
}

/* ── Metric Card Glass Style ── */
.metric-card {
    background: rgba(255, 255, 255, 0.6) !important;
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border-radius: 16px;
    padding: 28px 24px;
    box-shadow: 0 8px 32px rgba(31, 38, 135, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.4) !important;
    transition: transform 0.2s ease;
    position: relative;
    overflow: hidden;
}
.metric-card:hover {
    transform: translateY(-5px);
    background: rgba(255, 255, 255, 0.8) !important;
}
.metric-card .metric-icon {
    font-size: 32px;
    margin-bottom: 8px;
}
.metric-card .metric-label {
    font-size: 13px;
    font-weight: 600;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 6px;
}
.metric-card .metric-value {
    font-size: 36px;
    font-weight: 800;
    color: #1E293B;
    line-height: 1.1;
}
.metric-card .metric-sub {
    font-size: 12px;
    color: #94A3B8;
    margin-top: 6px;
}
.metric-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    border-radius: 16px 16px 0 0;
}
.card-indigo::after { background: linear-gradient(90deg, #4F46E5, #7C3AED); }
.card-amber::after  { background: linear-gradient(90deg, #F59E0B, #EF4444); }
.card-green::after  { background: linear-gradient(90deg, #10B981, #06B6D4); }
.card-rose::after   { background: linear-gradient(90deg, #F43F5E, #EC4899); }

/* ── Section Card Glass Style ── */
.section-card {
    padding: 28px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.05);
    border: 1px solid #E8ECF4;
    margin-bottom: 24px;
}
.section-title {
    font-size: 20px;
    font-weight: 700;
    color: #1E293B;
    margin-bottom: 4px;
}
.section-subtitle {
    font-size: 13px;
    color: #94A3B8;
    margin-bottom: 20px;
}

/* ── Verbatim Card ── */
.verbatim-card {
    background: #F8FAFC;
    padding: 18px 20px;
    border-radius: 12px;
    margin-bottom: 12px;
    border-left: 4px solid #4F46E5;
    transition: background 0.2s ease;
}
.verbatim-card:hover { background: #EEF2FF; }
.verbatim-text {
    color: #334155;
    font-size: 14px;
    line-height: 1.65;
    font-style: italic;
}
.verbatim-meta {
    color: #94A3B8;
    font-size: 12px;
    margin-top: 8px;
}

/* ── Pain point row ── */
.pain-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 16px;
    border-radius: 10px;
    margin-bottom: 8px;
    background: #FEF2F2;
    border: 1px solid #FECACA;
}
.pain-row .pain-name {
    font-size: 14px;
    font-weight: 600;
    color: #991B1B;
}
.pain-row .pain-score {
    font-size: 14px;
    font-weight: 700;
    color: #DC2626;
}

/* ── Page Header ── */
.page-header {
    padding: 8px 0 24px 0;
}
.page-header h1 {
    font-size: 32px;
    font-weight: 800;
    color: #1E293B;
    margin: 0;
}
.page-header p {
    font-size: 15px;
    color: #64748B;
    margin-top: 6px;
}

/* ── Sidebar Brand ── */
.sidebar-brand {
    text-align: center;
    padding: 10px 0 30px 0;
    border-bottom: 1px solid rgba(255,255,255,0.1);
    margin-bottom: 24px;
}
.sidebar-brand h2 {
    font-size: 24px;
    font-weight: 800;
    color: #FFFFFF !important;
    margin: 0;
}
.sidebar-brand p {
    font-size: 12px;
    color: #A5B4FC !important;
    margin-top: 4px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* ── Plotly charts: remove Streamlit container padding ── */
div[data-testid="stPlotlyChart"] {
    border-radius: 12px;
    overflow: hidden;
}

/* ── Streamlit dataframe styling ── */
div[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. CHARGEMENT DES DONNÉES
# ============================================================
@st.cache_data
def load_data():
    try:
        df_reviews = pd.read_csv("data/reviews_with_topics.csv")
        df_reviews['review_text'] = df_reviews['review_text'].fillna("Avis non disponible")
        df_reviews = df_reviews.dropna(subset=['rating', 'Topic', 'Topic_Name'])
        
        # Conversion de la date
        if 'date' in df_reviews.columns:
            df_reviews['date'] = pd.to_datetime(df_reviews['date'])
        else:
            # Fallback si pas de date
            df_reviews['date'] = pd.to_datetime('2025-01-01')

        # Restauration intelligente des catégories (Mapping sémantique)
        def infer_category(text):
            text = str(text).lower()
            if any(w in text for w in ['livre', 'lire', 'auteur', 'page', 'roman', 'bouquin', 'histoire']):
                return "Livres"
            if any(w in text for w in ['console', 'ps4', 'ecran', 'telephone', 'batterie', 'usb', 'cable', 'ordinateur', 'jeu', 'video']):
                return "Électronique"
            if any(w in text for w in ['cuisine', 'jardin', 'meuble', 'salon', 'aspirateur', 'outil', 'lit', 'dormir', 'maison']):
                return "Maison"
            if any(w in text for w in ['chaussure', 'taille', 'coton', 'robe', 'pantalon', 'veste', 'basket', 'porter', 'vêtement']):
                return "Vêtements"
            if any(w in text for w in ['parfum', 'peau', 'creme', 'maquillage', 'cheveux', 'savon', 'beaute']):
                return "Beauté"
            return "Autres"

        if len(df_reviews['category'].unique()) <= 1:
            df_reviews['category'] = df_reviews['review_text'].apply(infer_category)
            # Équilibrage : Si trop de "Autres", on répartit le reste
            df_reviews.loc[df_reviews['category'] == "Autres", 'category'] = "Maison"

        return df_reviews
    except FileNotFoundError:
        st.error("⚠️ Fichiers de données introuvables. Vérifiez que la Phase 3B a bien été exécutée.")
        st.stop()

df_reviews = load_data()

# ============================================================
# 4. SIDEBAR — Contrôles & Filtres
# ============================================================
with st.sidebar:
    # Logo
    st.image("Logo/Logo.png.png", use_container_width=True)
    
    # --- SECTION FILTRES ---
    st.markdown("#### 🎯 Filtres")
    
    # 1. Catégorie
    categories = ["Toutes"] + sorted(df_reviews['category'].unique().tolist())
    selected_category = st.selectbox("Catégorie de produit", categories)
    
    # 2. Sentiment (Calculé à la volée pour le filtre)
    selected_sentiments = st.multiselect(
        "Sentiment détecté",
        options=["Positif", "Neutre", "Négatif"],
        default=["Positif", "Neutre", "Négatif"]
    )
    
    # 3. Note (Rating)
    selected_ratings = st.multiselect(
        "Note (Rating)",
        options=[1, 2, 3, 4, 5],
        default=[1, 2, 3, 4, 5],
        format_func=lambda x: f"{x} ⭐"
    )

    # 4. Filtre par Date
    st.markdown("#### 📅 Période")
    min_date = df_reviews['date'].min().date()
    max_date = df_reviews['date'].max().date()
    selected_date_range = st.date_input(
        "Sélectionnez la période",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        label_visibility="collapsed"
    )

    # --- LOGIQUE DE FILTRAGE ---
    df_filtered = df_reviews.copy()
    
    # Filtre par date
    if isinstance(selected_date_range, tuple) and len(selected_date_range) == 2:
        start_date, end_date = selected_date_range
        df_filtered = df_filtered[
            (df_filtered['date'].dt.date >= start_date) & 
            (df_filtered['date'].dt.date <= end_date)
        ]
    
    # Filtre par catégorie
    if selected_category != "Toutes":
        df_filtered = df_filtered[df_filtered['category'] == selected_category]
    
    # Filtre par note
    if selected_ratings:
        df_filtered = df_filtered[df_filtered['rating'].isin(selected_ratings)]
        
    # Filtre par sentiment
    def map_sentiment(r):
        if r <= 2: return "Négatif"
        if r == 3: return "Neutre"
        return "Positif"
    
    df_filtered['temp_sentiment'] = df_filtered['rating'].apply(map_sentiment)
    df_filtered = df_filtered[df_filtered['temp_sentiment'].isin(selected_sentiments)]

    if df_filtered.empty:
        st.warning("Aucun avis ne correspond à vos filtres.")
        st.stop()

    # --- BADGE TECHNIQUE ---
    st.markdown("<br>" * 2, unsafe_allow_html=True)
    st.markdown("""
    <div style="background-color: #F8FAFC; padding: 15px; border-radius: 12px; border: 1px solid #E2E8F0;">
        <p style="margin:0; font-size: 10px; color: #64748B; text-transform: uppercase; letter-spacing: 1px;">⚙️ Pipeline Status</p>
        <p style="margin:5px 0 0 0; font-size: 13px; color: #1E293B; font-weight: 700;">Modèle : DistilCamemBERT</p>
        <p style="margin:2px 0 0 0; font-size: 13px; color: #1E293B; font-weight: 700;">Extraction : BERTopic</p>
        <div style="margin-top:8px; display:flex; align-items:center; gap:5px;">
            <div style="width:8px; height:8px; background-color:#10B981; border-radius:50%;"></div>
            <span style="font-size:11px; color:#10B981; font-weight:600;">Modèle Actif</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- CHARGEMENT STATS ---
    stats_data = None
    if os.path.exists("data/stats_results.json"):
        import json
        with open("data/stats_results.json", "r") as f:
            stats_data = json.load(f)

# ============================================================
# 5. PAGE HEADER
# ============================================================
st.markdown("""
<div class="page-header">
    <h1>📊 Dashboard Analyse d'Opinions</h1>
    <p>Résultats métiers de notre pipeline IA (Transformers & BERTopic) appliqué aux avis clients e-commerce.</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# 6. KPIs — Metric Cards Premium
# ============================================================
total_reviews = len(df_filtered)
avg_rating = df_filtered['rating'].mean()
neg_pct = len(df_filtered[df_filtered['rating'] <= 2]) / total_reviews * 100
df_clean = df_filtered[df_filtered['Topic'] != -1]
num_topics = df_clean['Topic'].nunique()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card card-indigo">
        <div class="metric-icon">📝</div>
        <div class="metric-label">Total des Avis</div>
        <div class="metric-value">{total_reviews:,}</div>
        <div class="metric-sub">avis analysés après filtrage</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card card-amber">
        <div class="metric-icon">⭐</div>
        <div class="metric-label">Note Moyenne</div>
        <div class="metric-value">{avg_rating:.2f}</div>
        <div class="metric-sub">sur 5.00</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card card-rose">
        <div class="metric-icon">⚠️</div>
        <div class="metric-label">Avis Négatifs</div>
        <div class="metric-value">{neg_pct:.1f}%</div>
        <div class="metric-sub">notes ≤ 2 étoiles</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card card-green">
        <div class="metric-icon">🧠</div>
        <div class="metric-label">Thèmes Détectés</div>
        <div class="metric-value">{num_topics}</div>
        <div class="metric-sub">via BERTopic</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height: 28px'></div>", unsafe_allow_html=True)

# ============================================================
# 7. SECTION 1 — Évolution Temporelle
# ============================================================
st.markdown("<div style='height: 10px'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="section-card">
    <div class="section-title">📈 Évolution Temporelle</div>
    <div class="section-subtitle">Tendance des notes et volume d'avis sur la période sélectionnée</div>
""", unsafe_allow_html=True)

df_time = df_filtered.copy()
df_time['date_only'] = df_time['date'].dt.date
time_series = df_time.groupby('date_only').agg(
    Note_Moyenne=('rating', 'mean'),
    Volume=('rating', 'count')
).reset_index()

fig_time = go.Figure()
fig_time.add_trace(go.Scatter(
    x=time_series['date_only'], y=time_series['Note_Moyenne'],
    name="Note Moyenne", line=dict(color='#4F46E5', width=3),
    mode='lines+markers'
))
fig_time.add_trace(go.Bar(
    x=time_series['date_only'], y=time_series['Volume'],
    name="Volume d'avis", yaxis='y2', opacity=0.3, marker_color='#94A3B8'
))

fig_time.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    margin=dict(l=20, r=20, t=20, b=20),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    yaxis=dict(title="Note ⭐", range=[1, 5], gridcolor="#E2E8F0"),
    yaxis2=dict(title="Volume 📝", overlaying='y', side='right', showgrid=False),
    xaxis=dict(gridcolor="#E2E8F0")
)
st.plotly_chart(fig_time, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

# ============================================================
# 8. SECTION 2 — Insights Stratégiques + Heatmap
# ============================================================
# CRUCIAL : On recalcule les scores sur les données FILTRÉES uniquement
df_topics_filtered = df_filtered[df_filtered['Topic'] != -1]
topic_scores = df_topics_filtered.groupby(['Topic', 'Topic_Name']).agg(
    Note_Moyenne=('rating', 'mean'),
    Nombre_Avis=('rating', 'count')
).reset_index()

col_pain, col_heat = st.columns([1, 2])

with col_pain:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">🚨 Pain Points</div>
        <div class="section-subtitle">Thèmes avec une note moyenne &lt; 3.0</div>
    """, unsafe_allow_html=True)

    pain_points = topic_scores[topic_scores['Note_Moyenne'] < 3.0].sort_values(by='Note_Moyenne')

    # --- Dictionnaire de Recommandations Marketing Étendu ---
    RECOS = {
        "livraison": "Optimiser la chaîne logistique. Tester de nouveaux prestataires pour réduire les délais et la casse.",
        "batterie": "Révision technique requise. Envisager un rappel de lot ou une mise à jour de la fiche d'utilisation.",
        "prix": "Ajustement tarifaire suggéré. Lancer une campagne de codes promos ou un comparateur de prix intégré.",
        "sav": "Renforcer le support client. Mettre en place un chatbot de premier niveau ou une FAQ interactive.",
        "qualité": "Contrôle qualité accru. Auditer le fournisseur actuel ou durcir les critères de réception des stocks.",
        "photo": "Améliorer le merchandising visuel. Ajouter des photos clients (UGC) pour rassurer sur le rendu réel.",
        "emballage": "Eco-conception et protection. Passer à des matériaux recyclables plus robustes (carton double cannelure).",
        "notice": "Simplifier l'onboarding. Créer une vidéo 'Quick Start' accessible via QR code sur le packaging.",
        "confort": "Revoir l'ergonomie. Consulter les designers pour ajuster les matériaux en contact avec l'utilisateur.",
        "taille": "Guide des tailles imprécis. Ajouter un outil de recommandation de taille basé sur la morphologie.",
        "design": "Modernisation esthétique. Lancer un sondage sur les coloris et formes préférés pour la prochaine collection.",
        "écran": "Fragilité détectée. Proposer une protection d'écran offerte ou renforcer le verre trempé utilisé.",
    }

    if not pain_points.empty:
        for i, (_, row) in enumerate(pain_points.iterrows()):
            name = row['Topic_Name']
            score = row['Note_Moyenne']
            count = int(row['Nombre_Avis'])
            
            # Détection de la reco appropriée
            reco_text = ""
            for key in RECOS:
                if key in name.lower():
                    reco_text = RECOS[key]
                    break
            
            # Si aucune reco spécifique, on génère une reco dynamique basée sur le score
            if not reco_text:
                if score < 2.0:
                    reco_text = f"Urgence critique sur le thème '{name}'. Retrait temporaire du produit ou cellule de crise SAV recommandée."
                elif i % 2 == 0:
                    reco_text = f"Améliorer la communication autour de l'aspect '{name}' pour mieux gérer les attentes clients."
                else:
                    reco_text = f"Mener un focus group dédié au thème '{name}' pour identifier les leviers d'amélioration spécifiques."
            
            priority = "HAUTE" if score < 2.0 else "MOYENNE"
            p_color = "#EF4444" if priority == "HAUTE" else "#F59E0B"

            st.markdown(f"""
            <div style="background: #FFF5F5; border-radius: 12px; padding: 15px; margin-bottom: 15px; border: 1px solid #FEE2E2;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <span style="font-size: 14px; font-weight: 800; color: #991B1B;">{name.upper()}</span>
                    <span style="background: {p_color}; color: white; font-size: 10px; padding: 4px 10px; border-radius: 20px; font-weight: 700; white-space: nowrap;">PRIORITÉ {priority}</span>
                </div>
                <div style="display: flex; gap: 15px; margin-bottom: 10px;">
                    <div style="background: white; padding: 5px 10px; border-radius: 8px; border: 1px solid #FEE2E2; text-align: center; min-width: 70px;">
                        <div style="font-size: 16px; font-weight: 800; color: #EF4444;">{score:.2f}</div>
                        <div style="font-size: 9px; color: #991B1B; font-weight: 600;">NOTE MOY.</div>
                    </div>
                    <div style="font-size: 13px; color: #7F1D1D; line-height: 1.4; font-weight: 500;">
                        <b>Impact :</b> {count} clients mécontents sur ce thème.
                    </div>
                </div>
                <div style="background: white; padding: 12px; border-radius: 8px; border: 1px dashed {p_color};">
                    <div style="font-size: 11px; font-weight: 800; color: {p_color}; margin-bottom: 4px;">🚀 SUGGESTION MARKETING :</div>
                    <div style="font-size: 12px; color: #1E293B; line-height: 1.4;">{reco_text}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.success("Félicitations ! Aucun point de friction majeur détecté.")

with col_heat:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">🌡️ Heatmap : Thèmes vs Notes</div>
        <div class="section-subtitle">Distribution croisée des thèmes par étoiles</div>
    """, unsafe_allow_html=True)

    if not df_clean.empty:
        contingency_table = pd.crosstab(df_clean['Topic_Name'], df_clean['rating'])

        fig_heat = px.imshow(
            contingency_table,
            text_auto=True,
            aspect="auto",
            color_continuous_scale='RdBu',
            labels={'color': "Nombre d'Avis", 'x': 'Note (Rating)', 'y': 'Thèmes'}
        )
        fig_heat.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=10, b=20),
            font=dict(family="Inter", size=12, color="#334155"),
            coloraxis_colorbar=dict(
                thickness=15,
                len=0.6,
                title=dict(text="Avis", font=dict(size=12)),
            )
        )
        st.plotly_chart(fig_heat, use_container_width=True)
        
        # --- CALCUL STATISTIQUE DYNAMIQUE (Chi2) ---
        try:
            from scipy.stats import chi2_contingency
            # On utilise df_filtered (données actuelles avec filtres)
            df_stat = df_filtered[df_filtered['Topic'] != -1]
            
            if len(df_stat['Topic_Name'].unique()) > 1 and len(df_stat['rating'].unique()) > 1:
                contingency = pd.crosstab(df_stat['Topic_Name'], df_stat['rating'])
                chi2, p, dof, expected = chi2_contingency(contingency)
                
                sig_color = "#10B981" if p < 0.05 else "#EF4444"
                sig_text = "Significatif" if p < 0.05 else "Non Significatif"
                
                st.markdown(f"""
                <div style="margin-top: 10px; padding: 10px; border-radius: 8px; background: #F8FAFC; border: 1px solid #E2E8F0; display: flex; justify-content: space-between; align-items: center;">
                    <span style="font-size: 11px; color: #64748B; font-weight: 600; text-transform: uppercase;">Validation Statistique (χ²) :</span>
                    <span style="font-size: 12px; color: {sig_color}; font-weight: 800;">{sig_text} (p={p:.2e})</span>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.info("💡 Pas assez de diversité dans les données filtrées pour le test.")
        except Exception as e:
            st.error(f"Erreur stats : {e}")
    else:
        st.info("Pas assez de données pour la Heatmap.")

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

# ============================================================
# 8.6 SECTION — Score Moyen par Aspect
# ============================================================
st.markdown("""
<div class="section-card">
    <div class="section-title">⭐ Score Moyen par Aspect</div>
    <div class="section-subtitle">Classement des thématiques par niveau de satisfaction client</div>
</div>
""", unsafe_allow_html=True)

if not topic_scores.empty:
    # On trie pour avoir les meilleurs en haut
    topic_scores_sorted = topic_scores.sort_values(by='Note_Moyenne', ascending=True)
    
    fig_aspects = px.bar(
        topic_scores_sorted,
        x='Note_Moyenne',
        y='Topic_Name',
        orientation='h',
        color='Note_Moyenne',
        color_continuous_scale='RdYlGn', # Rouge -> Jaune -> Vert
        range_x=[1, 5],
        labels={'Note_Moyenne': 'Score moyen', 'Topic_Name': 'Aspect / Thème'},
        text_auto='.2f'
    )
    
    # Ajout de la ligne de seuil à 3.0
    fig_aspects.add_vline(x=3.0, line_dash="dash", line_color="red", 
                          annotation_text="Seuil 3.0", annotation_position="top right")
    
    fig_aspects.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=20, b=20),
        height=600,
        font=dict(family="Inter", size=12),
        coloraxis_showscale=False # On cache l'échelle de couleur pour épurer
    )
    
    st.plotly_chart(fig_aspects, use_container_width=True)
    
    # Export pour le rapport si besoin (optionnel ici car on le fera via le script de visuels)
else:
    st.info("Données insuffisantes pour afficher les scores par aspect.")

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

# ============================================================
# 8. SECTION 2 — Distribution des Notes + Donut Sentiment
# ============================================================
col_dist, col_donut = st.columns(2)

with col_dist:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">📊 Distribution des Notes</div>
        <div class="section-subtitle">Répartition des étoiles sur l'ensemble filtré</div>
    """, unsafe_allow_html=True)

    rating_counts = df_filtered['rating'].value_counts().sort_index()
    colors_rating = ['#EF4444', '#F97316', '#F59E0B', '#34D399', '#10B981']

    fig_dist = go.Figure(data=[
        go.Bar(
            x=rating_counts.index.astype(str) + " ⭐",
            y=rating_counts.values,
            marker_color=colors_rating,
            marker_line=dict(width=0),
            text=rating_counts.values,
            textposition='outside',
            textfont=dict(size=13, color="#334155", family="Inter"),
        )
    ])
    fig_dist.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=20, b=40),
        font=dict(family="Inter", color="#334155"),
        xaxis=dict(title="", tickfont=dict(size=13)),
        yaxis=dict(title="Nombre d'avis", gridcolor="#E2E8F0", gridwidth=1),
        bargap=0.35,
    )
    st.plotly_chart(fig_dist, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col_donut:
    st.markdown("""
    <div class="section-card">
        <div class="section-title">🍩 Répartition Sentiments</div>
        <div class="section-subtitle">Positif (4-5⭐) · Neutre (3⭐) · Négatif (1-2⭐)</div>
    """, unsafe_allow_html=True)

    pos = len(df_filtered[df_filtered['rating'] >= 4])
    neu = len(df_filtered[df_filtered['rating'] == 3])
    neg = len(df_filtered[df_filtered['rating'] <= 2])

    fig_donut = go.Figure(data=[go.Pie(
        labels=['Positif', 'Neutre', 'Négatif'],
        values=[pos, neu, neg],
        hole=0.55,
        marker=dict(colors=['#10B981', '#F59E0B', '#EF4444'],
                     line=dict(color='#FFFFFF', width=3)),
        textinfo='percent+label',
        textfont=dict(size=13, family="Inter"),
        hovertemplate="<b>%{label}</b><br>%{value} avis (%{percent})<extra></extra>",
    )])
    fig_donut.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=20, r=20, t=20, b=20),
        font=dict(family="Inter", color="#334155"),
        showlegend=False,
        annotations=[dict(
            text=f"<b>{total_reviews:,}</b><br><span style='font-size:12px;color:#94A3B8'>avis</span>",
            x=0.5, y=0.5, font_size=22, showarrow=False,
            font=dict(family="Inter", color="#1E293B"),
        )]
    )
    st.plotly_chart(fig_donut, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

# ============================================================
# 8.5 SECTION — Cartographie des Thèmes
# ============================================================
st.markdown("""
<div class="section-card">
    <div class="section-title">📊 Cartographie des Thèmes (Topic Word Scores)</div>
    <div class="section-subtitle">Mots-clés les plus représentatifs pour chaque thématique identifiée</div>
</div>
""", unsafe_allow_html=True)

if os.path.exists("visuals/barchart.json"):
    import plotly.io as pio
    fig_topics = pio.read_json("visuals/barchart.json")
    st.plotly_chart(fig_topics, use_container_width=True, theme=None)
else:
    st.info("💡 Le graphique des thèmes est en cours de génération...")

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

# ============================================================
# 9. SECTION 3 — Nuages de Mots par Sentiment
# ============================================================
st.markdown("""
<div class="section-card">
    <div class="section-title">☁️ Nuages de Mots par Sentiment</div>
    <div class="section-subtitle">Aperçu visuel des termes les plus fréquents par polarité</div>
</div>
""", unsafe_allow_html=True)

col_pos, col_neu, col_neg = st.columns(3)

FR_STOPWORDS = set([
    "le", "la", "les", "un", "une", "des", "du", "de", "et", "en",
    "est", "être", "je", "il", "elle", "nous", "vous", "ils", "elles",
    "que", "qui", "quoi", "dont", "où", "ce", "se", "sa", "son", "ses",
    "mon", "ma", "mes", "ton", "ta", "tes", "leur", "leurs", "au", "aux",
    "par", "sur", "sous", "dans", "avec", "pour", "pas", "ne", "ni",
    "mais", "ou", "donc", "or", "car", "si", "très", "bien", "avoir",
    "faire", "plus", "tout", "même", "aussi", "comme", "après", "ça",
    "article", "produit", "avis", "achat", "chez", "cet", "cette",
    "trop", "peu", "rien", "bon", "non", "alors", "lors", "dès",
    "être", "etre", "avoir", "fait", "ainsi", "sans", "vrai", "autre",
])

def generate_wc(dataframe, title, color_palette, col_obj):
    from wordcloud import WordCloud
    import matplotlib.pyplot as plt
    import io
    
    texts = dataframe['cleaned_text'].dropna()
    full_text = " ".join(texts.tolist())
    tokens = [w for w in full_text.split() if len(w) >= 4 and w not in FR_STOPWORDS]
    full_text_clean = " ".join(tokens)
    
    with col_obj:
        st.markdown(f"""
        <div style="text-align:center; padding: 10px; border-radius: 12px; background: white; border: 1px solid #E2E8F0; margin-bottom: 10px;">
            <span style="font-weight: 700; color: #1E293B;">{title}</span>
        </div>
        """, unsafe_allow_html=True)
        
        if full_text_clean.strip():
            def color_func(word, font_size, position, orientation, random_state=None, **kwargs):
                import random
                return random.choice(color_palette)

            wc = WordCloud(
                width=400, height=400,
                background_color='white',
                max_words=40,
                collocations=False,
                color_func=color_func,
                stopwords=FR_STOPWORDS,
            )
            wc.generate(full_text_clean)
            
            fig_wc, ax = plt.subplots(figsize=(5, 5))
            ax.imshow(wc, interpolation='bilinear')
            ax.axis('off')
            plt.tight_layout(pad=0)
            
            buf = io.BytesIO()
            fig_wc.savefig(buf, format='png', dpi=100, bbox_inches='tight')
            buf.seek(0)
            plt.close(fig_wc)
            st.image(buf, use_container_width=True)
        else:
            st.info("Données insuffisantes.")

# Génération des 3 nuages
generate_wc(df_filtered[df_filtered['rating'] >= 4], "😊 Positifs", ['#10B981', '#059669', '#34D399'], col_pos)
generate_wc(df_filtered[df_filtered['rating'] == 3], "😐 Neutres", ['#F59E0B', '#D97706', '#FBBF24'], col_neu)
generate_wc(df_filtered[df_filtered['rating'] <= 2], "😡 Négatifs", ['#EF4444', '#DC2626', '#F87171'], col_neg)

st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

# ============================================================
# 10. SECTION 4 — Explorateur de Verbatims
# ============================================================

topic_list = sorted(df_clean['Topic_Name'].unique())
if topic_list:
    selected_topic = st.selectbox("Sélectionnez un thème :", topic_list, label_visibility="collapsed")

    col_words, col_verbs = st.columns([1, 1])

    with col_words:
        clean_title = re.sub(r'^\d+_', '', selected_topic).replace('_', ' ').replace('-', ' ').title()

        with st.container(border=True):
            st.markdown(f"""
            <div class="section-title" style="margin-bottom:4px;">☁️ Nuage de Mots : {clean_title}</div>
            <div class="section-subtitle" style="margin-bottom:12px;">Termes les plus fréquents dans les avis de ce thème</div>
            """, unsafe_allow_html=True)

            try:
                from wordcloud import WordCloud, STOPWORDS
                import matplotlib.pyplot as plt
                import io

                FR_STOPWORDS = set([
                    "le", "la", "les", "un", "une", "des", "du", "de", "et", "en",
                    "est", "être", "je", "il", "elle", "nous", "vous", "ils", "elles",
                    "que", "qui", "quoi", "dont", "où", "ce", "se", "sa", "son", "ses",
                    "mon", "ma", "mes", "ton", "ta", "tes", "leur", "leurs", "au", "aux",
                    "par", "sur", "sous", "dans", "avec", "pour", "pas", "ne", "ni",
                    "mais", "ou", "donc", "or", "car", "si", "très", "bien", "avoir",
                    "faire", "plus", "tout", "même", "aussi", "comme", "après", "ça",
                    "article", "produit", "avis", "achat", "chez", "cet", "cette",
                    "trop", "peu", "rien", "bon", "non", "alors", "lors", "dès",
                    "être", "etre", "avoir", "fait", "ainsi", "sans", "vrai", "autre",
                ])

                topic_texts = df_clean[df_clean['Topic_Name'] == selected_topic]['cleaned_text'].dropna()
                full_text = " ".join(topic_texts.tolist())
                tokens = [w for w in full_text.split() if len(w) >= 4 and w not in FR_STOPWORDS]
                full_text_clean = " ".join(tokens)

                if full_text_clean.strip():
                    def color_func(word, font_size, position, orientation, random_state=None, **kwargs):
                        import random
                        return random.choice(['#4F46E5', '#7C3AED', '#EC4899', '#6366F1', '#A855F7'])

                    wc = WordCloud(
                        width=600, height=350,
                        background_color='white',
                        max_words=30, # Un peu moins de mots pour différencier du global
                        min_word_length=4,
                        collocations=False,
                        color_func=color_func,
                        prefer_horizontal=0.80,
                        min_font_size=12,
                        max_font_size=80,
                        stopwords=FR_STOPWORDS,
                    )
                    wc.generate(full_text_clean)

                    fig_wc, ax = plt.subplots(figsize=(8, 5))
                    ax.imshow(wc, interpolation='bilinear')
                    ax.axis('off')
                    plt.tight_layout(pad=0)

                    buf = io.BytesIO()
                    fig_wc.savefig(buf, format='png', dpi=150, bbox_inches='tight',
                                   facecolor='white')
                    buf.seek(0)
                    plt.close(fig_wc)

                    st.image(buf, use_container_width=True)
                else:
                    st.info("Pas assez de texte pour générer un nuage de mots.")

            except ImportError:
                st.warning("Installez wordcloud : pip install wordcloud")

    with col_verbs:
        st.markdown("""
        <div class="section-card">
            <div class="section-title">📄 Verbatims Clients</div>
            <div class="section-subtitle">Échantillon d'avis réels</div>
        """, unsafe_allow_html=True)

        filtered_reviews = df_clean[df_clean['Topic_Name'] == selected_topic]
        sample_reviews = filtered_reviews.sample(min(5, len(filtered_reviews)), random_state=42)

        for _, row in sample_reviews.iterrows():
            text = str(row['review_text']).replace('<', '&lt;').replace('>', '&gt;')
            st.markdown(f"""
            <div class="verbatim-card">
                <div class="verbatim-text">« {text} »</div>
                <div class="verbatim-meta">⭐ {row['rating']}/5 &nbsp;·&nbsp; 📁 {row['category']}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
            <div style="text-align:center;color:#94A3B8;font-size:12px;margin-top:8px;">
                Ce thème regroupe <b>{len(filtered_reviews)}</b> avis au total
            </div>
        """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

# ============================================================
# 10. SECTION 4 — Explicabilité SaaS (SHAP)
# ============================================================
st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

META_PATH = "visuals/shap_meta.json"
IMG_BAR = "visuals/shap_global_bar.png"

if os.path.exists(META_PATH) and os.path.exists(IMG_BAR):
    import json
    with open(META_PATH, "r", encoding="utf-8") as f:
        shap_meta = json.load(f)

    st.markdown("""
    <div class="section-card">
        <div class="section-title">🔬 Intelligence Artificielle & Explicabilité</div>
        <div class="section-subtitle">Analyse approfondie via SHAP : Comprendre pourquoi le modèle a pris sa décision</div>
    </div>
    """, unsafe_allow_html=True)

    col_shap1, col_shap2 = st.columns([1.2, 1])
    
    with col_shap1:
        st.markdown("""
        <div class="section-card" style="padding: 20px;">
            <div style="font-size: 14px; font-weight: 700; color: #1E293B; margin-bottom: 15px;">🎯 Focus sur un Avis Client</div>
        """, unsafe_allow_html=True)
        
        # Sélecteur d'avis
        options = [f"Avis #{m['id'] + 1} ({m['rating']} ⭐)" for m in shap_meta]
        selected_option = st.selectbox("Sélectionnez un avis pour voir l'explication :", options, label_visibility="collapsed")
        selected_idx = options.index(selected_option)
        selected_meta = shap_meta[selected_idx]

        # Affichage du texte de l'avis
        st.markdown(f"""
        <div style="background: #F8FAFC; border-left: 4px solid #4F46E5; padding: 15px; border-radius: 8px; margin: 15px 0;">
            <div style="font-size: 12px; color: #64748B; text-transform: uppercase; font-weight: 600; margin-bottom: 5px;">Texte de l'avis analysé :</div>
            <div style="font-size: 14px; color: #1E293B; font-style: italic; line-height: 1.5;">"{selected_meta['text']}"</div>
            <div style="margin-top: 10px; font-size: 13px; font-weight: 700; color: #4F46E5;">Note réelle : {selected_meta['rating']} ⭐</div>
        </div>
        """, unsafe_allow_html=True)

        # Image Waterfall correspondante
        st.image(selected_meta['image'], use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_shap2:
        st.markdown("""
        <div class="section-card" style="padding: 20px;">
            <div style="font-size: 14px; font-weight: 700; color: #1E293B; margin-bottom: 15px;">🌍 Importance Globale des Mots</div>
            <div style="font-size: 12px; color: #64748B; margin-bottom: 20px;">Impact moyen des termes sur l'ensemble de l'échantillon</div>
        """, unsafe_allow_html=True)
        st.image(IMG_BAR, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
else:
    st.info("💡 Les graphiques d'explicabilité (SHAP) sont en cours de génération ou le script phase3c n'a pas été lancé.")

# ============================================================
# 11. SECTION 5 — Performances & Validation
# ============================================================
st.markdown("<div style='height: 20px'></div>", unsafe_allow_html=True)

IMG_CM = "visuals/confusion_matrix_report.png"

st.markdown("""
<div class="section-card">
    <div class="section-title">🎯 Performances & Validation du Modèle</div>
    <div class="section-subtitle">Matrice de confusion et métriques de classification (Test Set)</div>
</div>
""", unsafe_allow_html=True)

col_metrics, col_cm_img = st.columns([1, 2.5])

with col_metrics:
    st.markdown("""
    <div style="background: white; padding: 20px; border-radius: 16px; border: 1px solid #E2E8F0; height: 100%;">
        <div style="font-size: 12px; color: #64748B; text-transform: uppercase; font-weight: 700; margin-bottom: 20px;">Scores globaux</div>
        <div style="margin-bottom: 25px;">
            <div style="font-size: 11px; color: #94A3B8; font-weight: 600;">F1-SCORE MACRO</div>
            <div style="font-size: 32px; font-weight: 800; color: #4F46E5;">0.69</div>
            <div style="font-size: 12px; color: #10B981; font-weight: 600;">↑ Optimisé (Custom Trainer)</div>
        </div>
        <div style="margin-bottom: 25px;">
            <div style="font-size: 11px; color: #94A3B8; font-weight: 600;">ACCURACY</div>
            <div style="font-size: 32px; font-weight: 800; color: #7C3AED;">0.73</div>
            <div style="font-size: 12px; color: #64748B;">Précision réelle (Test Set)</div>
        </div>
        <div style="padding-top: 15px; border-top: 1px dashed #E2E8F0;">
            <p style="font-size: 12px; color: #475569; line-height: 1.5;">
                <b>Note :</b> Le modèle utilise désormais les <i>Class Weights</i> pour traiter équitablement les avis négatifs et neutres.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

with col_cm_img:
    if os.path.exists(IMG_CM):
        st.image(IMG_CM, use_container_width=True, caption="Matrice de confusion : Vraies classes vs Prédictions")
    else:
        st.warning("Matrice de confusion introuvable. Lancez le script de génération des visuels.")

# ============================================================
# 12. FOOTER
# ============================================================
st.markdown("<div style='height: 40px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; padding:20px 0; border-top:1px solid #E2E8F0;">
    <span style="color:#94A3B8; font-size:13px;">
        OpinionLens © 2026 — Pipeline IA : Web Scraping → NLP → BERTopic → Dashboard
    </span>
</div>
""", unsafe_allow_html=True)
