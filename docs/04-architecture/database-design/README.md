# Phase 4.3 — Modèle relationnel MySQL v0.14

BD-01–BD-12 validées le 8 décembre 2026. 30 tables métier + journal_technique générique, 256 colonnes candidates, 64 associations métier référencées, 17 énumérations. DATETIME(6) UTC ; DECIMAL(p,2) / DECIMAL(p,s) : tailles ouvertes D38. Pas de migration ni DDL exécutable.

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

Les cinq SVG sont des vues vectorielles produites depuis les mêmes données structurées que les sources PlantUML ; DR-00 abrège les colonnes, les vues détaillées les présentent. Registre des liens sous chaque SVG ; pas de compilation PlantUML ni validation visuelle exhaustive. Les expressions de contraintes restent à prototyper sur MySQL. Le journal générique ne remplace aucun journal métier ; pas de nouvelle classe UML. Tables techniques Laravel complémentaires à spécifier. Prochaine étape 4.4 après publication.
