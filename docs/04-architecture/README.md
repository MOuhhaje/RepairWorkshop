# Phase 4 — Architecture technique (v0.20)

Phase 4.1 validée le 8 décembre 2026 : AT-01–AT-16, sur la base du [référentiel v0.11](https://github.com/MOuhhaje/RepairWorkshop/tree/4695101f6147eb47e02d99189a13650eef638093/docs). Phase 4.2 validée le 8 décembre 2026 : AG-01–AG-12, base [v0.12](https://github.com/MOuhhaje/RepairWorkshop/tree/6c1bf3163bbd03027fcf9ebf6c770aa32c461aab/docs). Phase 4.3 validée le 8 décembre 2026 : BD-01–BD-12, base [v0.13](https://github.com/MOuhhaje/RepairWorkshop/tree/add303705e59da2583aba139d013879d2077055e/docs). Les 45 décisions métier, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 scénarios et 42 CU restent inchangés.

- [Choix technologiques validés](01-technology-decisions.md)
- [Implications MySQL 8.4 LTS](02-mysql-design-implications.md)
- [Matrice AT ↔ D/RG/EF/ENF/CT/tests](03-technology-traceability.md)
- [Arbitrages résiduels et feuille de route](04-open-architecture-decisions.md)
- [Architecture globale](05-global-architecture.md)
- [Catalogue modules](06-module-catalog.md)
- [Organisation dépôt](07-repository-organization.md)
- [Topologie Apache/PHP](08-deployment-topology.md)
- [Matrice AG](09-architecture-traceability.md)
- [ADR](adr/README.md)
- [Diagrammes](diagrams/README.md)
- [Conception MySQL (MLD, MPD, BD, DR-00–04)](database-design/README.md)
- [Traçabilité BD](database-design/07-database-traceability.md)

| Phase | Livrable | Statut |
|---|---|---|
| 4.1 | Choix technologiques | Validés, compatibilité pratique à vérifier |
| 4.2 | Architecture globale et organisation du dépôt | Validés et publiés ; détails techniques ouverts |
| 4.3 | Modèle relationnel, contraintes, index | Validés ; tailles DECIMAL résolues par D38-A ; prototype ouvert |
| 4.4 | Architecture backend, services et calculs | Validés et publiés — BK-01–10 et D38-A–F |
| 4.5 | API REST, contrats, erreurs | Validés et publiés — API-01–12 |
| 4.6 | Architecture React/Redux | Validée et publiée — FE-01–12 |
| 4.7 | Sécurité et preuve | Validée et publiée — SEC-01–12 ; détails ouverts |
| 4.8 | Transactions, concurrence, stock et relances | Validée et publiée — TR-01–16, D44-A–F |
| 4.9 | Qualité, tests, sauvegardes, CI/CD | Validée et publiée — OP-01–20 ; paramètres candidats |

Aucun code applicatif de production, migration, Dockerfile, compose.yaml, workflow ou installation créé par la phase 4. Le prototype autonome UX/UI v0.6 est distinct. Les choix de détail et versions correctives ne sont pas validés ; aucun test applicatif exécuté. L'architecture globale est validée ; Apache + PHP retenu. La topologie de référence OP-07/13/14 est validée ; images exactes et configurations restent à spécifier. Modèle MySQL validé, 31 tables dont journal technique générique ; DATETIME(6) UTC et tailles DECIMAL validées. Contrats API validés en v0.16 et complétés uniquement par API-E93 en v0.17 ; architecture frontend validée. SEC-01–12 validées en v0.18 ; API v0.17 et MPD métier inchangés. TR-01–16 et D44-A–F validées v0.19 ; OpenAPI v0.19 (94 opérations, 75 chemins). Phase 4.9 : OP-01–20 validées (v0.20) ; neuf étapes documentaires de la phase 4 validées. OpenAPI v0.19 et MPD métier inchangés. Compatibilité pratique, paramètres candidats, O11/O12, CT-09 et autres arbitrages résiduels ouverts. Aucune implémentation de production, migration, installation, configuration exécutable ou test applicatif.

- [Architecture backend v0.15](backend-design/README.md)
- [Arbitrages D38-A–F](backend-design/06-arbitrages-D38.md)
- [Traçabilité BK](backend-design/07-traceabilite-et-validation.md)

- [API REST v0.19](api-design/README.md)
- [OpenAPI 3.1.2](api-design/openapi.yaml)
- [Traçabilité API](api-design/04-traceabilite.md)

- [Architecture frontend v0.17](frontend-design/README.md)
- [Registre FE](frontend-design/08-arbitrages.md)
- [Traçabilité MF/CU/API/CT](frontend-design/06-traceabilite.md)

- [Sécurité et preuves v0.18](security-design/README.md)
- [Registre SEC et écarts](security-design/10-security-decisions.md)
- [Traçabilité SEC](security-design/09-traceability-matrix.md)

- [Transactions et fiabilité v0.19](transaction-design/README.md)
- [Registre TR/D44](transaction-design/14-transaction-decisions.md)
- [Traçabilité TR](transaction-design/13-traceability-matrix.md)

- [Conception opérationnelle v0.20](operational-design/README.md)
- [Registre OP et arbitrages](operational-design/19-operational-decisions.md)
- [Traçabilité OP](operational-design/18-traceability-matrix.md)
- [28 scénarios OPT](operational-design/17-operational-test-plan.md)


## Avenant graphique CG — 10 décembre 2026
[v0.20 + révision frontend CG](frontend-design/09-cg-revision.md) : AT-07 et FE-10 révisées, charte v2.0, prototype v0.8 autonome. Les autres décisions et l'architecture de base restent identiques ; OpenAPI v0.19, MPD, règles et tests non modifiés. 179 entrées métier/techniques historiques, 10 PT, 14 UX, 8 CG. Aucun code Laravel/React.
