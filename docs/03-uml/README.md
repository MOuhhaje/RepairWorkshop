# Phase 3 — Analyse et conception UML (v0.11)

Référentiel courant [v0.11](../02-requirements/00-decisions-regles-metier.md), 45 décisions validées, 87 RG, 46 EF, 34 ENF, 46 CA, 100 scénarios de validation proposés. Le modèle v0.6 est conservé dans l'historique du commit `6ab165762190fbbbee513d2b6eb0383d9c32d81b`. D24–D38 intégrées ; aucun test applicatif exécuté.

- [Contexte](01-system-context.md)
- [Acteurs](02-actors.md)
- [Catalogue CU-01–CU-42](03-use-case-catalog.md)
- [Matrice EF ↔ CU](04-traceability-matrix.md)
- [Huit diagrammes détaillés et sources PlantUML](use-case-diagrams/README.md)
- [42 spécifications textuelles](use-case-specifications/README.md)
- [Précisions résiduelles](use-case-specifications/10-open-issues.md)

- [Dix diagrammes d'activités DA-01–DA-10](activity-diagrams/README.md)
- [Traçabilité des activités](activity-diagrams/01-traceability-matrix.md)

- [Modèle de classes métier, vues, dictionnaire et contraintes](class-diagrams/README.md)
- [Traçabilité des classes](class-diagrams/04-traceabilite.md)

- [Quinze diagrammes de séquence DS-01–DS-15](sequence-diagrams/README.md)
- [Traçabilité des séquences](sequence-diagrams/01-traceability-matrix.md)

- [Huit diagrammes d'états-transitions DET-01–DET-08](state-diagrams/README.md)
- [Traçabilité des états](state-diagrams/01-traceability-matrix.md)
- [Invariants et arbitrages](state-diagrams/02-invariants-et-arbitrages.md)

11/11 livrables UML documentés : frontière, contexte, acteurs, catalogue, traçabilité, cas d'utilisation, spécifications textuelles, activités, classes séquences et états-transitions. Phase 4.1 validée en v0.12 ; prochaine étape : architecture globale (4.2). Les 20 AUX sont des choix de modélisation. Sources PlantUML non exécutées ; SVG de cas d'utilisation reconstruits ; SVG d'activités actualisés sur géométries d'origine ; vues de classes publiées. Les points UML et CL-O sont arbitrés selon D24–D38, avec détails techniques et conventions résiduelles signalés. O10 partiellement résolu par AT-01–AT-16 ; O11–O12 ouverts ; Word/Markdown v0.2 historiques.

D38 valide le report des détails tarifaires ; les 30 classes, 64 associations et 17 énumérations sont des choix de conception. Les sources PlantUML ne sont pas compilées. Aucun test exécuté.

Phase 3.6 : 15 diagrammes, 22 frontières logiques transactionnelles proposées, 34 CU principaux et 8 CU de support ou textuels ; 42 CU référencés. D01–D38 demeurent et sont complétées par D39–D45 ; D38/O10–O12 restent ouverts. Les SVG originaux sont issus d'un rendu indépendant ; aucune compilation PlantUML ni test applicatif exécutés.


Phase 3.7 : 8 DET, 47 états/projections et 113 transitions/événements. D39–D45 validées, 87 RG et 100 tests proposés. RectificationMontant est un choix de modélisation pour D43. Les sources et fiches prévalent ; SVG adaptés avec panneaux de compléments, pas de compilation PlantUML. Les modalités D44, D38, D45 et O10–O12 restent ouvertes. Aucun test applicatif ni migration.

[Architecture v0.12](../04-architecture/README.md) · [Traçabilité technique et UML](../04-architecture/03-technology-traceability.md). Modèles métier v0.11 conservés, aucun schéma SQL ni code créé.

Phase 4.2 validée en v0.13 : [architecture globale](../04-architecture/05-global-architecture.md), [quatre diagrammes d'architecture](../04-architecture/diagrams/README.md) et [matrice AG](../04-architecture/09-architecture-traceability.md). Les modèles métier v0.11 restent inchangés. Prochaine phase 4.3 : modèle relationnel MySQL.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](../04-architecture/backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.
