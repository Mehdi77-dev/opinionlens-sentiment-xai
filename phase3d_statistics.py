"""
=============================================================================
Phase 3D - Validation Statistique (Chi-deux)
=============================================================================
"""

import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
import os
import json

def run_statistical_test():
    print("=" * 60)
    print("PHASE 3D : Validation Statistique (Test du Chi-deux)")
    print("=" * 60)

    DATA_PATH = "data/reviews_with_topics.csv"
    if not os.path.exists(DATA_PATH):
        print(" [!] Erreur : Fichier reviews_with_topics.csv introuvable.")
        return

    df = pd.read_csv(DATA_PATH)
    df_clean = df[df['Topic'] != -1]

    print(f"\n[1/2] Table de contingence...")
    contingency_table = pd.crosstab(df_clean['Topic_Name'], df_clean['rating'])
    
    print("[2/2] Calcul Chi-deux...")
    chi2, p, dof, expected = chi2_contingency(contingency_table)

    print(f"Chi2: {chi2:.2f}, P-Value: {p:.4e}")

    alpha = 0.05
    is_sig = p < alpha
    
    if is_sig:
        print("RESULTAT : SIGNIFICATIF")
    else:
        print("RESULTAT : NON SIGNIFICATIF")

    stats_res = {
        "chi2": float(chi2),
        "p_value": float(p),
        "is_significant": bool(is_sig)
    }
    
    with open("data/stats_results.json", "w") as f:
        json.dump(stats_res, f)
    print("\n[OK] Resultats sauvegardes dans data/stats_results.json")

if __name__ == "__main__":
    run_statistical_test()
