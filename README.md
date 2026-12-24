# MarketPulse : TotalEnergies et BNP Paribas face au CAC 40

Projet final du module Python, Git et Linux — ESILV, équipe 15 du groupe IF4.

**Équipe :** Lina Nadine Abbes et Fares Khaddoudi.

## Présentation

MarketPulse compare l'évolution de deux actions françaises, TotalEnergies
(`TTE.PA`) et BNP Paribas (`BNP.PA`), à celle du CAC 40 (`^FCHI`).

Les données proviennent de Yahoo Finance via la bibliothèque `yfinance`.
Le dashboard permet de comparer les trois séries sur les mêmes dates.
Les données sont quotidiennes. Les dates absentes d'au moins une série
sont retirées pour comparer les trois instruments sur les mêmes jours.

![Dashboard MarketPulse](dashboard.jpeg)

*Exemple d'affichage du dashboard sur une période d'un an.*

## Fonctionnalités

- Graphique comparatif des trois séries en base 100.
- Rendement de chaque série sur la période sélectionnée.
- Écart de performance de chaque action par rapport au CAC 40, en points.
- Choix de la période : 1 mois, 6 mois ou 1 an.
- Affichage de la source et des dates utilisées.

## Installation

Cloner le dépôt, se placer dans son dossier, puis installer les dépendances :

```bash
pip install -r requirements.txt
```

## Lancer le dashboard

Depuis la racine du projet :

```bash
python src/app/dashboard.py
```

Ouvrir ensuite l'adresse affichée dans le terminal, généralement
`http://127.0.0.1:8050/`. Une connexion Internet est nécessaire pour
récupérer les données Yahoo Finance.

## Tests et vérifications

Depuis la racine du projet :

```bash
ruff check .
ruff format --check .
pytest -q
```

Les tests utilisent des prix inventés ou un faux fournisseur Yahoo afin
de vérifier les calculs sans dépendre d'une connexion à Yahoo Finance.

## Organisation du projet

| Dossier ou fichier | Rôle |
|---|---|
| `src/data/` | Récupération et préparation des données |
| `src/analytics/` | Alignement des séries et calculs de performance |
| `src/app/` | Dashboard Dash |
| `tests/` | Tests automatisés |
| `.github/workflows/` | Vérifications et workflows GitHub Actions |
| `PROJECT_SCOPE.md` | Cahier des charges du projet |

## Collaboration

Le travail est organisé avec des Issues, des branches et des Pull Requests.
Chaque PR est destinée à être relue par l'autre membre de l'équipe avant
son intégration dans `main`. Les vérifications automatiques s'exécutent
avec GitHub Actions.

## Limites

- Les rendements sont calculés à partir des cours de clôture non ajustés
  automatiquement et ne prennent pas en compte les dividendes.
- Les données Yahoo Finance peuvent être indisponibles, incomplètes ou retardées.
- Les performances affichées dépendent des dates communes disponibles.
- Le dashboard est un outil de comparaison et ne constitue pas un conseil
  en investissement.