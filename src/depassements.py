# Étape 5 : dépassements de la VaR normale à 99 %
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from donnees import charger_prix, calculer_rendements_log
from var import var_normale, NIVEAU

dossier_resultats = Path(__file__).parent.parent / "resultats"
dossier_figures = Path(__file__).parent.parent / "figures"


def trouver_depassements(rendements, var):
    """Jours où la perte dépasse la VaR, c'est-à-dire où le rendement est inférieur à -VaR."""
    return rendements[rendements < -var]


def resumer_depassements(version, rendements, var, niveau):
    """Une ligne du tableau : VaR utilisée, nombre de dépassements observés et attendus."""
    depassements = trouver_depassements(rendements, var)
    n = len(rendements)
    return {
        "Version": version,
        "Jours testés": n,
        "VaR (%)": round(var * 100, 4),
        "Dépassements": len(depassements),
        "Attendus": round(n * (1 - niveau), 1),
        "Proportion (%)": round(len(depassements) / n * 100, 2),
    }


def tracer_frise(rendements, var, depassements):
    """Frise des rendements journaliers, avec la VaR normale et les jours de dépassement."""
    plt.figure(figsize=(12, 5))
    plt.plot(rendements.index, rendements * 100, color="#2a6fdb", linewidth=0.5, alpha=0.6,
             label="Rendements journaliers du CAC 40")
    plt.axhline(-var * 100, color="#d62728", linestyle="--", linewidth=1.5,
                label=f"VaR normale 99 % : −{var * 100:.2f} %")
    plt.scatter(depassements.index, depassements * 100, color="#d62728", s=14, zorder=3,
                label=f"Dépassements : {len(depassements)} jours")
    plt.title("Dépassements de la VaR normale à 99 % (2010-2026)")
    plt.xlabel("Date")
    plt.ylabel("Rendement journalier (%)")
    plt.legend(loc="lower left")
    plt.grid(alpha=0.3)
    plt.savefig(dossier_figures / "depassements.png", dpi=150)
    plt.show()