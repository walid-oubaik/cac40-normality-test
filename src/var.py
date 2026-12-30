# Étape 4 : VaR historique et VaR normale à 99 %
from pathlib import Path
from statistics import NormalDist
import pandas as pd
from donnees import charger_prix, calculer_rendements_log

dossier_resultats = Path(__file__).parent.parent / "resultats"
NIVEAU = 0.99


def var_historique(rendements, niveau):
    """VaR historique : opposé du quantile à (1 - niveau) des rendements réellement observés."""
    return -rendements.quantile(1 - niveau)


def var_normale(rendements, niveau):
    """VaR normale : -(mu + z * sigma), où z est le quantile à (1 - niveau) de la loi N(0, 1)."""
    mu = rendements.mean()
    sigma = rendements.std()
    z = NormalDist().inv_cdf(1 - niveau)
    return -(mu + z * sigma)


# Exécution directe : affiche et enregistre les deux VaR
