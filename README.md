# La loi normale sous-estime-t-elle le risque du CAC 40 ?

Projet Python : tester si les rendements journaliers du CAC 40 (2010-2026) suivent une loi normale, et mesurer les conséquences sur l'estimation du risque (Value at Risk).

🚧 **Projet en cours** : livraison prévue en janvier 2027.

---

## La question

En finance, on suppose souvent que les rendements journaliers suivent une **loi normale** : il suffit alors d'une moyenne et d'un écart-type pour décrire le risque. C'est notamment l'hypothèse du modèle de **Black-Scholes**, pour les rendements **logarithmiques** : $\ln(P_t / P_{t-1})$.

À première vue, l'histogramme des rendements du CAC 40 a bien une forme de cloche. Mais **une forme de cloche ne veut pas dire loi normale** : la différence se cache dans les extrémités, c'est-à-dire les jours de très fortes baisses ou hausses, justement ceux qui comptent pour mesurer le risque.

Ce projet cherche donc à répondre à deux questions :

1. Les rendements logarithmiques journaliers du CAC 40 sont-ils compatibles avec une loi normale ?
2. Si l'on mesure le risque avec une loi normale, est-ce que l'on **sous-estime** les grosses pertes ?

---

## Lien avec mes autres projets

Ce projet est la suite directe de mon [backtest](https://github.com/walid-oubaik/backtest-engine) : il utilise les mêmes données du CAC 40 (2010-2026).

Il vérifie aussi une hypothèse de mon [pricer d'options](https://github.com/walid-oubaik/quant-options-pricer) : le modèle de Black-Scholes suppose que les rendements logarithmiques suivent une loi normale. Je teste si cette hypothèse est réaliste sur des données réelles.

---

## Plan

1. Comparer la **Value at Risk calculée avec la loi normale** et la **Value at Risk observée** sur les données réelles (VaR historique).
2. Compter les jours où la perte dépasse la VaR normale, puis vérifier avec un **test binomial** si ces dépassements sont plus fréquents que prévu.
3. Conclure : la loi normale sous-estime-t-elle les pertes extrêmes du CAC 40 ?

---

## Méthode de travail

- des **données réelles** (indice CAC 40, ^FCHI, via yfinance), incluses dans le dépôt pour que les résultats soient reproductibles ;
- **uniquement des résultats obtenus en lançant le code** ;
- des **tests automatisés** (pytest) sur des exemples calculés à la main ;
- un README final avec, pour chaque partie : **Objectif / Méthode / Résultat / Interprétation**, et les limites du projet.

---

## Structure du dépôt

```
cac40-normality-test/
├── data/          # prix du CAC 40 (2010-2026)
├── src/           # code Python
├── tests/         # tests automatisés
├── figures/       # graphiques
├── resultats/     # tableaux de résultats
└── requirements.txt
```

---

*Projet réalisé par Walid Oubaik.*
