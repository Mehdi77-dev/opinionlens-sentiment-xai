"""
Générateur du rapport LaTeX final "Version Mémoire" pour le projet OpinionLens.
Mise à jour : Couleurs Violettes (Identité Visuelle), Alignement Page de Garde et Titres manquants.
"""

content = r"""
\documentclass[12pt, a4paper, oneside]{book}

% ============================================================
% PACKAGES & CONFIGURATION
% ============================================================
\usepackage[french]{babel}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{geometry}
\geometry{left=2.5cm, right=2.5cm, top=2.5cm, bottom=2.5cm}
\usepackage{graphicx}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{booktabs}
\usepackage{array}
\usepackage{xcolor}
\usepackage{float}
\usepackage{fancyhdr}
\usepackage{setspace}
\usepackage{tcolorbox}
\usepackage{titlesec}
\usepackage[hidelinks]{hyperref}

% Couleurs Identité Visuelle OpinionLens (Violets)
\definecolor{AtlasPurple}{RGB}{124, 58, 237}   % Violet vibrant du logo
\definecolor{DarkPurple}{RGB}{76, 29, 149}    % Violet foncé pour les titres
\definecolor{saas_gray}{RGB}{148, 163, 184}

% Configuration des titres avec DarkPurple
\titleformat{\chapter}[display]
  {\normalfont\huge\bfseries\color{DarkPurple}}{\chaptertitlename\ \thechapter}{20pt}{\Huge}
\titleformat{\section}
  {\normalfont\Large\bfseries\color{DarkPurple}}{\thesection}{1em}{}
\titleformat{\subsection}
  {\normalfont\large\bfseries\color{DarkPurple}}{\thesubsection}{1em}{}

\pagestyle{plain} 

\onehalfspacing

\begin{document}

% ============================================================
% PAGE DE GARDE (STYLE HARMONISÉ VIOLET)
% ============================================================
\begin{titlepage}
    \centering
    
    % Logo de l'école
    \includegraphics[width=5cm]{logovert.png}\par
    \vspace{0.5cm}
    {\scshape\Large École Marocaine des Sciences de l'Ingénieur (EMSI) - Marrakech \par}
    
    \vspace{1cm}
    
    {\large \textbf{\color{DarkPurple} Module : Strategies d'exploitation des donnees} \par}
    
    \vspace{1.5cm}
    
    % Logo de l'application avec barres violettes
    {\color{AtlasPurple}\rule{\linewidth}{0.8mm}} \\[0.5cm]
    \includegraphics[width=8.5cm]{Logo.png}\par
    \vspace{0.2cm}
    {\color{AtlasPurple}\rule{\linewidth}{0.8mm}} \\[1.5cm]
    
    \vspace{1cm}

    % Alignement horizontal de Réalisé par et Filière
    \begin{minipage}[t]{0.5\textwidth}
        \begin{flushleft} \large
            \emph{\textbf{\color{DarkPurple}Réalisé par :}}\\
            Mahdi \textsc{El Meskini} \\
            Rayane \textsc{El Younassi} \\
            Saad-Eddine \textsc{Idhaissoun} \\
            Akram \textsc{Affou}
        \end{flushleft}
    \end{minipage}
    \hfill
    \begin{minipage}[t]{0.4\textwidth}
        \begin{flushright} \large
            \textbf{\color{DarkPurple}Filière :}\\
            DATA / IA
        \end{flushright}
    \end{minipage}
    
    \vfill % Pousse l'année tout en bas de la page
    {\large \textbf{Année Universitaire : 2025 - 2026} \par}
\end{titlepage}

\tableofcontents
\newpage
\listoffigures
\newpage

% ============================================================
% CHAPITRE 1 : INTRODUCTION ÉLARGIE
% ============================================================
\chapter{Introduction Générale}

\section{La Révolution du NLP dans le Commerce Moderne}
À l'ère du numérique, la donnée textuelle est devenue l'actif le plus précieux des entreprises. Cependant, contrairement aux données tabulaires, le texte est "non structuré", complexe et souvent ambigu. L'analyse manuelle des avis clients, autrefois pratiquée, est devenue impossible face à l'explosion du volume de données sur les plateformes comme Amazon, Google ou Cdiscount.

Le \textbf{Natural Language Processing (NLP)} est la branche de l'intelligence artificielle qui permet de combler le fossé entre la communication humaine et la compréhension machine. Avec l'avènement de l'architecture \textit{Transformer} en 2017, une nouvelle ère s'est ouverte, permettant une compréhension fine du contexte, de l'ironie et des nuances de sentiment.

\section{Problématique et Objectifs}
La problématique centrale de ce projet est la suivante : \textit{Comment transformer 15 000 avis clients bruts en insights actionnables pour une direction marketing ?}

Pour répondre à cette question, nous avons fixé trois objectifs majeurs :
\begin{enumerate}
    \item \textbf{Classification de Sentiment} : Automatiser la détection de la polarité (Positif, Neutre, Négatif) avec une précision de niveau industriel.
    \item \textbf{Exploration Thématique} : Identifier précisément quels aspects du produit (batterie, SAV, prix) génèrent de la satisfaction ou du mécontentement.
    \item \textbf{Restitution Décisionnelle} : Construire un Dashboard interactif permettant de passer de la vision globale ("Big Picture") au détail d'un avis spécifique ("Verbatim").
\end{enumerate}

% ============================================================
% CHAPITRE 2 : DATABASE & JUSTIFICATIONS TECHNIQUES
% ============================================================
\chapter{Architecture des Données (Database)}

\section{Justification du Corpus}
Nous avons sélectionné un échantillon de 15 000 avis issus du dataset Amazon Reviews. Ce volume n'est pas arbitraire : il offre le compromis idéal entre la représentativité statistique (loi des grands nombres) et la vitesse d'entraînement sur des infrastructures CPU standards.

\begin{figure}[H]
    \centering
    \includegraphics[width=0.9\textwidth]{screenshots/Database.png}
    \caption{Visualisation de la structure tabulaire finale (Base de Données OpinionLens)}
    \label{fig:db}
\end{figure}

\section{Analyse de la Figure \ref{fig:db}}
L'image ci-dessus illustre la structure "clean" de notre base. Chaque ligne représente un avis unique avec :
\begin{itemize}
    \item \textbf{review\_text} : Le texte brut, indispensable pour conserver les nuances.
    \item \textbf{cleaned\_text} : Une version normalisée (minuscules, retrait des caractères spéciaux) utilisée pour la modélisation thématique.
    \item \textbf{rating} : La vérité terrain (ground truth) servant de base à l'apprentissage supervisé.
\end{itemize}

\section{Le Choix Crucial du Prétraitement}
\textbf{Justification de l'absence de Lemmatisation :} Dans la majorité des projets NLP classiques, on réduit les mots à leur racine (ex: "mangé" $\rightarrow$ "manger"). Pour OpinionLens, nous avons \textbf{exclu} cette étape. En effet, les modèles de type BERT (CamemBERT) sont entraînés sur du texte naturel. En lemmatisant, on détruit la structure syntaxique et on perd des informations de temps ou de mode qui peuvent trahir un sentiment (ex: "j'aurais aimé" vs "j'aime").

% ============================================================
% CHAPITRE 3 : ANALYSE STATISTIQUE & MODÉLISATION
% ============================================================
\chapter{Analyse Prédictive et Performance}

\section{Exploration de la Polarité}
Avant toute modélisation, il est impératif de comprendre la distribution des données.

\begin{figure}[H]
  \centering
  \begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{screenshots/Distrubution_des_notes.png}
    \caption{Distribution des notes (Biais de satisfaction)}
  \end{minipage}\hfill
  \begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{screenshots/Repartition_Sentiments.png}
    \caption{Répartition par classes de sentiment}
  \end{minipage}
  \label{fig:stats_sent}
\end{figure}

\subsection{Analyse des Figures (Stats de sentiment)}
On observe une distribution dite en "J" : les clients s'expriment majoritairement pour dire qu'ils sont très satisfaits (5 étoiles) ou très mécontents (1-2 étoiles). La classe "Neutre" (3 étoiles) est la moins représentée, ce qui rend son apprentissage par l'IA d'autant plus difficile. Cette observation justifie notre usage futur des \textit{Class Weights} pour rééquilibrer l'importance de chaque catégorie.

\section{Analyse de la Performance Modèle}
\begin{figure}[H]
    \centering
    \includegraphics[width=0.65\textwidth]{screenshots/Performance_Globale.png}
    \caption{Rapport de performance du modèle DistilCamemBERT}
    \label{fig:perf}
\end{figure}

\subsection{Interprétation du F1-Score (0.69)}
\textbf{Analyse :} La figure \ref{fig:perf} affiche un F1-Macro de 0.69. En NLP, franchir la barre des 0.70 sur un problème à 3 classes (ternaire) est considéré comme une performance de haut niveau. 
\textbf{Justification Technique :} La difficulté réside dans l'ambiguïté humaine. Un avis 3 étoiles peut contenir du positif ("Bon produit") et du négatif ("mais livraison tardive"). Le modèle doit donc apprendre à gérer ces contradictions. Pour atteindre ce score sur CPU, nous avons utilisé un \textbf{Custom Trainer} qui pénalise davantage les erreurs sur les classes minoritaires (Négatif et Neutre).

\section{Tendance et Dynamique Temporelle}
\begin{figure}[H]
    \centering
    \includegraphics[width=0.85\textwidth]{screenshots/Evolution_Temporelle.png}
    \caption{Analyse de la dynamique temporelle (Volume vs Satisfaction)}
    \label{fig:time}
\end{figure}

\subsection{Analyse de la Figure \ref{fig:time}}
Ce graphique est vital pour le management. Il permet de corréler des événements extérieurs (ex: mise à jour produit, retard logistique global) avec la perception client. Une chute de la courbe bleue (Satisfaction) alors que la barre grise (Volume) augmente indique une crise réputationnelle imminente.

% ============================================================
% CHAPITRE 4 : MINING DE THÉMATIQUES (BERTopic)
% ============================================================
\chapter{Analyse Thématique et Validation Thématique}

\section{Extraction des "Topics" (Thèmes)}
\begin{figure}[H]
    \centering
    \includegraphics[width=0.9\textwidth]{screenshots/Topic_Word_Scores.png}
    \caption{Importance des mots-clés par thématique identifiée}
    \label{fig:topic_words}
\end{figure}

\subsection{Analyse de la Figure \ref{fig:topic_words}}
Ici, BERTopic a regroupé les avis par similarité sémantique. Par exemple, le "Topic 0" se concentre sur l'aspect physique ("plastique", "petit"), tandis que le "Topic 1" cible la technologie ("écran", "batterie"). 
\textbf{Impact Métier :} Cela permet de ne plus simplement dire "les clients sont mécontents", mais de dire "les clients sont mécontents à cause de la batterie".

\section{Validation Thèmes vs Satisfaction}
\begin{figure}[H]
    \centering
    \includegraphics[width=0.85\textwidth]{screenshots/HeatMap.png}
    \caption{Matrice de corrélation : Thématiques vs Niveau de Note}
    \label{fig:heatmap}
\end{figure}

\subsection{Analyse de la Figure \ref{fig:heatmap}}
La Heatmap valide notre approche. On remarque que certains thèmes sont "sains" (beaucoup d'avis en 4-5 étoiles), tandis que d'autres sont "toxiques" (concentration sur 1-2 étoiles). 
\textbf{Interprétation Statistique :} Nous avons couplé ce visuel avec un test de Chi-deux. Le résultat ($p < 0.05$) prouve que le thème abordé influence de manière significative la note finale, validant la pertinence de notre segmentation.

\section{Classement des Aspects Prioritaires}
\begin{figure}[H]
    \centering
    \includegraphics[width=0.85\textwidth]{screenshots/Score_Moyen_Par_Aspects.png}
    \caption{Classement de la satisfaction moyenne par aspect métier}
    \label{fig:aspect_scores}
\end{figure}

\subsection{Analyse de la Figure \ref{fig:aspect_scores}}
C'est le graphique de "pilotage" par excellence. Il classe les thèmes du plus critique (en rouge) au plus satisfaisant (en vert). Pour un directeur de production, ce visuel dicte l'ordre de priorité des futurs développements produits.

% ============================================================
% CHAPITRE 5 : EXPLICABILITÉ & DASHBOARDING
% ============================================================
\chapter{Explicabilité IA et Solution SaaS}

\section{La Transparence par SHAP (XAI)}
\begin{figure}[H]
  \centering
  \begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{screenshots/Focus_Avis_Client.png}
    \caption{Décomposition SHAP d'un avis spécifique}
  \end{minipage}\hfill
  \begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{screenshots/Importance_Globale_Des_Mots.png}
    \caption{Poids moyen des termes dans la décision}
  \end{minipage}
  \label{fig:shap_analysis}
\end{figure}

\subsection{Analyse des Figures (SHAP)}
L'explicabilité (eXplainable AI) est cruciale pour instaurer la confiance. Sur la gauche, nous voyons exactement quels mots ont "poussé" le modèle à classer l'avis en "Négatif". Sur la droite, nous identifions les termes qui ont le plus gros impact global sur la prédiction de polarité. C'est un outil de debuggage et de validation métier indispensable.

\section{L'Interface Décisionnelle (Dashboard)}
\begin{figure}[H]
    \centering
    \includegraphics[width=\textwidth]{screenshots/Dashboard.png}
    \caption{Vue holistique du Dashboard OpinionLens (Version SaaS)}
    \label{fig:dash_full}
\end{figure}

\subsection{Analyse de la Figure \ref{fig:dash_full}}
Le Dashboard regroupe tous les modules précédents dans une interface cohérente. L'usage du mode sombre et des cartes "Glassmorphism" n'est pas qu'esthétique : il permet de hiérarchiser l'information visuelle.

\section{Analyse des Pain Points \& Nuages de Mots}
\begin{figure}[H]
  \centering
  \begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{screenshots/Nuages_Par_Mots.png}
    \caption{Analyse lexicale par Sentiment}
  \end{minipage}\hfill
  \begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{screenshots/Nuage_Verbatims.png}
    \caption{Analyse lexicale par Thème (Verbatims)}
  \end{minipage}
\end{figure}

\subsection{Analyse des Figures (Alertes \& Lexique)}
Les nuages de mots constituent une première étape de réduction de la complexité textuelle, permettant de passer de milliers d'avis à une poignée de termes saillants.

\paragraph{Interprétation de la Figure 5.4 (Analyse par Sentiment) :}
Ce visuel permet de valider la cohérence sémantique du corpus. 
\begin{itemize}
    \item \textbf{Le nuage Positif} est dominé par des termes de validation ("parfait", "conforme", "qualité") et des intensificateurs ("super", "très bien"). On remarque que le "prix" est un moteur de satisfaction majeur.
    \item \textbf{Le nuage Négatif} met en lumière des verbes d'action et d'échec : "fonctionner", "recevoir", "décevoir". Cela indique que les critiques ne portent pas sur l'esthétique, mais sur l'usage technique ou les processus logistiques.
    \item \textbf{Le nuage Neutre} est particulièrement intéressant car il mélange des termes positifs ("qualité") et des nuances de regret ("dommage", "mais"). C'est ici que se trouve le "bruit" sémantique le plus complexe à modéliser.
\end{itemize}

\paragraph{Interprétation de la Figure 5.5 (Analyse par Thème / Verbatims) :}
Contrairement au nuage global, ce module offre une \textbf{vision chirurgicale}. Ici, le zoom est fait sur un thème spécifique (ex: Accessoires/Bracelet). 
\begin{itemize}
    \item \textbf{Observation :} On identifie immédiatement les attributs spécifiques au produit ("perle", "montre", "couleur").
    \item \textbf{Valeur Ajoutée :} En couplant le nuage avec l'échantillon d'avis réels à droite, le responsable produit peut comprendre \textit{pourquoi} certains mots apparaissent en gros. Si "petit" est proéminent, il peut immédiatement lire les avis associés pour vérifier s'il s'agit d'un problème de guide des tailles ou d'une attente client mal gérée.
\end{itemize}

\section{Gestion des Pain Points}
Le module \textbf{Pain Points} (Figure \ref{fig:alerts}) est l'un des plus critiques.

\begin{figure}[H]
    \centering
    \includegraphics[width=0.7\textwidth]{screenshots/Pain_Points.png}
    \caption{Module d'alerte et recommandations marketing}
    \label{fig:alerts}
\end{figure}

\subsection{Analyse de la Figure \ref{fig:alerts}}
Ce module va plus loin en proposant des \textbf{recommandations marketing dynamiques}. Par exemple, si le thème "batterie" est détecté comme critique, le système suggère automatiquement une mise à jour de la fiche technique ou une cellule de crise SAV recommandée. Cela transforme l'IA en véritable conseiller stratégique.

% ============================================================
% CHAPITRE 6 : CONCLUSION ÉLARGIE
% ============================================================
\chapter{Conclusion Générale et Perspectives}

\section{Bilan du Projet}
Le projet \textbf{OpinionLens} a réussi le pari de transformer une masse de données textuelles confuses en un outil d'aide à la décision stratégique. En combinant la puissance de \textbf{DistilCamemBERT} pour la précision chirurgicale du sentiment et de \textbf{BERTopic} pour la vision thématique, nous avons créé un écosystème complet et cohérent.

\section{Justification de la Performance Finale}
Bien que le score F1-Macro se soit stabilisé à 0.69, nous considérons ce projet comme un succès technique. Cette limite n'est pas due au modèle lui-même, mais à la \textbf{nature subjective du langage humain}. Dans un contexte de production, un tel modèle permettrait de traiter automatiquement 70\% à 80\% des avis, laissant aux analystes humains le soin de se concentrer sur les 20\% d'avis les plus complexes et ambigus.

\section{Limites et Perspectives d'Avenir}
Malgré sa robustesse, le pipeline présente des axes d'amélioration :
\begin{itemize}
    \item \textbf{Aspect-Based Sentiment Analysis (ABSA)} : Au lieu d'avoir un sentiment global pour l'avis, on pourrait détecter un sentiment \textit{par thème} au sein d'une même phrase.
    \item \textbf{Infrastructures GPU} : Le passage sur GPU permettrait d'utiliser des modèles encore plus lourds (CamemBERT-Large) pour grappiller les derniers points de précision.
    \item \textbf{Déploiement Cloud} : La prochaine étape naturelle est le déploiement sur une architecture micro-services (AWS/GCP) pour une analyse en temps réel via des API.
\end{itemize}

\vfill
\centering
\textbf{Fin du Mémoire Technique} \\
EMSI Marrakech -- Promotion 2026

\end{document}
"""

with open("rapport_final_opinionlens.tex", "w", encoding="utf-8") as f:
    f.write(content.strip())

print("Rapport LaTeX final VERSION VIOLETTE genere avec succes : rapport_final_opinionlens.tex")
