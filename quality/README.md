# Quality & API Contract

Outillage autonome, non embarqué dans Next.js. Redocly CLI 2.90.0, Node 24/npm 11. Le contrat de référence reste `docs/04-architecture/api-design/openapi.yaml`, blob Git `17ba1eb617aba9080efb09f57c8425500500360f`. Lint `spec` bloquant ; `recommended` est un diagnostic de gouvernance initial, pas une réécriture automatique. Toute divergence est enregistrée et arbitrée. La génération TypeScript et le contrôle de conformité backend réel seront ajoutés après évaluation ; openapi-typescript 7.13.0 déclare TypeScript ^5.x, donc ne pas dégrader TS6 de l'application ni ignorer le peer. Lockfile qualité à produire et auditer séparément. Aucun endpoint ajouté.

## Résultat initial
Lockfile versionné au commit 4792e8d. Audit sans avis signalé. Le lint spec détecte QA-C01 (PieceLimitée) ; aucun ignore-file. Voir [rapport](../docs/07-initialization/13-quality-api-contract.md). Revue recommended et typegen non achevés.
