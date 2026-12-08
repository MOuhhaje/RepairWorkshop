# Phase 4 — Architecture technique (v0.13)

Phase 4.1 validée le 8 décembre 2026 : AT-01–AT-16, sur la base du [référentiel v0.11](https://github.com/MOuhhaje/RepairWorkshop/tree/4695101f6147eb47e02d99189a13650eef638093/docs). Phase 4.2 validée le 8 décembre 2026 : AG-01–AG-12, base [v0.12](https://github.com/MOuhhaje/RepairWorkshop/tree/6c1bf3163bbd03027fcf9ebf6c770aa32c461aab/docs). Les 45 décisions métier, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 scénarios et 42 CU restent inchangés.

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

| Phase | Livrable | Statut |
|---|---|---|
| 4.1 | Choix technologiques | Validés, compatibilité pratique à vérifier |
| 4.2 | Architecture globale et organisation du dépôt | Validés et publiés ; détails techniques ouverts |
| 4.3 | Modèle relationnel, contraintes, index | À concevoir |
| 4.4 | Architecture backend, services et calculs | À concevoir |
| 4.5 | API REST, contrats, erreurs | À concevoir |
| 4.6 | Architecture React/Redux | À concevoir |
| 4.7 | Sécurité et preuve | À concevoir |
| 4.8 | Transactions, concurrence, stock et relances | À concevoir |
| 4.9 | Qualité, tests, sauvegardes, CI/CD | À concevoir |

Aucun code, migration, Dockerfile, compose.yaml, workflow ou installation créé. Les choix de détail et versions correctives ne sont pas validés ; aucun test exécuté. L'architecture globale est validée ; Apache + PHP retenu. La topologie précise, images et configurations restent à spécifier. Prochaine étape : 4.3 — modèle relationnel MySQL.
