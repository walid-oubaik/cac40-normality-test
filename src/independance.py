# Étape 7 : les dépassements de la VaR normale sont-ils indépendants d'un jour à l'autre ?
from binomial import p_value_binomiale, SEUIL


def jours_de_depassement(rendements, var):
    """Série de Vrai/Faux : Vrai les jours où le rendement est inférieur à -VaR."""
    return rendements < -var


def tester_independance(depassements):
    """Compare P(dépassement) et P(dépassement demain | dépassement aujourd'hui), avec un test binomial."""
    p = depassements.mean()
    lendemains = depassements[depassements.shift(1) == True]
    n = len(lendemains)
    k = int(lendemains.sum())
    p_conditionnelle = k / n
    p_value = p_value_binomiale(k, n, p)
    return {
        "P(dépassement) (%)": round(p * 100, 2),
        "Jours qui suivent un dépassement": n,
        "Dont jours de dépassement": k,
        "P(dépassement demain | dépassement aujourd'hui) (%)": round(p_conditionnelle * 100, 2),
        "Rapport": round(p_conditionnelle / p, 1),
        "p-value": f"{p_value:.2e}",
        "Indépendance rejetée à 5 %": "oui" if p_value < SEUIL else "non",
    }