# RepairWorkshop — Phase 4.5 API REST (v0.17)

Base [v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355), 101 décisions et compléments conservés. 93 opérations, 74 chemins, 42 CU (41 HTTP + CU39 interne), 17 enums, 12 décisions API validées le 8 décembre 2026. Aucune implémentation.

- [Catalogue](01-endpoints.md)
- [Conventions](02-conventions-contrats.md)
- [Erreurs](03-erreurs.md)
- [Matrice CU/EF/TX/tests et permissions](04-traceabilite.md)
- [Exemples](05-exemples-payloads.md) / [JSON](exemples.json)
- [Arbitrages](06-arbitrages.md)
- [OpenAPI 3.1.2](openapi.yaml)
- [Contrôles](07-controles.md)

Conventions API-01–12 validées ; détails résiduels explicitement ouverts. Gardes validées issues de v0.15. Exceptions DELETE limitées à CU05 et CU23/FE-11, RG05/RG26, jamais de suppression historique. Ne pas générer de code/migrations avant accord.

Complément API-E93 validé en phase 4.6 : [conception frontend](../frontend-design/README.md). Aucun autre changement d’opération.
