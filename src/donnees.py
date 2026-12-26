# Chargement des prix du CAC 40 et calcul des rendements logarithmiques
from pathlib import Path
import pandas as pd
import numpy as np

chemin_donnees = Path(__file__).parent.parent / "data" / "cac40.csv"


def charger_prix():
    """Charge les prix de clôture du CAC 40 depuis le fichier CSV."""
    donnees = pd.read_csv(chemin_donnees, index_col="Date", parse_dates=True)
    return donnees["Close"]
def calculer_rendements_log(prix):
    """Calcule les rendements logarithmiques journaliers : ln(P(t) / P(t-1))."""
    return np.log(prix / prix.shift(1)).dropna()