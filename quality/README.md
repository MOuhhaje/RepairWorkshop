# Quality & API Contract

Outillage autonome, non embarqué dans Next.js. Redocly CLI 2.90.0, Node 24/npm 11. Le contrat de référence reste `docs/04-architecture/api-design/openapi.yaml`, blob Git `17ba1eb617aba9080efb09f57c8425500500360f`. Lint `spec` bloquant ; `recommended` est un diagnostic de gouvernance initial, pas une réécriture automatique. Toute divergence est enregistrée et arbitrée. La génération TypeScript et le contrôle de conformité backend réel seront ajoutés après évaluation ; openapi-typescript 7.13.0 déclare TypeScript ^5.x, donc ne pas dégrader TS6 de l'application ni ignorer le peer. Lockfile qualité à produire et auditer séparément. Aucun endpoint ajouté.

## Résultat initial
Lockfile versionné au commit 4792e8d. Audit sans avis signalé. Le lint spec détecte QA-C01 (PieceLimitée) ; aucun ignore-file. Voir [rapport](../docs/07-initialization/13-quality-api-contract.md). Revue recommended et typegen non achevés.

## QA-C01 — active revision v0.19.1
Historical `openapi.yaml` remains byte-identical. Active `openapi-v0.19.1.yaml` only changes the document version, component name and its reference. `contract:guard` rejects any other byte change, with six automated positive/negative tests. For a future approved revision, explicitly update the guard and baseline rather than bypass it.

Generator: openapi-typescript 7.13.0 + TypeScript 5.9.3 in quality only (peer ^5.x), frontend remains TS6. `npm ci`, `npm audit`, `npm run contract:test`, `npm run contract:guard`, `npm run contract:lint`, `npm run contract:review`, `npm run contract:generate`, `npm run contract:check`. Generated file versioned in frontend; no manual changes. Spec and drift are blocking, recommended runs independently and findings are tracked, not silently ignored. No runtime contract conformance claimed until endpoints exist.

## Résultats vérifiés
Run [48616702374](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48616702374) SUCCESS : Redocly spec 0/0, recommended 0 erreur/2 avertissements, 6 tests de garde, génération et dérive vérifiées, lock et types publiés au commit f3f1db9. Clone propre et TS6 PASS. Voir QA-C02/C03 dans le rapport ; ne pas inventer de licence ou supprimer un schéma. Intégrer les contrôles permanents à la CI 7.7.
