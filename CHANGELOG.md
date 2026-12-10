# Historique des modifications

## Phase 7.7 — preuves CI et sécurité — 2026-12-10
- 9dda300, run 48618749432 : contrôles applicatifs, contrat et secrets réussis, scans images exécutés, gate rouge (11 occurrences critiques, 9 CVE distinctes). CI-S01 ouverte, aucune exemption.
- b6a49cc : correction couverture SBOM dev, run 48619816090 job Secrets réussi, 104/574/34 versions verrouillées intégralement recensées. Trois locks inchangés, aucun changement de contrat/MPD ni migration/déploiement. Protection main non appliquée.

## Phase 7.7 — CI professionnelle — 2026-12-10
- CI permanente en lecture seule, gates applicatives/contrat, scans Gitleaks/Trivy et SBOM Syft, Actions Node24 épinglées. Quatre workflows ponctuels archivés, prototype intact.
- Stratégie release/staging/production documentée, aucune migration/déploiement. Protection main bloquée par permissions de l'intégration ; résultats CI à consigner.

## Phase 7.6 — clôture qualité/contrat — 2026-12-10
- QA-C01 résolu : v0.19.1 active, v0.19 historique identique. Redocly spec et recommended réussis, deux avertissements de gouvernance QA-C02/C03 suivis.
- 6 tests de garde, génération TypeScript isolée et détection de dérive vérifiées ; lock/types publiés f3f1db9 et réinstallation propre réussie. Docker QA 48616702551 et contrat 48616702374 SUCCESS. Aucune migration ni règle métier modifiée. CI permanente et recette FT intégrale restantes.

## QA-C01 — révision contractuelle v0.19.1 — 2026-12-10
- Correction autorisée du nom PieceLimitée et de sa référence ; version 0.19.1 active, v0.19 intacte. Aucune modification des payloads, routes ou règles.
- Redocly, génération TypeScript isolée, garde de delta exact et tests négatifs préparés ; publication et preuves CI à vérifier. Aucun DDL/métier.

## Phase 7.6 — preuves de consolidation — 2026-12-10
- 4792e8d : deux locks applicatifs exacts et lock qualité versionnés, cinq images de base épinglées, Prettier corrigé. Run 48614815524 : 10 groupes de checks applicatifs PASS, audits sans avis, 8 tests, 15 HTTP, 5 services healthy.
- Redocly spec : QA-C01, nom de schéma PieceLimitée non conforme OAS ; aucune modification du contrat v0.19, correction à valider. Revue recommended et typegen restent à traiter. MPD et règles intacts, aucune migration. FT intégral non certifié.

## Phase 7.6 — préparation des contrôles professionnels — 2026-12-10
- INIT-R02 consolidé sur preuves du premier run Next : audits, tests, build, cinq services, HTTP et PDO ; seul formatage en échec. Restauration exacte des locks et gel des images préparés, publication et vérification conditionnées à la QA.
- Redocly CLI isolé, lint de spécification et revue de gouvernance, préservation OpenAPI/MPD ; aucun DDL ni métier. Générateur TypeScript à évaluer sans dégrader TS6.

## INIT-R02 — Next.js App Router — 2026-12-10
- Révision explicite AT/FE/INIT/AG/OP : Next 16.5.1 remplace React Router et Vite applicatif ; React/TS/Redux/Axios/CG conservés. OFPPT historique, produit professionnel autonome. Store factory, App Router et proxy port 3000 ; aucune feature ou migration. Tests et audit Docker à vérifier sur le commit.

## Phase 7.5 — résultats Docker QA — 2026-12-10
- Run 48609838996 : images construites, deux lockfiles résolus, audit Composer sans avis, audit npm bloqué sur React Router 6.30 ; aucun contournement. INIT-R01 (7.18.7) proposé, non validé.
- Run 48610714175 : réinstallation du même lock Composer sans drift, 3 tests/4 assertions, Pint 19 fichiers, Larastan et healthchecks backend/DB/Mailpit réussis ; MySQL UTC/InnoDB, zéro table. Lockfiles en artefacts, non commités. Aucun DDL, métier ni certification FT complète. Digests observés consignés, gel restant.

## Phase 7.5 — Docker Infrastructure, préparation — 2026-12-10
- Compose 7 services, 2 réseaux, 5 volumes, ports loopback, trois Dockerfiles, Apache same-origin, Vite WebSocket et scripts bootstrap/check ; profil jobs désactivé tant que DDL non autorisé. MySQL 8.4.13.1 correctif LTS candidat.
- 21/21 contrôles Apache local avec upstreams simulés, 7/7 contrôles du générateur local .env ; aucun test Docker/HMR réel déclaré par ces preuves. Workflow QA isolé pour résolution lockfiles et tests, artefacts sans secrets, pas de publication automatique. Digests et intégration effective à vérifier.
- Backend, OpenAPI, MPD, règles et arbitrages intacts ; aucune migration, aucune feature métier ni déploiement. FT 0/16 certifié à la publication initiale.

## Phase 7.4 — préparation React Foundation — 2026-12-10
- Scaffold React 19.2/TS6/Vite8, Tailwind v4, configuration registry shadcn Base UI, 35 tokens v2 et quatre logos, thème clair/sombre/système, page technique, store Redux vide, Router6.30, client Axios même origine ; ESLint/Prettier et cinq tests préparés.
- Pas de génération CLI shadcn, dépendances installées, lockfile, build ou test. Résolution backend/frontend reportée à Docker phase 7.5. Backend, MPD, OpenAPI, workflow prototype et décisions préservés ; aucun module métier. FT 0/16.

## Phase 7.3 — préparation Laravel Foundation — 2026-12-10
- Scaffold sélectif Laravel v13.11.0, manifeste PHP 8.5 / Laravel 13.46.0 et dépendances minimales, configuration, contrôles qualité et trois tests smoke préparés. Pas de migrations par défaut, modèle User, UI ni setup automatique.
- Environnement PHP 8.4.24, sans Composer/Docker ; résolution réelle, composer.lock, audit, tests et FT restent non exécutés. Aucun changement MPD/OpenAPI, React ou règles métier. Branche de travail uniquement.

## Phase 7.2 — préparation du monorepo — 2026-12-10

- Conventions professionnelles, règles d'exclusion, normalisation texte, exemple d'interpolation Compose local sans secrets, dossiers backend/frontend/docker réservés par README ; aucun framework initialisé.
- Phase 7.2 préparée sur base INIT e95abf2 ; aucune modification OpenAPI/MPD, GP, CG, AT ou workflow prototype. Fusion main bloquée lors de la préparation ; branche conservée sans force. FT 0/16 ; phases 7.3/7.4 non démarrées.

## Phase 7.1 — validation documentaire du socle INIT-01–12 — 2026-12-10

- 12 INIT explicitement validées ; branches AT/CG conservées, versions correctives proposées sous réserve de sécurité/compatibilité réelle, Docker Compose sept services/deux réseaux, monorepo séparé Laravel/React, TS strict sans baseUrl, Tailwind v4/shadcn Base UI, lockfiles et images à verrouiller.
- Documentation compatibilité, préconditions, monorepo 7.2, infrastructure, qualité/CI, plan lot B 10 JH et 16 FT publiés ; 0 FT exécuté. Workflow prototype conservé séparément, aucun test de socle réussi déclaré.
- Aucun changement de règles métier, OpenAPI v0.19, MPD, architecture v0.20 + CG ou GP. Aucune initialisation Laravel/React, installation, migration, configuration exécutable, lockfile, conteneur ni déploiement. 7.2 préparée, arbitrages résiduels maintenus.

## Phase 6 — baseline professionnelle GP-01–14 — 2026-12-10

- 14 GP explicitement validées ; 44 EF au pilote (41 M + 3 S), 2 Could reportées ; un développeur, 24 h productives/semaine, sprint 2 semaines, réserve 15 %. Produit professionnel distinct du mini-projet simplifié.
- 18 lots, 38 éléments avec critères, dépendances, PERT et réseau critique, Gantt capacitaire, 28 sprints (24 base + réserve chevauchant S24), 17 risques, releases, traçabilité EF/UX, portes de décision. 182,83 JH PERT, 188 arrondis + 29 réserve = 217 JH, 54,25 semaines théoriques solo. Correction de transcription du total P=309.
- Run QA v0.9 [48594646972](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48594646972) réussi : 24 groupes moteur et 20 essais Chromium ciblés PASS ; aucun RUX complet ou P0 déclaré clos, aucune preuve production. Limites UX transférées au backlog.
- OpenAPI v0.19, MPD, exigences, UML, architecture, charte v2.0, anciens prototypes et arbitrages résiduels préservés. O11 partiellement résolu ; O12 ouvert. Aucune initialisation ni implémentation Laravel/React.

## Prototype v0.9 — stabilisation UX — 2026-12-10
- Corrections du drawer, focus, confirmations, couleurs et impression ; jetons fictifs isolés, historique des exceptions et interventions préservé ; compte/thème. v0.8 historique intacte.
- 24 groupes moteur rejoués et 37 générations HTML contrôlées hors navigateur. Suite Playwright Chromium ciblée ; aucun succès navigateur déclaré dans ce changelog. Les limites métier, les 36 RUX et les arbitrages restent ouverts. Aucun Laravel/React ni modification API/MPD.

## Charte v2.0 — prototype v0.8 — 2026-12-10

- CG-01–08 validées : Electric Blue, Industrial Navy, Copper Orange, Geist/Geist Mono, Light/Dark/System, sidebar rétractable, RepairFlow et slogan « Repair smarter. Work better. ». Charte et tokens, design system, registre et 4 logos v2 ; charte v1.1 historique conservée.
- AT-07/FE-10 révisées : Tailwind CSS v4, shadcn/ui et Base UI remplacent Bootstrap/React Bootstrap, bibliothèques CG-06 selon besoin ; versions compatibles à vérifier. OP-01 adapté ; Redux/createAsyncThunk, React Router 6.30, TS/React, Axios/Sanctum et autres décisions inchangés. Aucun changement des CT originaux ni dérogation académique présumée.
- 27 maquettes et 1 planche design system recolorées, 8 variantes recolorées, sources historiques intactes ; prototype HTML/CSS/JS v0.8 séparé avec thème et navigation, moteur identique v0.7. 14 groupes rejoués et syntaxe JS vérifiée, aucun RUX navigateur, rendu exhaustif ou audit WCAG. Phase 5.9 ouverte ; limites fonctionnelles antérieures préservées. Aucun Laravel/React, installation, migration ou modification OpenAPI/MPD.

## UX/UI — prototype v0.7 et phase 5.8 — 2026-12-10

- UX-01–14 explicitement validées ; charte RepairFlow v1.1 claire approuvée, sombre reporté. 16 documents de consolidation, 8 planches SVG représentatives, matrices MF/PX/RUX, registre UX-A01–15 et 36 RUX non exécutés au navigateur.
- Prototype autonome v0.7 dans un dossier distinct ; v0.6 strictement préservée. Simulation enrichie : D44/E94, CRUD minimaux, comptes/session/jetons fictifs, dernier G, exceptions, investigations, suspension/reprise/échec, stock/CUMP, frais et corrections, historique, impression, recherche canonique/debounce et menu mobile. Couverture partielle ; aucune clôture UX.
- 14 groupes moteur réussis (8 historiques rejoués + 6 nouveaux), syntaxe JS et 35 générations de chaînes HTML sans DOM vérifiées. Aucun RUX navigateur, test d'impression, accessibilité AA ou test applicatif exécuté. Limites et P0 ouverts dans le rapport.
- Architecture v0.20, 179 décisions métier/techniques, MPD, OpenAPI v0.19, UML, PT-01–10 et arbitrages résiduels inchangés. Aucun Laravel/React, installation ou serveur. Mise à jour textuelle WF/MF-11/19 D44 ; pas de rendu exhaustif des SVG. Phase 5.9 : recette et validation finale.

## 0.20 — 2026-12-08

- Phase 4.9 : OP-01–20 validées ; phase 4 clôturée au niveau documentaire, 179 décisions et compléments métier/techniques hors PT. Lockfiles, qualité, DoD, stratégie de tests, contrat, sept services dev, environnements, GitHub Flow/SemVer, GitHub Actions, sécurité CI, VPS recommandé, routage TLS, migration contrôlée, jobs, sauvegarde/restauration, observabilité, performance et recette académique.
- 20 documents, DOP-01–09 en PlantUML/SVG, 28 OPT candidats et matrices OP/CT. Total 191 scénarios documentés avec recouvrements ; 100 T, 16 FET, 20 SEC-T, 27 TRT préservés. Aucun test applicatif exécuté.
- OpenAPI v0.19 (94 opérations, 75 chemins, 119 schémas), MPD (31 tables/256 colonnes), 25 TX et prototype UX/UI v0.6 préservés. Aucune modification de contrat, migration, code, installation, configuration exécutable, activation de pipeline ou réglage GitHub.
- Versions exactes, images, outils candidats, fournisseur, paramètres workers/anti-abus, couverture, RPO/RTO, rétention, seuils de monitoring/performance et O11/O12 restent ouverts. CT-09, D38/D44/D45 résiduels, FE/SEC/TR et recette UX non clos. Contrôle documentaire ciblé des statuts et références ; pas de compilation PlantUML, validation OpenAPI spécialisée ni exécution technique.

## 0.19 — 2026-12-08

- Phase 4.8 : TR-01–16 et D44-A–F validées, 159 décisions et compléments ; READ COMMITTED, verrous ordonnés, rollback/retry borné, lot complet, CUMP atomique, finance, rapprochement humain, outbox, jobs, révocation génération et aucun replay automatique. 25 TX préservées.
- D44 : 48h (172800 s) par défaut, UTC à la création effective du lot, libération restant et nouveau lot, scheduler chaque minute, priorité attente, suspension/reprise explicite. Catalogue tests requis ouvert.
- OpenAPI v0.19 : Idempotency-Key obligatoire sur E30/39/48/49/54/64/68/69/70/72 ; API-E94 PATCH reservation-duration G seul ; 94 opérations, 75 chemins, 119 schémas. 83 anciens blocs identiques, 10 seuls modifiés par paramètre ; aucun ETag/If-Match. FE-O05 résolu contractuellement.
- 15 documents, DTR-01–08 PlantUML/SVG, 27 TRT candidats ; 31 tables/256 colonnes, 42 CU, 100 T, 16 FET et 20 SEC-T préservés ; structures techniques et bornes/rétention/paramètres d'exploitation ouverts. Pas de parseur YAML/validation OpenAPI complète, compilation PlantUML, code, migration, installation ou test. Prochaine phase 4.9.

## UX/UI — prototype v0.6 (2026-12-08)

- PT-01–10 explicitement validées ; première version autonome HTML/CSS/JS sous docs/05-ux-ui/prototype, 27 gabarits nominaux, cinq comptes démo, données en mémoire, navigation par fragments FE-02.
- Parcours nominal simulé, gardes et confirmations, filtres URL, quatre états de listes et option de réponse incertaine ; huit groupes d'assertions du moteur réussis. Aucune recette navigateur ni test de production.
- Couverture PX partielle, CRUD et variantes critiques à compléter ; charte et validation UX finale ouvertes. Aucune modification API, MPD, architecture ou règles métier de production.

## 0.18 — 2026-12-08

- Phase 4.7 : SEC-01–12 validées ; Database Session Driver, 30 min inactivité/8 h absolues, rotation/révocation, Argon2id 15–128, Sanctum sans replay, jeton opaque haché 24 h usage unique, limitation anti-abus (seuils candidats), dernier gérant, RBAC/scope/Policies, projections minimales, défense multicouche, preuves versionnées atomiques et journal append-only.
- 11 documents, quatre diagrammes DSEC (PlantUML/SVG), matrice SEC ↔ référentiel et 20 scénarios SEC-T candidats. 137 décisions et compléments ; 100 T et 16 FET inchangés. Aucune compilation PlantUML ni test exécuté.
- Structures techniques sessions/jetons à spécifier ; MPD métier, 93 opérations OpenAPI v0.17, permissions, D38/D44/D45 et FE-O02–12 conservés. Aucun changement API, aucun code, migration ou installation. Seuils anti-abus, rétention chiffrée, droits fins, formats de preuve et courses de révocation restent ouverts. Prochaine étape 4.8.

## UX/UI — proposition v0.5 (2026-12-08)

- Phase 5.6 : 27 maquettes haute fidélité desktop SVG 1440 × 900 MF-01–27, alignées sur les wireframes, charte v1.1 et D38-A–F ; une planche de bibliothèque visuelle et galerie avec liens WF ↔ MF.
- Thème clair, logo de la charte, Manrope avec repli, sidebar et portail distincts ; données fictives, SVG statiques. Aucune nouvelle règle métier ni permission.
- Variantes mobiles haute fidélité, dialogues et états détaillés, validation utilisateur, contrôle visuel exhaustif et prototype interactif restent à faire ; aucun développement applicatif ni test exécuté.

## UX/UI — proposition v0.4 (2026-12-08)

- Revue documentaire basée sur v0.15 ; matrice 42 CU / 46 EF, 13 constats et variantes restantes.
- Synchronisation WF-14/18/20 avec D38-A–F ; charte v1.1 avec dimensions métier indépendantes et contrôle arithmétique des contrastes.
- Contrat d'états UI et responsive ; trois croquis mobiles 360 px et quatre états d'une liste. Pas de validation utilisateur, contrôle visuel exhaustif, code applicatif ou test exécuté.

## UX/UI — proposition v0.3 (2026-12-08)

- Ajout des 17 croquis restants WF-10–16 et WF-18–27 ; 27/27 gabarits desktop basse fidélité dessinés, données fictives.
- Galerie complète avec spécifications, acteurs, CU/EF/CA, gardes et variantes. Aucun nouveau droit ni décision métier.
- Validation UX, variantes mobiles, dialogues détaillés, états d'erreur dessinés et maquettes haute fidélité restent à faire ; aucun code applicatif ni test exécuté.

## UX/UI — proposition v0.2 (2026-12-08)

- Neuf nouveaux croquis SVG WF-01–08 et WF-17 ; avec WF-09, 10/27 gabarits dessinés (lot A + inscription/vérification anticipées).
- Galerie, spécifications par écran, traçabilité CU/EF/CA, gardes et comportements communs des états UI. Données fictives ; variantes mobiles, dialogues détaillés, tests et validation visuelle restent à faire. Aucun changement métier ni code applicatif.

## UX/UI — proposition v0.1 (2026-12-08)

- Phase 5 UX/UI lancée : architecture de l'information, sitemap, 14 parcours, inventaire de 27 gabarits et composants préliminaires ; propositions à valider.
- WF-09 : premier croquis basse fidélité SVG du dossier (variante réception), basé sur les dimensions métier v0.11 et les modules v0.14 ; aucune nouvelle permission ni règle métier. Maquettes finales, validation UX et routes/props définitives reportées.

## Non publié — 2026-12-07

- Ajout de la charte graphique RepairFlow v1.0 (proposition à valider) : palette, typographie Manrope, composants, accessibilité et thèmes.
- Ajout de quatre esquisses de logo SVG réutilisables : symbole, logotype, combinaison horizontale et version sombre.
- Correspondance visuelle avec les statuts métier proposés, sans changement des décisions D01–D06.
- Maquettes différées jusqu'à la finalisation de la conception ; aucune fonctionnalité développée.

## 0.17 — 2026-12-08

- FE-01–FE-12 validées : feature-based, 13 slices, routes SPA anglaises, guards, cache par requête et projection, thunks/requestId/epoch, sélecteurs et URL, Axios/Sanctum, types depuis OpenAPI, debounce 300 ms, Bootstrap et états UI, 16 scénarios FET ; 27 MF, 42 CU, quatre diagrammes DFE (PlantUML/SVG).
- FE-11 : ajout unique API-E93 DeleteUnusedPart, DELETE /api/v1/parts/{part} ; G/S actifs, sans historique ni dépendance et compteurs physique/réservé nuls, 204 sinon 409, session/CSRF et RESTRICT, contrôle atomique. 93 opérations, 74 chemins, 118 schémas ; 92 opérations préexistantes et composants inchangés. 85 opérations candidates pour thunks et 8 transports dédiés (création interne avec mot de passe en transport local).
- FE-O01 résolu contractuellement, preuve CT-03 à produire ; FE-O02–12 dont CT-09, charte, droits fins, preuves, D44, idempotence et O11/O12 restent ouverts. T41 concerne la libération de réserve et non la suppression de pièce ; cas serveur de suppression à spécifier, FET-11 complété sans nouveau numéro T.
- Harmonisation documentaire DFE-01–04 v0.17 (sources/SVG), distinction thunks sans secrets et transports locaux, cohérence du debounce validé ; aucune modification API supplémentaire ni résolution d’arbitrage.
- 125 décisions et compléments validés ; D/D38/AT/AG/BD/BK/API-01–12, MPD, maquettes, exigences et 100 scénarios métier préservés. Aucun code, migration, génération de types, installation ni test exécuté. SVG XML contrôlés ; PlantUML non compilé. Prochaine étape 4.7.

## 0.16 — 2026-12-08

- Phase 4.5 : API-01–API-12 validées. OpenAPI 3.1.2, 92 opérations HTTP, 74 chemins anglais kebab-case, variables de chemin anglaises snake_case, propriétés JSON et paramètres de requête snake_case métier conservés ; 118 schémas et 17 énumérations. Aucun alias de route française.
- ULID public sous id et *_id ; ressources sans ULID par parent ; data/meta, chaînes décimales, UTC à six décimales ; Problem Details RFC 9457, 404 confidentiel et 403 rôle incompatible ; Sanctum même origine, /sanctum/csrf-cookie et POST /login /logout hors préfixe ; offset 20/100.
- HTML imprimable, CSV compatible Excel facultatif ; aucun retry physique automatique, aucune route publique pour Jobs CU39/D44. Contrats, erreurs, exemples et matrices 42 CU (41 HTTP + CU39 interne) / 25 TX documentés ; 23 corps JSON contrôlés, références internes résolues. Réponses d'erreur mutualisées sans modification sémantique.
- D01–D45, D38-A–F, AT/AG/BD/BK, exigences, MPD et UML inchangés. Preuves, taux, catalogue de tests, droits fins, mécanismes Sanctum, D44, idempotence, limites d'export et O11–O12 restent ouverts. Aucun code Laravel/React, migration ou test HTTP. Validateur OpenAPI spécialisé non disponible. Travaux UX/UI parallèles préservés. Prochaine étape technique 4.6.

## 0.15 — 2026-12-08

- Phase 4.4 : BK-01–BK-10 validés ; 31 modèles, 64 associations et quatre FK de support, 42 CU, 25 TX ; Actions, Services, Workflows, DTO, Policies, Events et Jobs ; quatre diagrammes DBK-01–04 (PlantUML et SVG).
- D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. D27/D43 préservés ; tailles DECIMAL du MPD et diagrammes DR actualisées. 31 tables, 256 colonnes conservées ; représentation du temps/taux et preuve à préciser, aucun nouveau barème.
- RG79, EF/CA concernés, ENF-17, T84/T100 et fiches métier actualisés ; D01–D45, AT/AG/BD historiques conservés. 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 scénarios ; aucun test exécuté.
- D44, D45, O10–O12, preuve, taux chiffrés, frais avant début, pertes non atelier, verrous/idempotence, hébergement ouverts. Aucun code, migration, installation ou DDL exécutable. Travaux UX/UI parallèles préservés. Prochaine étape 4.5.

## 0.14 — 2026-12-08

- Phase 4.3 : BD-01–BD-12 validées (dernière confirmation : DATETIME(6) UTC, horloge serveur). BIGINT interne + ULID public ; InnoDB, utf8mb4, SQL strict ; VARCHAR + CHECK ; colonnes générées uniques, FK composites, invalidation paiement synchronisée et compteurs de stock matérialisés ; RESTRICT et audit.
- Modèle relationnel : 30 tables métier + journal_technique générique (structure candidate) à la place de la table dédiée aux investigations D32 ; 31 tables, 256 colonnes candidates, 64 AS métier, 17 énumérations. Journal append-only, cible logique contrôlée en service, FK auteur/dossier, historiques métier conservés.
- D38 / BD-08 : toutes tailles DECIMAL définitives reportées ; notation symbolique DECIMAL(p,2) MAD, DECIMAL(p,s) coûts, pas de précision CUMP/arrondi fixé. D44 : durée configurable sans défaut, modalités ouvertes.
- Publication MLD, MPD/dictionnaire, domaines, clés/index/contraintes, projections, registre BD, matrice BD et cinq diagrammes DR-00–04 (PlantUML/SVG). SVG reconstruits depuis les données structurées ; PlantUML non compilé, contrôle visuel exhaustif non effectué.
- D01–D45, AT-01–AT-16, AG-01–AG-12, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 tests proposés, 42 CU et 30 classes préservés. O10 partiellement résolu ; D38/D44/D45/O11/O12 et détails techniques ouverts.
- Aucune migration, DDL exécutable, table réelle, implémentation ni test exécuté. Prochaine étape 4.4.

## 0.13 — 2026-12-08

- Phase 4.2 : AG-01–AG-12 validés ; monolithe modulaire, multicouche pragmatique, neuf modules et cinq composants transversaux, workflows synchrones, monorepo, feature-based, même origine.
- AG-08 : Apache + PHP remplace la proposition Nginx/PHP-FPM. Variante de référence à sept services : passerelle Apache, backend Apache/PHP privé, Vite, MySQL, scheduler, worker et Mailpit ; réseaux edge/application, ports locaux uniquement pour gateway et UI Mailpit.
- Douze ADR, catalogue (30 classes, 17 énumérations, 42 CU), arborescence, topologie, quatre diagrammes (PlantUML/SVG) et matrices de traçabilité. SVG adaptés des vues Graphviz précédentes ; pas de compilation PlantUML.
- Production SPA statique/API/scheduler/worker/MySQL privé, fournisseur ouvert ; dev/test/prod isolés ; persistance, healthchecks et migrations séparées.
- D01–D45, AT-01–AT-16, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 tests proposés préservés. O10 partiellement résolu ; D38/D44/D45, O11/O12, SAPI/images/ports/configurations et hébergement ouverts. Aucun code, Dockerfile, Compose, migration, build ni test exécuté. Prochaine étape 4.3.

## 0.12 — 2026-12-08

- Phase 4.1 : AT-01–AT-16 explicitement validés ; Laravel 13/PHP 8.5, React 19.2/TS 6 strict, Redux Toolkit 2/React Redux 9/thunks, Router 6.30, Bootstrap 5.3/React Bootstrap 2, MySQL 8.4 LTS, Node 24/npm 11, Vite 8, Axios, Sanctum SPA, Scheduler/Database Queue/Mailpit, PHPUnit/Vitest/RTL puis Playwright, Docker Compose, domaine commun SPA/API.
- MySQL 8.4 LTS retenu à la place de PostgreSQL proposé ; contraintes d'unicité conditionnelle et transactions à concevoir pour MySQL, aucun DDL validé.
- Publication de cinq documents dans docs/04-architecture (index, registre AT, implications MySQL, traçabilité, arbitrages ouverts) ; actualisation des index et matrices.
- O10 partiellement résolu ; D38/D44/D45, O11–O12, fournisseur, versions correctives et détails métier/techniques ouverts. Harmonisation des mentions historiques de séquences et relances.
- Référentiel métier v0.11 inchangé : D01–D45, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 tests proposés, 42 CU. Aucun code, migration, installation, build ni test. Prochaine étape 4.2.

## 0.11 — 2026-12-08

- D39–D45 validées ; RG80–87, 46 EF / 34 ENF / 46 CA actualisés, T86–100 ajoutés (100 scénarios proposés, aucun exécuté).
- Publication DET-01–08 : 8 sources, 8 SVG, 8 fiches, index, invariants et matrice ; 47 états/projections et 113 transitions/événements.
- CU-04 étendu à activation/désactivation clients et internes ; CU-29 à fin explicite préalable et rectification par gérant avant tout paiement historique et restitution/clôture. 42 CU conservés.
- Modèle de classes : RectificationMontant proposée, 30 classes, 64 associations dont 20 compositions, 17 énumérations ; synchronisation des CU, DA, DS et matrices concernés.
- D44 : durée configurable des réservations et relance automatique à détailler ; tous tests requis validés. D38/D45/O10–O12 ouverts.
- SVG historiques complétés par panneaux de consolidation ; aucune compilation PlantUML ni validation visuelle exhaustive ; aucun test applicatif ni migration. Phase 3 documentée ; phase 4 à commencer.

## 0.10 — 2026-12-08

- Publication des quinze diagrammes de séquence DS-01–DS-15 : quinze sources PlantUML et quinze SVG originaux, vérifiés par empreinte Git.
- Documentation des scénarios, fragments alt/opt/loop/ref, messages synchrones, exceptions et 22 frontières logiques transactionnelles proposées.
- Matrice de traçabilité DS → CU / DA / D / RG / EF / classes / tests ; 34 CU principaux et 8 de support ou textuels, 42 référencés.
- Référentiel métier v0.9 inchangé : D01–D38, 79 RG, 46 EF, 34 ENF, 46 CA, 85 scénarios proposés, 29 classes. D38 et O10–O12 restent ouverts.
- Sources PlantUML non compilées ; SVG produits par un rendu indépendant. Aucun test applicatif exécuté. Prochaine étape : diagrammes d'états-transitions.

## 0.9 — 2026-12-08

- D32–D38 validées : diagnostic et devis logiques uniques, technicien unique sans réaffectation, interventions multiples même technicien, situation financière créée à finalisation, résultat INTERROMPU, détails tarifaires reportés.
- RG73–79, 46 EF / 34 ENF / 46 CA actualisés, T74–85 ajoutés ; 85 scénarios proposés. 42 CU conservés.
- Publication des 29 classes, 62 associations dont 19 compositions, 17 énumérations, 8 vues SVG, 9 sources PlantUML, dictionnaire, contraintes et traçabilité.
- AS-06/AS-57 à 0..1 ; modèles comportementaux concernés actualisés ; SVG adaptés des rendus antérieurs. D38 n'impose ni six décimales ni HALF_UP, ni remise fixe.
- Aucun test applicatif ou compilation PlantUML exécuté. Prochaine étape : diagrammes de séquence.

## 0.8 — 2026-12-08

- Publication des dix diagrammes d'activités DA-01–DA-10 dans docs/03-uml/activity-diagrams : dix sources PlantUML et dix SVG originaux, vérifiés par empreinte Git.
- Ajout de l'index des activités et de la matrice DA → CU → EF → RG → tests ; documentation des gardes, couloirs, variantes, exceptions et renvois.
- Référentiel métier v0.7 inchangé : D01–D31, 72 RG, 46 EF, 34 ENF, 42 CU, 73 tests proposés ; O10–O12 ouvertes.
- Sources PlantUML non compilées, aucun test applicatif exécuté. Prochaine étape : diagramme de classes métier.

## 0.7 — 2026-12-07

- D24–D31 validées (UML-O01–O08 résolus) ; référentiel consolidé : 31 décisions, 72 RG, 46 EF, 34 ENF, 46 CA, 26 CT inchangées et 73 scénarios de validation.
- Ajout CU-42 annulation, AUX-20 contrôle phase/droit, EF-45/46, ENF-33/34, RG63–72, T57–73.
- Compte vérifié et accord diagnostic numérique, dernier devis accepté comme plafond, réservation complète, correction/dette motivée, consommation présumée D30, décision d'abandon gérant.
- Mise à jour contexte, acteurs, catalogue, huit sources PlantUML et SVG, matrices de traçabilité ; ajout des 42 fiches textuelles en huit domaines.
- Précisions résiduelles explicites ; O10–O12 ouvertes ; aucun test applicatif ni rendu PlantUML exécuté. Activités non commencées.

## 0.6 — 2026-12-07

- Ajout de docs/03-uml : contexte, acteurs, catalogue CU-01–CU-41, matrice EF ↔ CU, 8 diagrammes, 19 AUX et explications des relations.
- 8 sources PlantUML reprises de la phase 3.2 et 8 aperçus SVG reconstruits ; PNG/DOT originaux restent dans l'archive locale.
- 44 EF reliées (EF-02 transversal), 19 include, 8 extend, 7 généralisations (5 acteurs et 2 cas).
- Hypothèses et limites identifiées, sans modification du référentiel v0.5 ni de l'identité visuelle.
- Aucun test applicatif exécuté ; prochaine étape : spécifications textuelles.

## 0.5 — 2026-12-07

- Validation O01–O09 sous D15–D23, consolidation des 23 décisions.
- 62 RG, 44 EF, 32 ENF, 26 CT, 44 CA et 56 scénarios proposés.
- Diagnostic par catégorie et accord, frais plafonnés, restitution à zéro, espèces et remboursement intégral par gérant, réservation distincte du stock physique, CUMP, vérification e-mail sans rattachement historique, échéance devis, remises et rôle unique.
- Matrice de permissions adaptée à D20 ; politiques, traçabilité et plan de tests actualisés.
- Conventions résiduelles identifiées ; O10–O12 reportées. Aucun test exécuté ni développement dans ce commit.

## 0.4 — 2026-12-07

- Validation D07–D14 et consolidation D01–D14.
- 48 règles métier, 35 EF, 28 ENF, 26 contraintes, 35 critères fonctionnels et 32 scénarios de validation proposés.
- Diagnostic payant, frais réels en cas d'échec, devis versionnés, sortie effective de stock, inscription autonome, encaissement intégral sur place et choix Laravel.
- Ajout d'une matrice de traçabilité, du plan de validation et des arbitrages ouverts.
- Conservation de la charte graphique et des anciens documents ; aucun test exécuté, aucune fonctionnalité développée dans ce commit.

## 0.3 — 2026-12-07

- Ajout du référentiel de découverte : contexte, objectifs, AS-IS/TO-BE, acteurs, permissions proposées et décisions D01–D06.
- Documentation de 38 règles métier, dont la politique de paiement intégral (RG27–RG33).
- Ajout du périmètre MoSCoW, des exigences minimales du cahier des charges, des KPI, des risques et de huit scénarios de validation.
- Identification des hypothèses et exceptions restant à confirmer.
- Conservation des documents de conception Word et Markdown v0.2 comme instantanés ; ils ne sont pas encore synchronisés avec le nouveau référentiel.
- Phase 2 non commencée.

## 0.2 — 2026-12-07

- Ajout des acteurs et des utilisateurs validés.
- Intégration des décisions D01 à D06.
- D06 : paiement intégral obligatoire, remplaçant l’ancienne décision autorisant les paiements partiels.
- Identification des points à confirmer, dont l’autorisation de travail individuel.
- Synchronisation des documents Word et Markdown.

## 0.1 — 2026-12-07

- Initialisation de la documentation.
- Ajout du contexte et de la problématique du projet fournis par l'équipe.
- Préparation du document de conception Word et de sa version Markdown.
