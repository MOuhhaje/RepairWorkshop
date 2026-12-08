# RepairWorkshop — Phase 4.7 : sécurité et preuves (v0.18)

Base [v0.17](https://github.com/MOuhhaje/RepairWorkshop/tree/47509ffd0651231120fd1aa76d2b6ce2d7afd37d). Validation explicite des SEC-01–12 ; 125 décisions et compléments antérieurs conservés, 137 au total. Conception uniquement. Les 45 D, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 T, 42 CU, 31 tables du MPD (dont journal générique), 93 opérations HTTP et 13 slices restent inchangés. Aucun ajout OpenAPI, aucune migration, aucun code ni test exécuté.

## Documents
- [01 — Architecture de sécurité](01-security-architecture.md)
- [02 — Authentification et sessions](02-authentication-sessions.md)
- [03 — Vérification e-mail](03-email-verification.md)
- [04 — Autorisations et projections](04-authorization-policies.md)
- [05 — Protection des données et OWASP](05-data-protection-owasp.md)
- [06 — Preuves numériques](06-digital-evidence.md)
- [07 — Audit et journal](07-audit-logging.md)
- [08 — Scénarios de sécurité](08-security-tests.md)
- [09 — Matrice de traçabilité](09-traceability-matrix.md)
- [10 — Registre SEC et arbitrages ouverts](10-security-decisions.md)

## Diagrammes
- DSEC-01 — Architecture de sécurité : [SVG](diagrams/DSEC-01.svg) · [PlantUML](diagrams/DSEC-01.puml)
- DSEC-02 — Cycle de vie session : [SVG](diagrams/DSEC-02.svg) · [PlantUML](diagrams/DSEC-02.puml)
- DSEC-03 — Sanctum et CSRF : [SVG](diagrams/DSEC-03.svg) · [PlantUML](diagrams/DSEC-03.puml)
- DSEC-04 — Production des preuves : [SVG](diagrams/DSEC-04.svg) · [PlantUML](diagrams/DSEC-04.puml)

## Sources de référence
- [Exigences non fonctionnelles](../../02-requirements/02-non-functional-requirements.md), [politiques métier](../../02-requirements/08-business-policies.md), [tests T](../../02-requirements/06-test-plan.md).
- [CU01–04](../../03-uml/use-case-specifications/01-authentification.md), [architecture](../05-global-architecture.md), [MPD](../database-design/02-dictionnaire.md), [intégrité](../database-design/05-integrite-et-projections.md).
- [DTO et Policies](../backend-design/04-dto-policies.md), [événements/jobs](../backend-design/05-evenements-jobs.md), [D38-A–F](../backend-design/06-arbitrages-D38.md).
- [OpenAPI v0.17](../api-design/openapi.yaml), [conventions](../api-design/02-conventions-contrats.md), [erreurs](../api-design/03-erreurs.md), [FE](../frontend-design/README.md), [écarts FE](../frontend-design/07-ecarts-tests.md).
- Références techniques pour vérification avant réalisation : [Laravel Sanctum](https://laravel.com/docs/13.x/sanctum), [sessions](https://laravel.com/docs/13.x/session), [hashing](https://laravel.com/docs/13.x/hashing), [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/). La rétention et les obligations juridiques marocaines restent à vérifier avec les responsables concernés ; aucun avis de conformité.

Les schémas, exemples, noms et tests de ce dossier décrivent la conception, pas une implémentation. Les SVG sont des représentations statiques des mêmes nœuds/arcs que les sources PlantUML ; pas de compilation PlantUML ni contrôle d'exécution. Prochaine phase : 4.8.
