# MarketPulse : TotalEnergies et BNP Paribas face au CAC 40

Projet final du module Python, Git et Linux — ESILV, équipe 15 du groupe IF4.

**Équipe :** Lina Nadine Abbes et Fares Khaddoudi.

Le cahier des charges complet est dans [docs/PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).
Le dossier de preuves est disponible dans [docs/EVIDENCE.md](docs/EVIDENCE.md).

## Présentation

MarketPulse compare l'évolution de deux actions françaises, TotalEnergies
(`TTE.PA`) et BNP Paribas (`BNP.PA`), à celle du CAC 40 (`^FCHI`), en
performance et en risque.

Les données proviennent de Yahoo Finance via la bibliothèque `yfinance`.
Elles sont quotidiennes. Les jours sans prix valide sont retirés, puis les
trois séries sont alignées sur leurs dates communes.

![Dashboard MarketPulse](docs/dashboardnew.jpeg)

*Le dashboard sur une période d'un an, en base 100.*

## Fonctionnalités

- Graphique des trois séries, au choix en base 100 ou en drawdown.
- Choix de la période : 1 mois, 6 mois ou 1 an.
- Tableau des indicateurs pour chaque série : rendement, écart avec le CAC 40
  en points, volatilité annualisée, drawdown maximum et corrélation avec le CAC 40.
- Affichage de la source, des dates, de la fréquence, du prix utilisé et des unités.
- Contrôle de qualité des données, avec le nombre de jours communs et les jours retirés.
- Message d'erreur clair si Yahoo Finance ne répond pas.
- Mode hors ligne sur un échantillon enregistré, signalé par un bandeau.

## Installation

Il faut Python 3.12. Cloner le dépôt, se placer dans son dossier, puis
installer les dépendances :

```bash
pip install -r requirements.txt
```

## Lancer le dashboard

Depuis la racine du projet :

```bash
./scripts/run_dashboard.sh
```

Ouvrir ensuite l'adresse affichée dans le terminal, généralement
`http://127.0.0.1:8050/`. Une connexion Internet est nécessaire pour
récupérer les données Yahoo Finance. Elles sont chargées une seule fois au
démarrage, puis le changement de période est instantané.

Sans connexion, ou si Yahoo ne répond pas, le mode hors ligne utilise
l'échantillon de `data/sample` (un an de prix enregistré le 26/12/2026) :

```bash
./scripts/run_dashboard.sh --sample
```

Un bandeau orange rappelle alors qu'il s'agit de données d'exemple et non
de données LIVE. Pour mettre l'échantillon à jour : `python scripts/make_sample.py`.

## Tests et vérifications

Depuis la racine du projet :

```bash
./scripts/check.sh
```

Le script lance les mêmes vérifications que la CI : `ruff check`,
`ruff format --check`, puis `pytest` avec la mesure de couverture, qui doit
rester au-dessus de 90 %. Les tests utilisent des prix inventés, un faux
fournisseur Yahoo ou l'échantillon hors ligne, afin de vérifier les calculs
sans dépendre d'une connexion.

## Organisation du projet

| Dossier ou fichier | Rôle |
|---|---|
| `src/data/` | Récupération Yahoo, contrôle de qualité, découpage des périodes et échantillon hors ligne |
| `src/analytics/` | Alignement des séries, calculs de performance et indicateurs de risque |
| `src/app/` | Dashboard Dash |
| `tests/` | Tests automatisés |
| `scripts/` | Vérification, lancement du dashboard et création de l'échantillon |
| `data/sample/` | Échantillon hors ligne et sa date d'extraction |
| `docs/` | Cahier des charges et capture du dashboard |
| `.github/` | Workflows GitHub Actions et modèles d'Issue et de PR |

## Collaboration

Le travail est organisé avec des Issues, des branches et des Pull Requests.
Chaque Issue a un développeur et un reviewer, et chaque PR est relue et
approuvée par l'autre membre avant son intégration dans `main`. La branche
`main` est protégée : une PR, une approbation et une CI verte sont obligatoires.

Les messages de commit suivent la convention Conventional Commits. Après
chaque intégration dans `main`, le workflow de release crée un tag de version
(`feat` donne une version mineure, `fix` un correctif) et une page Release
sur GitHub. La version de remise est à confirmer.

## Limites

- Les rendements sont calculés sur les cours de clôture non ajustés et ne
  prennent pas en compte les dividendes, ni pour les actions ni pour le
  CAC 40, qui est un indice de prix.
- Les données Yahoo Finance peuvent être indisponibles, incomplètes ou retardées.
- Les données restent celles du démarrage : pour les cours du jour, il faut
  relancer le dashboard.
- Sur 1 mois, la volatilité et la corrélation reposent sur une vingtaine de
  jours seulement.
- Le dashboard est un outil de comparaison et ne constitue pas un conseil
  en investissement.
