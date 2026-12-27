# Cahier des charges - MarketPulse

## Équipe et suivi

| Rubrique | Contenu |
|---|---|
| Équipe | IF4, groupe 15 |
| Membres | Lina Nadine Abbes (@abbeslina-create) et Fares Khaddoudi (@fareskhad) |
| Référent | Steve Elanga, intervenant du module Python, Git et Linux |
| Dépôt | https://github.com/fareskhad/esilv-marketpulse-if4-t15 |
| Rôles | Chaque Issue a un développeur et un reviewer, voir le backlog plus bas. Fares gère le dépôt et intègre les PR une fois relues. |
| Validation du sujet | Sujet validé par le référent le 23/12/2026 |
| Remise | 30/12/2026, version de remise à confirmer |

## Question financière et public visé

Sur une période donnée, TotalEnergies et BNP Paribas ont-elles fait mieux ou moins bien que le CAC 40, et avec quel niveau de risque ?

Le dashboard s'adresse à quelqu'un qui veut comparer rapidement deux grandes actions françaises à leur marché : un étudiant en finance, un investisseur particulier ou un analyste qui prépare une note.

## Indice et instruments

| Série | Ticker Yahoo | Place de cotation | Rôle |
|---|---|---|---|
| TotalEnergies | TTE.PA | Euronext Paris | action, secteur de l'énergie |
| BNP Paribas | BNP.PA | Euronext Paris | action, secteur bancaire |
| CAC 40 | ^FCHI | Euronext Paris | indice de référence |

Les deux actions font partie du CAC 40, qui est donc leur indice de référence naturel. Elles viennent de deux secteurs très différents, l'énergie et la banque, qui ne réagissent pas de la même façon aux prix du pétrole et aux taux d'intérêt. Ce sont des grandes capitalisations très liquides, avec un historique complet.

Les trois séries sont disponibles gratuitement sur Yahoo Finance, sans clé d'accès, avec la bibliothèque yfinance.

## Données

- **Période** : un an glissant jusqu'à la dernière séance disponible. Les vues 1 mois et 6 mois sont découpées dans cette année, en reculant du même jour de 1 ou 6 mois.
- **Fréquence** : journalière, une ligne par séance de bourse.
- **Champ de prix** : prix de clôture non ajusté (Close, avec auto_adjust=False).
- **Hypothèse d'ajustement** : on compare des performances de prix. Le CAC 40 (^FCHI) est un indice de prix qui n'intègre pas les dividendes, donc on utilise aussi les prix non ajustés des deux actions pour que la comparaison reste cohérente. Les dividendes sont exclus des deux côtés.
- **Valeurs manquantes** : les jours sans prix de clôture, ou avec un prix nul ou négatif, sont retirés. Les dates sont triées et une date en double ne garde que sa première ligne. Les trois séries sont ensuite alignées sur leurs dates communes, et le dashboard affiche le nombre de jours communs et les jours retirés. Une série qui garde moins de 2 jours valides provoque un message d'erreur explicite.
- **Mode hors ligne** : data/sample contient un an de prix enregistré depuis Yahoo, avec sa date d'extraction. Le dashboard l'utilise avec ./scripts/run_dashboard.sh --sample et affiche alors un bandeau qui précise que ce ne sont pas des données LIVE.

## Indicateurs et graphiques

| Indicateur | Calcul |
|---|---|
| Rendement | (dernier prix / premier prix - 1) x 100, en % |
| Écart avec le CAC 40 | rendement de l'action moins rendement du CAC 40, en points |
| Volatilité annualisée | écart-type des rendements journaliers x racine de 252, en % |
| Drawdown maximum | plus forte baisse depuis un plus haut sur la période, en % |
| Corrélation avec le CAC 40 | corrélation des rendements journaliers, entre -1 et 1 |

Le graphique montre les trois séries au choix en base 100 (performance) ou en drawdown (baisse depuis le plus haut, en %).

## Page Dash et interactions

De haut en bas, la page contient :

1. le titre, et en mode hors ligne le bandeau d'avertissement
2. la liste déroulante de la période : 1 mois, 6 mois ou 1 an
3. le choix de la métrique du graphique : base 100 ou drawdown
4. un message en rouge si les données sont indisponibles
5. la source et les dates de début et de fin
6. la ligne de contexte : fréquence, champ de prix, unités, jours communs et jours retirés
7. le tableau des indicateurs, avec une ligne par série
8. le graphique

Changer la période met à jour la source, le contexte, le tableau et le graphique. Changer la métrique met à jour le graphique. Les données d'un an sont chargées une seule fois au démarrage, donc ces changements sont instantanés.

## Backlog

Les Issues sont sur https://github.com/fareskhad/esilv-marketpulse-if4-t15/issues

| Issue | Sujet | Développeur | Reviewer | PR |
|---|---|---|---|---|
| #1 | cahier des charges | Lina | Fares | #12 |
| #2 | structure et CI | Fares | Lina | #9 |
| #3 | données Yahoo | Fares | Lina | #10 |
| #4 | calculs | Fares | Lina | #11 |
| #5 | tests de toute la chaîne | Lina | Fares | #14 |
| #6 | dashboard | Fares | Lina | #13 |
| #7 | KPI et choix de période | Lina | Fares | #15 |
| #8 | README | Lina | Fares | #16 |
| #17 | qualité des données | Fares | Lina | #22 |
| #18 | messages et contexte des données | Lina | Fares | #30 |
| #19 | indicateurs de risque | Fares | Lina | #31 |
| #20 | cahier des charges complet et README | Lina | Fares | liée à l'Issue |
| #21 | scripts et mode hors ligne | Fares | Lina | #35 |
| #23 | chargement unique des données | Fares | Lina | #33 |
| #24 | base 100 ou drawdown | Lina | Fares | #34 |
| #25 | couverture des tests | Fares | Lina | #29 |
| #26 | modèles d'Issue et de PR | Lina | Fares | #32 |
| #27 | version de remise v1.0.0 | Fares | Lina | #36 |
| #28 | dossier de preuves | Lina | Fares | liée à l'Issue |

## Lancement et tests

```bash
pip install -r requirements.txt
./scripts/check.sh
./scripts/run_dashboard.sh
./scripts/run_dashboard.sh --sample
```

check.sh lance les mêmes vérifications que la CI : ruff check, ruff format --check, puis pytest avec la couverture, qui doit rester au-dessus de 90 %. Les tests n'appellent jamais Yahoo.

## Risques

| Risque | Ce qu'on a prévu |
|---|---|
| Yahoo ne répond pas pendant une démo | message d'erreur clair, puis mode hors ligne avec l'échantillon |
| Données incomplètes ou dates décalées | nettoyage, alignement sur les dates communes et rapport affiché |
| Changement de comportement de yfinance | versions figées dans requirements.txt et tests sans réseau |
| Conflits entre branches | une Issue par branche et les PR qui touchent le dashboard intégrées l'une après l'autre |

## Dépendances externes

Yahoo Finance pour les données, yfinance 1.9.0, Dash 4.5.2 et Plotly 7.3.0 pour le dashboard, pytest, pytest-cov et ruff pour la qualité, et GitHub Actions pour la CI et les releases. Python 3.12.

## Exclusions

- pas de conseil en investissement
- pas de données en temps réel : les prix sont ceux de la dernière clôture au moment du lancement
- pas de données Bloomberg
- pas de prise en compte des dividendes
- pas de mise en ligne du dashboard sur un serveur
