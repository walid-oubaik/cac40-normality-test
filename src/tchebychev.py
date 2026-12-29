# Étape 3 : jours extrêmes, comparaison entre la réalité, la loi normale et la borne de Bienaymé-Tchebychev
from pathlib import Path
from statistics import NormalDist
import pandas as pd
from donnees import charger_prix, calculer_rendements_log

dossier_resultats = Path(__file__).parent.parent / "resultats"
VALEURS_K = [2, 3, 4, 5]


def comparer_jours_extremes(rendements, valeurs_k):
    """Pour chaque k, proportion de jours à au moins k écarts-types de la moyenne : réalité, loi normale, Tchebychev."""
    mu = rendements.mean()
    sigma = rendements.std()
    n = len(rendements)
    lignes = []
    for k in valeurs_k:
        jours_extremes = (rendements - mu).abs() >= k * sigma
        reel = jours_extremes.mean()
        normale = 2 * (1 - NormalDist().cdf(k))
        tchebychev = 1 / k ** 2
        lignes.append({
            "k": k,
            "Jours réels": int(jours_extremes.sum()),
            "Réel (%)": round(reel * 100, 4),
            "Jours prévus-nrml": round(normale * n, 4),
            "Normale (%)": round(normale * 100, 4),
            "Tchebychev (%)": round(tchebychev * 100, 2),
            "Réel / normale": round(reel / normale, 1),
        })
    return pd.DataFrame(lignes)


# Exécution directe : affiche et enregistre le tableau
if __name__ == "__main__":
    rendements = calculer_rendements_log(charger_prix())
    tableau = comparer_jours_extremes(rendements, VALEURS_K)
    print(tableau.to_string(index=False))
    tableau.to_csv(dossier_resultats / "tchebychev.csv", index=False)