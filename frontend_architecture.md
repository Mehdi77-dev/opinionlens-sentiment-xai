# 🏗️ Document d'Architecture Frontend — OpinionLens Next.js 15

> Migration du Dashboard Streamlit (`app.py`) vers une application SaaS moderne
> **Stack cible :** Next.js 15 (App Router) · Tailwind CSS 4 · shadcn/ui · Recharts · Framer Motion

---

## 📦 1. Inventaire des Données (Data Payload)

Voici l'ensemble exhaustif des données que le frontend Next.js devra consommer depuis le backend Python. Elles sont extraites directement de l'analyse de `app.py`.

### 1.1 Sources de données actuelles

| Fichier CSV source | Colonnes utilisées | Usage dans le Dashboard |
|:---|:---|:---|
| `data/reviews_with_topics.csv` | `review_text`, `rating`, `category`, `cleaned_text`, `Topic`, `Topic_Name` | KPIs, Heatmap, Verbatims, Filtres |
| `data/topic_scores.csv` | `Topic`, `Topic_Name`, `Note_Moyenne` | Pain Points (non utilisé directement, recalculé dynamiquement) |

### 1.2 Données dérivées (calculées dans Streamlit)

| Donnée | Calcul actuel (Python) | Type |
|:---|:---|:---|
| Total des avis | `len(df_filtered)` | `number` |
| Note moyenne globale | `df_filtered['rating'].mean()` | `number` (2 décimales) |
| Nombre de Pain Points | `len(topics[Note_Moyenne < 3.0])` | `number` |
| Matrice de cooccurrence | `pd.crosstab(Topic_Name, rating)` | `matrix[string][number]` |
| Mots-clés par thème | `re.split(Topic_Name)` | `string[]` |
| Échantillon de verbatims | `df.sample(5)` par Topic_Name | `Review[]` |

### 1.3 Structure JSON idéale (Contrat d'API)

Le backend Python devra exposer **un seul endpoint** (`/api/dashboard`) ou générer un fichier JSON statique avec cette structure :

```json
{
  "meta": {
    "generatedAt": "2026-05-08T22:00:00Z",
    "datasetSize": 14869
  },

  "filters": {
    "categories": ["Beaute", "Electronique", "Livres", "Maison", "Vetements"],
    "ratings": [1, 2, 3, 4, 5]
  },

  "kpis": {
    "totalReviews": 14869,
    "averageRating": 3.01,
    "painPointsCount": 8
  },

  "painPoints": [
    {
      "topicId": 3,
      "topicName": "amazon - recevoir - jamais",
      "averageRating": 1.77,
      "reviewCount": 940
    }
  ],

  "heatmap": {
    "topics": ["amazon - recevoir - jamais", "bon - produit - prix", "..."],
    "ratings": [1, 2, 3, 4, 5],
    "matrix": [
      [569, 141, 108, 55, 67],
      [36, 89, 193, 444, 558]
    ]
  },

  "topics": [
    {
      "topicId": 0,
      "topicName": "livre - lire - histoire",
      "keywords": [
        { "word": "livre", "importance": 4 },
        { "word": "lire", "importance": 3 },
        { "word": "histoire", "importance": 2 }
      ],
      "verbatims": [
        {
          "id": "rev_001",
          "reviewText": "Très bon livre, mon fils a adoré l'histoire.",
          "rating": 5,
          "category": "Livres"
        }
      ]
    }
  ]
}
```

> [!IMPORTANT]
> Le backend doit pré-calculer toutes les agrégations. Le frontend ne doit **jamais** faire de `groupBy` ou de `crosstab`. Il ne fait que du **filtrage client-side** sur des données déjà structurées.

---

## 🧩 2. Mapping des Composants (Streamlit → Next.js)

### 2.1 Arbre des composants (Component Tree)

```mermaid
graph TD
    A["app/layout.tsx"] --> B["<Sidebar />"]
    A --> C["app/page.tsx"]
    C --> D["<DashboardHeader />"]
    C --> E["<KpiRow />"]
    E --> E1["<StatCard /> x3"]
    C --> F["<InsightsSection />"]
    F --> F1["<PainPointsTable />"]
    F --> F2["<HeatmapChart />"]
    C --> G["<TopicExplorer />"]
    G --> G1["<TopicSelector />"]
    G --> G2["<KeywordsBarChart />"]
    G --> G3["<VerbatimList />"]
    G3 --> G4["<ReviewCard /> x5"]
```

### 2.2 Tableau de correspondance détaillé

| # | Élément Streamlit | Composant Next.js | Librairie | Notes d'implémentation |
|:--|:---|:---|:---|:---|
| 1 | `st.sidebar` + selectbox + multiselect | `<Sidebar />` | Custom + shadcn `<Select />` + `<ToggleGroup />` | Fond : `bg-gradient-to-b from-indigo-950 via-purple-900 to-slate-900`. Position `fixed`, `w-64`. Les filtres pilotent un state global via `nuqs` (URL search params) |
| 2 | `st.columns(2)` + HTML KPIs | `<KpiRow />` → 3x `<StatCard />` | shadcn `<Card />` + `lucide-react` icons | Ajouter un 3e KPI (Pain Points). Fond blanc `bg-white`, `shadow-sm`, `rounded-2xl`. Icônes : `Users`, `Star`, `AlertTriangle` |
| 3 | `st.dataframe(styled)` Pain Points | `<PainPointsTable />` | shadcn `<Table />` ou `<DataTable />` + `@tanstack/react-table` | Colonne "Note Moyenne" → mini `<Progress />` coloré (rouge→orange). Tri ascendant par défaut. Badge `<Badge variant="destructive" />` pour les scores < 2.0 |
| 4 | Plotly `px.imshow` Heatmap | `<HeatmapChart />` | **`@nivo/heatmap`** ou grille CSS custom | Recharts n'a pas de heatmap native. Alternative : `grid` de `<div>` avec `style={{ backgroundColor }}` calculé dynamiquement + `<Tooltip />` shadcn au hover |
| 5 | `st.selectbox` Thème | `<TopicSelector />` | shadcn `<Select />` ou `<Command />` (searchable) | Utiliser `<Command />` (combo-box avec recherche intégrée) pour une UX premium |
| 6 | Plotly Bar horizontal (mots-clés) | `<KeywordsBarChart />` | `Recharts` `<BarChart layout="vertical" />` | Barres avec `radius={[0, 6, 6, 0]}`. Palette Viridis via `fill` dynamique |
| 7 | HTML `div` Verbatims | `<VerbatimList />` → `<ReviewCard />` | Custom + shadcn `<Badge />` | Carte avec `border-l-4 border-indigo-500`. Badge pour la note (⭐) et la catégorie. Texte en `italic` |

### 2.3 Structure de fichiers recommandée

```
src/
├── app/
│   ├── layout.tsx          # Layout global + import fonts
│   ├── page.tsx            # Page principale du dashboard
│   ├── loading.tsx         # Skeleton loader (Suspense)
│   └── globals.css         # Tailwind base + variables CSS
├── components/
│   ├── layout/
│   │   └── Sidebar.tsx
│   ├── dashboard/
│   │   ├── DashboardHeader.tsx
│   │   ├── KpiRow.tsx
│   │   ├── StatCard.tsx
│   │   ├── InsightsSection.tsx
│   │   ├── PainPointsTable.tsx
│   │   └── HeatmapChart.tsx
│   ├── explorer/
│   │   ├── TopicExplorer.tsx
│   │   ├── TopicSelector.tsx
│   │   ├── KeywordsBarChart.tsx
│   │   ├── VerbatimList.tsx
│   │   └── ReviewCard.tsx
│   └── ui/                 # shadcn/ui primitives (auto-generated)
│       ├── card.tsx
│       ├── badge.tsx
│       ├── select.tsx
│       ├── table.tsx
│       ├── tooltip.tsx
│       └── ...
├── lib/
│   ├── data.ts             # Fonctions de chargement JSON
│   └── utils.ts            # cn(), formatters
├── data/
│   └── dashboard.json      # Payload statique pré-calculé
└── hooks/
    └── useFilters.ts       # Hook custom pour le state des filtres
```

---

## ✨ 3. Bonus "Premium SaaS" — 3 Améliorations Exclusives Next.js

### 🚀 Bonus 1 : Animations d'entrée avec Framer Motion (Stagger Effect)

Dans Streamlit, tous les éléments apparaissent d'un coup sec. En Next.js, on peut orchestrer un **Stagger Effect** spectaculaire :

```tsx
// Pseudo-code conceptuel
<motion.div
  initial={{ opacity: 0, y: 20 }}
  animate={{ opacity: 1, y: 0 }}
  transition={{ delay: index * 0.1, duration: 0.4 }}
>
  <StatCard />
</motion.div>
```

- Les 3 KPIs montent doucement un par un (décalage de 100ms)
- La Heatmap apparaît avec un `fadeIn` fluide
- Chaque `<ReviewCard />` glisse depuis la droite avec un `whileInView`
- Au hover : `whileHover={{ scale: 1.02, boxShadow: "0 8px 30px rgba(0,0,0,0.12)" }}`

### ⏳ Bonus 2 : Skeleton Loaders & React Suspense

Next.js 15 App Router offre un système natif de `loading.tsx`. Pendant le chargement du JSON, l'utilisateur verra des **Skeletons** (blocs gris animés ayant la forme exacte des futurs composants) :

- Rectangles pulsants pour les KPIs (3 cartes grises)
- Grille de cellules clignotantes pour la Heatmap
- Lignes animées pour le tableau Pain Points

> [!TIP]
> Cela donne une impression de **vitesse perçue** exceptionnelle (Perceived Performance), comme sur Stripe ou Vercel Dashboard. Le cerveau de l'utilisateur "voit" la structure avant même que les données n'arrivent.

### ⚡ Bonus 3 : Filtrage Client-Side Instantané (Zero Latency)

C'est **LA** killer feature qui justifie à elle seule la migration depuis Streamlit :

| | Streamlit (Actuel) | Next.js (Cible) |
|:--|:--|:--|
| Changement de filtre | Recharge TOUT le script Python côté serveur (~2-3s) | Filtrage instantané en mémoire (~0ms) |
| Transition visuelle | Écran blanc → nouveau rendu | Animation fluide des barres Recharts qui se redimensionnent |
| État des filtres | Perdu au refresh | Persisté dans l'URL (`?category=Livres&ratings=1,2`) via `nuqs` |

Le JSON complet (~15k avis) sera chargé **une seule fois** au montage du composant, puis stocké dans un state React. Chaque interaction de filtre déclenchera un `useMemo` qui recalcule les KPIs et re-filtre les verbatims **sans aucun appel réseau**.

---

## 📐 4. Design System — Tokens Tailwind

Pour garantir la cohérence visuelle du thème "SaaS Premium", voici les tokens CSS à configurer dans `tailwind.config.ts` :

```ts
// tailwind.config.ts (extrait)
{
  theme: {
    extend: {
      colors: {
        sidebar: {
          from: '#1e1b4b',   // indigo-950
          via:  '#581c87',   // purple-900
          to:   '#0f172a',   // slate-900
        },
        surface: '#FFFFFF',
        background: '#F8FAFC',  // slate-50
        muted: '#64748B',       // slate-500
        accent: '#4F46E5',      // indigo-600
        danger: '#DC2626',      // red-600
      },
      borderRadius: {
        card: '16px',
      },
      boxShadow: {
        card: '0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.06)',
        'card-hover': '0 10px 25px rgba(0,0,0,0.1)',
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
    },
  },
}
```

---

> [!NOTE]
> Ce document est un **plan d'architecture uniquement**. Aucun code Next.js n'a été généré. La prochaine étape sera de scaffolder le projet avec `npx create-next-app@latest` et d'implémenter les composants un par un en suivant ce blueprint.
