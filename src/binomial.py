# Étape 6 : test binomial des dépassements de la VaR normale, vérifié par simulation Monte Carlo
from pathlib import Path
from math import comb
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from donnees import charger_prix, calculer_rendements_log
from var import var_normale, NIVEAU
from depassements import trouver_depassements

dossier_resultats = Path(__file__).parent.parent / "resultats"
dossier_figures = Path(__file__).parent.parent / "figures"
SEUIL = 0.05
NB_SIMULATIONS = 10000


def p_value_binomiale(k, n, p):
    """P(N >= k) pour N de loi binomiale B(n, p), calculée par 1 - P(N <= k - 1)."""
    somme = sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k))
    return 1 - somme


def simuler_depassements(n, mu, sigma, var, nb_simulations, graine=0):
    """Nombre de dépassements de la VaR dans nb_simulations « faux CAC 40 » de loi normale N(mu, sigma²)."""
    generateur = np.random.default_rng(graine)
    nombres = []
    for _ in range(nb_simulations):
        faux_rendements = generateur.normal(mu, sigma, n)
        nombres.append(int((faux_rendements < -var).sum()))
    return np.array(nombres)


def tracer_simulation(nombres_simules, observe, attendus):
    """Histogramme des dépassements des faux CAC 40, comparé au nombre observé sur le vrai CAC 40."""
    plt.figure(figsize=(10, 5))
    plt.hist(nombres_simules, bins=range(nombres_simules.min(), nombres_simules.max() + 2),
             color="#2a6fdb", alpha=0.7, label=f"{len(nombres_simules)} faux CAC 40 (loi normale)")
    plt.axvline(attendus, color="#7f7f7f", linestyle="--", linewidth=1.5,
                label=f"Attendus : {attendus:.1f}")
    plt.axvline(observe, color="#d62728", linewidth=2.5, label=f"Vrai CAC 40 : {observe}")
    plt.title("Dépassements de la VaR normale à 99 % : simulation Monte Carlo (2010-2026)")
    plt.xlabel("Nombre de dépassements")
    plt.ylabel("Nombre de simulations")
    plt.legend(loc="upper left")
    plt.grid(alpha=0.3)
    plt.savefig(dossier_figures / "monte_carlo.png", dpi=150)
    plt.show()


def tester_version(version, rendements_estimation, rendements_test, niveau):
    """Une ligne du tableau : dépassements observés, p-value binomiale et p-value Monte Carlo."""
    mu = rendements_estimation.mean()
    sigma = rendements_estimation.std()
    var = var_normale(rendements_estimation, niveau)
    n = len(rendements_test)
    observe = len(trouver_depassements(rendements_test, var))
    p = 1 - niveau
    nombres_simules = simuler_depassements(n, mu, sigma, var, NB_SIMULATIONS)
    p_binomiale = p_value_binomiale(observe, n, p)
    p_monte_carlo = (nombres_simules >= observe).mean()
    ligne = {
        "Version": version,
        "n": n,
        "Observés": observe,
        "Attendus": round(n * p, 1),
        "p binomiale": f"{p_binomiale:.2e}",
        "p Monte Carlo": f"{p_monte_carlo:.4f}",
        "Rejet à 5 %": "oui" if p_binomiale < SEUIL else "non",
    }
    return ligne, nombres_simules, observe


# Exécution directe : tableau des deux versions et histogramme de la simulation
if __name__ == "__main__":
    rendements = calculer_rendements_log(charger_prix())
    apprentissage = rendements[:"2018-12-31"]
    test = rendements["2019-01-01":]

    ligne_totale, simules, observe = tester_version("2010-2026", rendements, rendements, NIVEAU)
    ligne_test, _, _ = tester_version("Test 2019-2026", apprentissage, test, NIVEAU)

    tableau = pd.DataFrame([ligne_totale, ligne_test])
    print(tableau.to_string(index=False))
    tableau.to_csv(dossier_resultats / "binomial.csv", index=False)
    tracer_simulation(simules, observe, len(rendements) * (1 - NIVEAU))