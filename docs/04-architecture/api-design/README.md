# RepairWorkshop — Phase 4.5 API REST (v0.19)

Base [v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355), 101 décisions et compléments conservés. 94 opérations, 75 chemins, 42 CU (41 HTTP + CU39 interne), 17 enums, 12 décisions API validées le 8 décembre 2026. Aucune implémentation.

- [Catalogue](01-endpoints.md)
- [Conventions](02-conventions-contrats.md)
- [Erreurs](03-erreurs.md)
- [Matrice CU/EF/TX/tests et permissions](04-traceabilite.md)
- [Exemples](05-exemples-payloads.md) / [JSON](exemples.json)
- [Arbitrages](06-arbitrages.md)
- [OpenAPI 3.1.2](openapi.yaml)
- [Contrôles](07-controles.md)

Conventions API-01–12 validées ; détails résiduels explicitement ouverts. Gardes validées issues de v0.15. Exceptions DELETE limitées à CU05 et CU23/FE-11, RG05/RG26, jamais de suppression historique. Ne pas générer de code/migrations avant accord.

Complément API-E93 validé en phase 4.6 : [conception frontend](../frontend-design/README.md). Complément v0.19 : dix opérations avec Idempotency-Key et E94 (D44-F). Les 83 autres opérations v0.17 sont inchangées. 119 schémas ; aucun ETag/If-Match.

## Consolidation v0.19 — TR-01–16 / D44-A–F
[Conception transactionnelle](../transaction-design/README.md) : 25 TX, READ COMMITTED et verrous explicites, clés d'intention, outbox, réconciliation, révocation génération. 48h par défaut, lot UTC, expiration/libération et relance chaque minute. Seuls compléments API : E30, E39, E48, E49, E54, E64, E68, E69, E70, E72 avec Idempotency-Key et E94. Autres arbitrages ouverts. Aucun code/test.

## QA-C01 — révision contractuelle active v0.19.1
[OpenAPI actif](openapi-v0.19.1.yaml) ; [v0.19 historique inchangé](openapi.yaml). Renommage PieceLimitée → PieceLimitee, unique $ref et info.version uniquement. Aucun changement des payloads, URL, statuts, règles, sécurité ou MPD. Voir [preuve et procédure qualité](../../07-initialization/13-quality-api-contract.md).
