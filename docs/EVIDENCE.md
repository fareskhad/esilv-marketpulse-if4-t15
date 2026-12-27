# Dossier de preuves - MarketPulse

## Le projet en bref

| Élément | Lien ou commande |
|---|---|
| Dépôt | https://github.com/fareskhad/esilv-marketpulse-if4-t15 |
| Cahier des charges | [docs/PROJECT_SCOPE.md](PROJECT_SCOPE.md) |
| Issues | https://github.com/fareskhad/esilv-marketpulse-if4-t15/issues?q=is%3Aissue |
| Pull Requests | https://github.com/fareskhad/esilv-marketpulse-if4-t15/pulls?q=is%3Apr |
| CI et releases | https://github.com/fareskhad/esilv-marketpulse-if4-t15/actions |
| Version de remise | v1.0.0, https://github.com/fareskhad/esilv-marketpulse-if4-t15/releases/tag/v1.0.0 |
| Installer | `pip install -r requirements.txt` |
| Vérifier | `./scripts/check.sh` |
| Lancer | `./scripts/run_dashboard.sh`, ou `./scripts/run_dashboard.sh --sample` sans connexion |

## État de la CI

Chaque PR lance deux jobs GitHub Actions : `lint` (ruff check et ruff format --check), puis `test` (pytest avec la couverture). Les PR ne peuvent pas être intégrées si un job échoue. Sur `main`, au moment de la remise, les 47 tests passent avec une couverture d'environ 98 %, pour un seuil de 90 %.

Après chaque intégration dans `main`, le workflow de release repasse la CI, puis crée un tag de version et une page Release.

## Issues et PR représentatives

| Issue | PR | Ce que ça apporte | Développé par | Relu par | Intégré par |
|---|---|---|---|---|---|
| #2 | [#9](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/9) | structure du dépôt, CI et release | Fares | Lina | Fares |
| #1 | [#12](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/12) | premier cahier des charges | Lina | Fares | Fares |
| #17 | [#22](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/22) | contrôle de qualité et rapport d'alignement | Fares | Lina | Fares |
| #18 | [#30](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/30) | messages d'erreur et ligne de contexte | Lina | Fares | Fares |
| #19 | [#31](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/31) | volatilité, drawdown maximum et corrélation | Fares | Lina | Fares |
| #24 | [#34](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/34) | graphique en base 100 ou en drawdown | Lina | Fares | Fares |
| #21 | [#35](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/35) | scripts et mode hors ligne | Fares | Lina | Fares |
| #27 | [#36](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/36) | release manuelle et pages Release | Fares | Lina | Fares |

Chaque PR suit le même circuit : une branche par Issue, une description avec `Closes #`, la CI verte, une review approuvée par l'autre membre avec un commentaire qui dit ce qu'il a vérifié, puis l'intégration en squash dans `main`.

## Contributions individuelles

### Fares Khaddoudi

- **Contribution** : [PR #31](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/31), les indicateurs de risque. Ajoute `src/analytics/risk.py` (volatilité annualisée, drawdown maximum, corrélation avec le CAC 40), ses tests sur des exemples faits à la main, et le tableau des indicateurs dans le dashboard.
- **Review** : [PR #30](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/30), les messages et le contexte des données de Lina. Fares a lancé le dashboard, vérifié la ligne de contexte et le message affiché quand Yahoo échoue, puis approuvé la PR.

### Lina Nadine Abbes

- **Contribution** : [PR #34](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/34), le choix de la métrique du graphique. Ajoute `drawdown_series` dans `src/analytics/risk.py`, le choix entre base 100 et drawdown dans le dashboard, et les tests correspondants.
- **Review** : [PR #31](https://github.com/fareskhad/esilv-marketpulse-if4-t15/pull/31), les indicateurs de risque de Fares. Lina a vérifié l'annualisation de la volatilité, le drawdown sur l'exemple 100, 120, 90 et la corrélation sur les exemples construits pour valoir 1 et -1, puis approuvé la PR.

## Versions

Les tags v0.1.0 à v0.10.0 ont été créés automatiquement au fil des fonctionnalités. La version de remise, v1.0.0, a été publiée à la main avec le workflow de release, après l'intégration de toutes les Issues.