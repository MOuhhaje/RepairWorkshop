# Phase 4.3 — Modèle relationnel MySQL v0.14

BD-01–BD-12 validées le 8 décembre 2026. 30 tables métier + journal_technique générique, 256 colonnes candidates, 64 associations métier référencées, 17 énumérations. DATETIME(6) UTC ; DECIMAL(15,2) MAD / DECIMAL(19,6) coûts (D38-A). Pas de migration ni DDL exécutable.

- [MLD](01-mld.md)
- [Dictionnaire / MPD](02-dictionnaire.md)
- [Domaines](03-domaines-enumerations.md)
- [Clés, index et contraintes / AS](04-cles-index-contraintes.md)
- [Intégrité, projections, CI et tests](05-integrite-et-projections.md)
- [Registre BD et arbitrages](06-arbitrages.md)
- [Traçabilité BD](07-database-traceability.md)

| Diagramme | PlantUML | SVG |
| --- | --- | --- |
| DR-00 — Modèle relationnel intégral | [Source](diagrams/DR-00.puml) | [Vue](diagrams/DR-00.svg) |
| DR-01 — Identité, réception et dossiers | [Source](diagrams/DR-01.puml) | [Vue](diagrams/DR-01.svg) |
| DR-02 — Diagnostic, journal générique et devis | [Source](diagrams/DR-02.puml) | [Vue](diagrams/DR-02.svg) |
| DR-03 — Stock et interventions | [Source](diagrams/DR-03.puml) | [Vue](diagrams/DR-03.svg) |
| DR-04 — Finance | [Source](diagrams/DR-04.puml) | [Vue](diagrams/DR-04.svg) |

Les cinq SVG sont des vues vectorielles produites depuis les mêmes données structurées que les sources PlantUML ; DR-00 abrège les colonnes, les vues détaillées les présentent. Registre des liens sous chaque SVG ; pas de compilation PlantUML ni validation visuelle exhaustive. Les expressions de contraintes restent à prototyper sur MySQL. Le journal générique ne remplace aucun journal métier ; pas de nouvelle classe UML. Tables techniques Laravel complémentaires à spécifier. Phase 4.4 validée v0.15 ; prochaine étape 4.5.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).
