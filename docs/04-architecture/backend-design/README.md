# Phase 4.4 — Architecture backend v0.15

BK-01–10 et D38-A–F validés le 8 décembre 2026. 31 modèles, 64 AS et 4 FK de support, 42 CU, 25 TX. 30 classes métier inchangées. Les noms de classes techniques sont indicatifs ; aucun code ou test. 

- [01-modeles-eloquent.md](01-modeles-eloquent.md)
- [02-catalogue-actions-workflows.md](02-catalogue-actions-workflows.md)
- [03-frontieres-et-dependances.md](03-frontieres-et-dependances.md)
- [04-dto-policies.md](04-dto-policies.md)
- [05-evenements-jobs.md](05-evenements-jobs.md)
- [06-arbitrages-D38.md](06-arbitrages-D38.md)
- [07-traceabilite-et-validation.md](07-traceabilite-et-validation.md)

## Diagrammes
- DBK-01 : [PlantUML](diagrams/DBK-01.puml) · [SVG](diagrams/DBK-01.svg)
- DBK-02 : [PlantUML](diagrams/DBK-02.puml) · [SVG](diagrams/DBK-02.svg)
- DBK-03 : [PlantUML](diagrams/DBK-03.puml) · [SVG](diagrams/DBK-03.svg)
- DBK-04 : [PlantUML](diagrams/DBK-04.puml) · [SVG](diagrams/DBK-04.svg)

SVG reconstruits à partir des mêmes nœuds/arcs des sources ; pas de compilation PlantUML ni contrôle visuel exhaustif. [MPD](../database-design/02-dictionnaire.md) et [arbitrages ouverts](../04-open-architecture-decisions.md).