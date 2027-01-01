# Étape 6 : test binomial des dépassements de la VaR normale, vérifié par simulation Monte Carlo
from math import comb
import numpy as np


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