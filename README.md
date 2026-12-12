# La loi normale sous-estime-t-elle le risque du CAC 40 ?

Projet Python : tester si les rendements journaliers du CAC 40 (2010-2026) suivent une loi normale, et mesurer les conséquences sur l'estimation du risque (Value at Risk).

🚧 **Projet en cours**

---

## La question

En finance, on suppose souvent que les rendements journaliers suivent une **loi normale** : il suffit alors d'une moyenne et d'un écart-type pour décrire le risque.

À première vue, l'histogramme des rendements du CAC 40 a bien une forme de cloche. Mais **une forme de cloche ne veut pas dire loi normale** : la différence se cache dans les extrémités, c'est-à-dire les jours de très fortes baisses ou hausses, justement ceux qui comptent pour mesurer le risque.

Ce projet cherche donc à répondre à deux questions :

1. Les rendements journaliers du CAC 40 sont-ils compatibles avec une loi normale ?
2. Si l'on mesure le risque avec une loi normale, est-ce que l'on **sous-estime** les grosses pertes ?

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

## Mes autres projets

- [quant-options-pricer](https://github.com/walid-oubaik/quant-options-pricer) : évaluation d'options par Black-Scholes et Monte Carlo
- [backtest-engine](https://github.com/walid-oubaik/backtest-engine) : backtest d'une stratégie de moyennes mobiles sur le CAC 40

---

*Projet réalisé par Walid Oubaik.*
