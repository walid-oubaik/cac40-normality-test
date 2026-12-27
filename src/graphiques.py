# Premier regard : histogramme des rendements logarithmiques et courbe de la loi normale
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from donnees import charger_prix, calculer_rendements_log

dossier_figures = Path(__file__).parent.parent / "figures"


def densite_normale(x, mu, sigma):
    """Densité de la loi normale N(mu, sigma²) au point x."""
    return np.exp(-(x - mu) ** 2 / (2 * sigma ** 2)) / (sigma * np.sqrt(2 * np.pi))


def tracer_histogramme_normale(rendements):
    """Trace l'histogramme des rendements et la loi normale de même moyenne et même écart-type."""
    mu = rendements.mean()
    sigma = rendements.std()
    x = np.linspace(rendements.min(), rendements.max(), 500)

    plt.figure(figsize=(10, 5))
    plt.hist(rendements * 100, bins=100, density=True, color="#2a6fdb", alpha=0.6,
             label="Rendements réels du CAC 40")
    plt.plot(x * 100, densite_normale(x, mu, sigma) / 100, color="#d62728", linewidth=2,
             label="Loi normale de même moyenne et même écart-type")
    plt.title("Rendements logarithmiques journaliers du CAC 40 (2010-2026)")
    plt.xlabel("Rendement journalier (%)")
    plt.ylabel("Densité")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.savefig(dossier_figures / "histogramme_normale.png", dpi=150)
    plt.show()


# Exécution directe : trace et enregistre le graphique
if __name__ == "__main__":
    rendements = calculer_rendements_log(charger_prix())
    tracer_histogramme_normale(rendements)