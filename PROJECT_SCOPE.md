# Cadrage du projet

Équipe IF4 groupe 15 : Lina Nadine Abbes (@abbeslina-create) et Fares Khaddoudi (@fareskhad).

## Sujet

On compare deux actions françaises à leur indice de référence.

- TotalEnergies (TTE.PA)
- BNP Paribas (BNP.PA)
- indice de référence : CAC 40 (^FCHI)

## Données

Les prix viennent de Yahoo Finance via yfinance, en journalier sur un an. Le code qui les récupère est dans src/data/yahoo.py.

## Ce que montre le dashboard

- les trois courbes en base 100 sur la même période
- le rendement de chaque action et du CAC 40 sur la période
- l'écart de chaque action avec le CAC 40, en points
- un choix de période

## Répartition

| Issue | Sujet | Développeur | Reviewer |
|---|---|---|---|
| #1 | cahier des charges | Lina | Fares |
| #2 | structure et CI | Fares | Lina |
| #3 | données Yahoo | Fares | Lina |
| #4 | calculs | Fares | Lina |
| #5 | tests | Lina | Fares |
| #6 | dashboard | Fares | Lina |
| #7 | KPI et choix de période | Lina | Fares |
| #8 | README | Lina | Fares |

## Ce que le projet ne fait pas

- pas de conseil d'investissement
- pas de données en temps réel
- pas de données Bloomberg

## Façon de travailler

Une branche et une PR par Issue. L'autre membre relit la PR avant le merge, et la CI (ruff puis pytest) doit être verte.
