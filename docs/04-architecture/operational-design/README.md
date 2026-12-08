# Phase 4.9 — Conception opérationnelle v0.20

OP-01–20 validées explicitement le 8 décembre 2026. Phase 4 : neuf étapes documentaires validées ; 179 décisions et compléments métier/techniques (159 + 20), hors PT-01–10 UX. Base [v0.19](https://github.com/MOuhhaje/RepairWorkshop/tree/8a448890d8196f3d56d279fc4b5a4aaafb755029). OpenAPI v0.19 (94 opérations, 75 chemins, 119 schémas, 10 headers Idempotency-Key), MPD métier (31 tables, 256 colonnes), 25 TX, 42 CU et prototype UX/UI v0.6 conservés. 100 T + 16 FET + 20 SEC-T + 27 TRT + 28 OPT = 191 scénarios documentés/candidats, avec recouvrements ; aucun test applicatif exécuté. Les huit groupes d'assertions du moteur du prototype sont distincts.

## Documents
- [01-dependency-management](01-dependency-management.md)
- [02-code-quality-standards](02-code-quality-standards.md)
- [03-definition-of-done](03-definition-of-done.md)
- [04-testing-strategy](04-testing-strategy.md)
- [05-contract-validation](05-contract-validation.md)
- [06-docker-architecture](06-docker-architecture.md)
- [07-environments](07-environments.md)
- [08-git-workflow-versioning](08-git-workflow-versioning.md)
- [09-ci-cd-pipelines](09-ci-cd-pipelines.md)
- [10-deployment-topology](10-deployment-topology.md)
- [11-migrations-rollback](11-migrations-rollback.md)
- [12-queue-scheduler-operations](12-queue-scheduler-operations.md)
- [13-backup-disaster-recovery](13-backup-disaster-recovery.md)
- [14-observability-maintenance](14-observability-maintenance.md)
- [15-performance-capacity](15-performance-capacity.md)
- [16-academic-delivery](16-academic-delivery.md)
- [17-operational-test-plan](17-operational-test-plan.md)
- [18-traceability-matrix](18-traceability-matrix.md)
- [19-operational-decisions](19-operational-decisions.md)

## Diagrammes
- DOP-01 — Pyramide de tests : [PlantUML](diagrams/DOP-01.puml) · [SVG](diagrams/DOP-01.svg)
- DOP-02 — Contrats : [PlantUML](diagrams/DOP-02.puml) · [SVG](diagrams/DOP-02.svg)
- DOP-03 — Docker dev : [PlantUML](diagrams/DOP-03.puml) · [SVG](diagrams/DOP-03.svg)
- DOP-04 — GitHub Flow : [PlantUML](diagrams/DOP-04.puml) · [SVG](diagrams/DOP-04.svg)
- DOP-05 — CI/CD : [PlantUML](diagrams/DOP-05.puml) · [SVG](diagrams/DOP-05.svg)
- DOP-06 — Production : [PlantUML](diagrams/DOP-06.puml) · [SVG](diagrams/DOP-06.svg)
- DOP-07 — Déploiement/récupération : [PlantUML](diagrams/DOP-07.puml) · [SVG](diagrams/DOP-07.svg)
- DOP-08 — Sauvegarde/restauration : [PlantUML](diagrams/DOP-08.puml) · [SVG](diagrams/DOP-08.svg)
- DOP-09 — Observabilité : [PlantUML](diagrams/DOP-09.puml) · [SVG](diagrams/DOP-09.svg)

Sources : [AT](../01-technology-decisions.md), [AG](../05-global-architecture.md), [topologie](../08-deployment-topology.md), [BD](../database-design/README.md), [BK](../backend-design/README.md), [API](../api-design/README.md), [FE](../frontend-design/README.md), [SEC](../security-design/README.md), [TR/D44](../transaction-design/README.md), [ENF](../../02-requirements/02-non-functional-requirements.md), [CT](../../02-requirements/03-technical-constraints.md), [T](../../02-requirements/06-test-plan.md), [O11/O12](../../02-requirements/07-mvp-scope.md), [prototype](../../05-ux-ui/prototype/README.md). Aucun code applicatif, migration, installation, configuration exécutable, activation CI, tag ou déploiement. Les diagrammes sont des sources et représentations conceptuelles, non une compilation PlantUML. La phase 4 est clôturée au niveau des décisions ; recette UX, planification O11 et arbitrages résiduels restent ouverts.
