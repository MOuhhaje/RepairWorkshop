# Phase 7.6 — Quality & API Contract (démarrage)
Produit professionnel indépendant du cahier OFPPT. INIT-R02 explicitement validé, Next 16.5.1 / App Router / React 19.2 / TS6. Le contrat OpenAPI v0.19 (OAS 3.1.2, blob Git 17ba1eb617aba9080efb09f57c8425500500360f), MPD et règles métier restent intacts. Aucune migration.

## Preuves du run 48612825904 (066985c)
Composer lock SHA256 141187a1564cf534c19afc84ca001a0bfa79e94a56ef8637e7f9d462537b18c9 ; npm lock eeda82a9cc63f6643519fc2ace526c902f67ba9edccd44a645b9e795840cc371. Artefact 16436388240. Audit Composer sans avis, npm 0 vulnérabilité signalée ; PHPUnit 3/3 (4 assertions), Pint 19 fichiers, Larastan, TS strict, ESLint, build Next, Vitest 5/5, cinq services healthy, 15 contrôles HTTP, PDO/UTC/InnoDB. Seul Prettier a échoué sur README.md, src/app/foundation-page.tsx, src/styles/index.css, tsconfig.json. Ce run ne certifie ni HMR navigateur, persistance, livraison SMTP ni jobs. 
## Contrôles professionnels
- PHP : Pint PSR-12, Larastan niveau initial 5 à réévaluer par incréments, PHPUnit non vide. Pas d'exclusions pour masquer une erreur.
- Frontend : typecheck TS6, ESLint, Prettier, Vitest/RTL, Next build. E2E Playwright sur parcours réels et tests d'accessibilité au lot adapté.
- Contrat : Redocly CLI 2.90.0 isolé dans quality/ (Node24/npm11), lockfile propre, audit ; lint spec bloquant. Diagnostic recommended distinct, sans auto-fix. Vérifier empreinte de référence avant toute recette. Aucun changement du contrat pour faire passer le linter. Examiner toute erreur de spécification et préparer un arbitrage si nécessaire.
- Génération de types : openapi-typescript 7.13.0 a peer TypeScript ^5.x (manifest officiel), donc évaluer une toolchain isolée ou une version compatible TS6 sans modifier TS6 de l'application. Aucun type généré déclaré ici.
- Contrat runtime : comparer routes, méthodes, schémas, statuts, autorisations et erreurs lors des lots métier. La présence d'un document valide ne démontre pas 94 opérations implémentées. Les routes métier restent absentes.
- Sécurité : audit des dépendances à chaque CI ; scans images, secrets, analyse de menaces et SBOM à intégrer à la phase 7.7. Zéro avis signalé != absence de vulnérabilités. Aucun seuil arbitraire de couverture ; les invariants à risque imposent des tests explicites (D38/D43/D44/SEC/TR).
## Reproductibilité
Restaurer les deux lockfiles exacts de l'artefact, contrôler SHA256 ; ne pas régénérer ni modifier les manifestes applicatifs. Corriger seulement les quatre fichiers de formatage. Vérifier les cinq digests de base via registre Docker, pin dans compose.yaml, .env.example et Dockerfiles. Les builds dérivés (apt, installer Composer, npm global) ne sont pas encore des releases immuables attestées. Les .env existants peuvent contenir d'anciens overrides : les aligner avec l'exemple sans régénérer les secrets.
Une procédure QA ponctuelle prépare les changements dans un job lecture seule, puis versionne uniquement les fichiers autorisés sur la branche chore/next-foundation avec un job de publication isolé, sans force ni exécution de dépendances avec un jeton d'écriture. La recette suivante repart du commit publié. Aucun déploiement, aucun DDL. Résultats réels à enregistrer séparément ; aucune validation anticipée.

## Publication et nouvelle recette — 2026-12-10
- Préparation [cc939d9](https://github.com/MOuhhaje/RepairWorkshop/commit/cc939d91c66380c13296463ee96a83257cc0b8f2) ; consolidation [4792e8d](https://github.com/MOuhhaje/RepairWorkshop/commit/4792e8df962a9f54061ae74e25aac88ccb94c179).
- [Run 48614815524](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48614815524) : prepare et publish SUCCESS ; verify : installation depuis trois locks SUCCESS, contrôles applicatifs SUCCESS, contrat FAIL. Le workflow global n'est pas vert.
- composer.lock et package-lock.json sont byte-à-byte identiques aux artefacts vérifiés de 48612825904. SHA256 qualité : 6d032a70c49fb9ee739ae06da0e7d15f6d20ec07618b1f3b9dcac70cf1a7a24c. Git blobs : composer 4cf0357ee699c2a38f411609746653dc31560ada ; npm 2ebf24b6650c322d21687c2f6e87b8e44246d751 ; quality 2b5d2baa530786b49c28908616af077a28c13434. Vérification locale de l'archive du patch, empreintes Git et réinstallation sans drift. Audits Composer/npm/quality : aucun avis signalé lors du run. 4 fichiers reformatés par Prettier verrouillé (casse des hex CSS sans changement de valeur).
- Images de base épinglées dans Compose, .env.example et Dockerfiles applicables, résolues par registre et démarrées/buildées sur Linux runner : PHP sha256:d957bad3ee176f590dd7585c24cbd995e1635d203225d82d0cace11422793e34 ; Node sha256:f3690d9da7fcdea20facb2f14f08cbd0f6e442164d8b4bae44f11e850597b48f ; HTTPD sha256:1552368e778f980c8efecc72dbe224ce3bdb6d79fa15c622bfd1f19ee0912cbc ; MySQL sha256:32e5836cf9530d670b55a27114f647c7d6bca27efacb87b47f83b41e7362c378 ; Mailpit sha256:1c0beb8db617aa61841cfcbb166529a6c246f606059038e3b0bf08d609fbfb3d. Dérivés dev non attestés comme releases immuables, paquets apt et installateur Composer à verrouiller pour production.
- Job verify 149397736431, SHA 4792e8d : PHPUnit 3 tests/4 assertions, Pint 19 fichiers, Larastan sans erreur, TS6, ESLint, Prettier, Next build, Vitest 5 tests, 5 services healthy, 15 HTTP PASS, MySQL 8.4.13 UTC/InnoDB. 10 groupes CHECK PASS ; pas de migration, worker/scheduler désactivés. Un fichier non suivi frontend/AGENTS.md est apparu après l'exécution Next ; contenu non inspecté, non publié, examiner sa provenance avant éventuel suivi/exclusion. Pas d'attestation de HMR navigateur, livraison SMTP, persistance ni production.
- Diff depuis 066985c jusqu'à 4792e8d : 9 ajouts, 13 modifications, 0 suppression, 632 blobs inchangés dont 423 protégés. OpenAPI blob 17ba1eb617aba9080efb09f57c8425500500360f et MPD intacts.

## QA-C01 — non-conformité de nom de composant (ouverte)
Redocly CLI 2.90.0, ruleset spec : 1 erreur, spec-components-invalid-map-name. OpenAPI v0.19 ligne 6661, schéma PieceLimitée ; unique référence ligne 2573. OAS 3.1.2 §4.8.7.1 impose les noms de composants selon ^[a-zA-Z0-9.\\-_]+$. [Spécification](https://spec.openapis.org/oas/v3.1.2.html#components-object). Le contrôle textuel indépendant confirme 75 chemins, 94 opérations et IDs uniques, 119 schémas, 1091 références internes (129 distinctes, toutes résolues au niveau des composants) ; GET42 POST40 PUT3 PATCH7 DELETE2. Ce n'est pas une validation complète.
Proposition à autoriser séparément : renommer uniquement la clé PieceLimitée → PieceLimitee et le $ref correspondant, sans changer payload, schéma, routes, propriétés, règles ou MPD. Conserver v0.19 historique, enregistrer un correctif contractuel versionné et revalider. Aucun ignore-file ni désactivation de règle. La revue recommended n'a pas été exécutée dans ce run à cause de l'échec spec ; elle doit être exécutée indépendamment. Typegen reste à étudier ; openapi-typescript 7.13.0 déclare peer TS ^5.x, outillage isolé candidat, application TS6 inchangée.
La phase 7.6 est démarrée, non clôturée. La recette FT intégrale n'est pas certifiée. Main reste 1f2c519.

## QA-C01 — autorisé le 10 décembre 2026
Révision active `docs/04-architecture/api-design/openapi-v0.19.1.yaml`, historique `openapi.yaml` intact. Exactement trois lignes changent (4 version, 2573 ref, 6661 nom). Contrôle réversible de texte : après inversion de ces trois modifications, égalité exacte avec v0.19 ; toutes routes/propriétés/permissions/règles inchangées. 94 opérations, 75 chemins, 119 schémas conservés. OAS 3.1.2 inchangé. Typegen openapi-typescript 7.13.0/TS5.9.3 isolés dans quality ; TS6 frontend conservé. Fichier généré versionné par workflow restreint ; garde et six tests de mutation, Redocly spec/recommended indépendants, typecheck TS6 et vérification de dérive réels à exécuter. Lint/format excluent exactement le fichier généré, pas le typecheck ; sortie comparée avec le générateur verrouillé. Pas de nouvelle règle métier, ni migration, ni prétention à une conformité HTTP de 94 opérations non réalisées. Rapport final à compléter selon résultats.

## Clôture de la phase 7.6 — preuves du 10 décembre 2026

| Preuve | Résultat observé |
|---|---|
| [Run contractuel 48616702374](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48616702374) | SUCCESS, prepare/publish/verify SUCCESS |
| [Run Docker 48616702551](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48616702551) | SUCCESS, commit e39b84a6420fb9739afb50d1443077874803c0a5 |
| Redocly spec | 0 erreur, 0 avertissement, code 0 |
| Redocly recommended | 0 erreur, 2 avertissements, code 0 |
| Garde de contrat | 6/6 tests (historique, route, schéma, ref, version et delta exact) |
| Génération | openapi-typescript 7.13.0 + TS5.9.3 isolés, fichier généré 5714 lignes |
| Dérive générée | --check PASS ; mutation volontaire FAIL attendu ; restauration PASS |
| Compatibilité | typecheck TS6, ESLint, Prettier, Vitest 5/5 et build Next réussis avec le fichier généré |
| Réinstallation | commit f3f1db942e79687bb00d3a7ac90c161d19b626b6, npm ci, audit, garde, spec et --check PASS ; empreintes lock/types inchangées, typecheck TS6 PASS |
| Docker | 10 groupes CHECK PASS, PHPUnit 3/3, Vitest 5/5, 15 HTTP, 5 services healthy, PDO MySQL 8.4.13 UTC/InnoDB |
| Audit | aucun avis signalé sur les dépendances contrôlées, pas une garantie de sécurité exhaustive |

[Artefact QA-C01 (rapports et patch)](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48616702374/artifacts/16437973221). Les contrôles Docker complets ont été exécutés sur e39b84a ; la préparation contractuelle a testé les types générés avec le frontend complet, puis le job verify a contrôlé le commit f3f1db9 depuis un clone propre. Ne pas prétendre que tous ces tests ont été exécutés sur un même SHA. Le rapport final documentaire ne change aucun code.

## Intégrité et versionnage
- Contrat actif : openapi-v0.19.1.yaml, blob ec5ba07d07a985a75cce07be02aa211ddede2ad9 ; historique : openapi.yaml, blob 17ba1eb617aba9080efb09f57c8425500500360f.
- Types générés : frontend/src/shared/api/generated/openapi.ts, blob b628f418b774bbd432f8458f4254a9a1818ffc3d. Lock quality : f881ec7d21628047d820dda2790177a7f693af49. Locks applicatifs inchangés.
- Comparaison 82fef42 → f3f1db9 : 6 ajouts, 12 modifications, aucune suppression ; 415 blobs protégés inchangés (backend, historique OpenAPI, MPD, sécurité, transactions, exigences/UML et UX dans le périmètre vérifié). Les changements documentaires OP-04/05 explicites définissent la stratégie professionnelle, sans règle métier nouvelle.
- QA-C01 résolu. Garde de delta exact, génération et contrôle de dérive versionnés. Aucune migration ni endpoint métier.

## Gouvernance : deux avertissements ouverts
| ID | Règle | Décision proposée |
|---|---|---|
| QA-C02 | info-license : info sans license | Fixer le régime de licence de l'API lors de l'arbitrage commercial/juridique ; ne pas inventer une licence. |
| QA-C03 | no-unused-components : TypeEvenementReservation, ligne 5457 | Examiner sa destination au lot Stock/Réservations ; aucune suppression, référence ou modification de schéma sans justification. |
Redocly recommended retourne 0 ; ces avertissements sont tracés, non masqués. Les identifiants QA-C02/03 sont des tickets de suivi proposés, pas de nouveaux arbitrages validés. La phase 7.6 est close pour le socle qualité et le contrat statique. La conformité HTTP métier sera vérifiée progressivement après implémentation des opérations. Le pipeline contractuel de cette correction est ponctuel ; intégrer les commandes en CI permanente lecture seule à la phase 7.7. Aucune certification FT intégrale : HMR navigateur, persistance, SMTP, jobs, sécurité des images dérivées et recette FT restent à faire. Avertissements de dépréciation Node/actions à examiner en 7.7, pas un échec des tests. Main non fusionnée. 
