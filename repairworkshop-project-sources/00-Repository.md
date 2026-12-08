# RepairWorkshop — 00-Repository

Git commit: `d33fc6d9be4135cebc8e4e9c4604f85e2df85416`

Original source content, grouped for project import. Relative links in the original text refer to the original repository paths.

## Original file: `.github/ISSUE_TEMPLATE/bug.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/.github/ISSUE_TEMPLATE/bug.md)

---
name: Anomalie
about: Signaler un comportement incorrect
title: ''
labels: ''
assignees: ''
---

## Comportement observé

## Étapes de reproduction

1. 

## Comportement attendu

## Environnement et preuves

## Références métier ou techniques



---

## Original file: `.github/ISSUE_TEMPLATE/feature.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/.github/ISSUE_TEMPLATE/feature.md)

---
name: Fonctionnalité / tâche
about: Décrire un travail à réaliser
title: ''
labels: ''
assignees: ''
---

## Objectif

## Références EF / ENF / RG / CU / CT

## Critères d'acceptation

- [ ] Critère vérifiable

## Dépendances / points à confirmer



---

## Original file: `.github/pull_request_template.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/.github/pull_request_template.md)

## Objectif

Décrire le changement et son intérêt.

## Traçabilité

Issue : 
Exigences / règles / cas d'utilisation concernés :

## Vérifications

- [ ] Le périmètre du changement est clair.
- [ ] Les règles métier et permissions concernées sont respectées, si applicable.
- [ ] Les tests pertinents ont été exécutés, ou leur absence est justifiée.
- [ ] La documentation et la traçabilité sont actualisées, si nécessaire.
- [ ] Aucun secret ni donnée personnelle réelle n'a été ajouté.

## Tests effectués

Indiquer les commandes, résultats et éventuels tests non exécutés.

## Limites / points ouverts

Indiquer les problèmes connus, décisions à confirmer et changements hors périmètre.



---

## Original file: `CHANGELOG.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/CHANGELOG.md)

# Historique des modifications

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



---

## Original file: `CONTRIBUTING.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/CONTRIBUTING.md)

# Organisation Git — RepairWorkshop

Cette convention de travail est proposée pour le mini-projet OFPPT. Le référentiel métier et les exigences validées restent dans docs/02-requirements ; les modèles UML dans docs/03-uml.

## Branches

- `main` : référence stable.
- `feature/<sujet>` : nouvelle fonctionnalité.
- `fix/<sujet>` : correction.
- `docs/<sujet>` : documentation et UML.
- `refactor/<sujet>` : restructuration.
- `chore/<sujet>` : maintenance et configuration.
- `test/<sujet>` : tests.

Créer les branches à partir de main à jour, pour une tâche identifiable. Ouvrir une pull request vers main, vérifier le diff, puis fusionner lorsque les critères d'acceptation sont satisfaits. Supprimer la branche temporaire après fusion. Aucune réécriture forcée de main.

## Commits

Format recommandé : `type(scope): description`. Le scope est facultatif.
Types : feat, fix, docs, refactor, test, chore, ci, style.

Exemples :
- `docs(uml): add business class diagram`
- `feat(clients): implement client creation`
- `fix(stock): prevent negative inventory`
- `test(quotes): cover approval rule`

Conserver des commits atomiques et lisibles, répartis sur toute la période. Le cahier des charges exige au moins 20 commits ; ne pas créer de commits artificiels pour atteindre ce seuil. Chaque membre doit pouvoir expliquer ses contributions.

## Tâches et revues

Utiliser GitHub Issues pour les fonctionnalités, les anomalies et les décisions. Mentionner les identifiants EF, ENF, RG, CU ou CT concernés lorsqu'ils existent. Lier la pull request à l'issue correspondante. Pour chaque changement métier, actualiser la traçabilité et le CHANGELOG lorsque nécessaire. Les documents de découverte sont des instantanés : ne pas les confondre avec le référentiel courant.

## Sécurité et qualité

Ne jamais commiter de secrets, de données personnelles réelles ou de fichiers .env locaux. Utiliser des exemples fictifs pour les démonstrations. Vérifier les droits côté serveur, les règles métier, les états chargement/erreur/vide/rempli, les tests pertinents et la cohérence de la documentation. Les commandes de test, les versions et les pipelines seront définis après validation de l'architecture et initialisation des applications.

## Flux de travail local

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/nom-de-la-tache
# modifier et vérifier les fichiers
git add <fichiers>
git commit -m "feat(scope): description"
git push -u origin feature/nom-de-la-tache
```

Ouvrir ensuite une pull request vers main sur GitHub. Si une règle de protection est activée, respecter ses exigences.



---

## Original file: `README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/README.md)

# Gestion d’un atelier de réparation

Mini-projet OFPPT — M204 / C12 — Développer en front end.
Application web de gestion des clients, appareils électroniques, interventions, devis, pièces de rechange et paiements, avec espace client authentifié.

## Documentation

### Phase 1 — Analyse métier (instantané v0.3)

Les décisions et règles actualisées sont dans la phase 2 v0.11.
- [Contexte, problématique et objectifs](docs/01-discovery/01-contexte-objectifs.md)
- [Décisions, acteurs et processus métier](docs/01-discovery/02-acteurs-processus.md)
- [Catalogue des 38 règles de gestion](docs/01-discovery/03-regles-gestion.md)
- [Périmètre et exigences préliminaires](docs/01-discovery/04-perimetre-exigences.md)
- [Indicateurs, risques et scénarios de validation](docs/01-discovery/05-validation-risques.md)

### Phase 2 — Ingénierie des exigences (v0.11 consolidée)

- [Décisions D01–D45 et règles métier consolidées](docs/02-requirements/00-decisions-regles-metier.md)
- [Exigences fonctionnelles](docs/02-requirements/01-functional-requirements.md)
- [Exigences non fonctionnelles](docs/02-requirements/02-non-functional-requirements.md)
- [Contraintes techniques et académiques](docs/02-requirements/03-technical-constraints.md)
- [Critères d'acceptation](docs/02-requirements/04-acceptance-criteria.md)
- [Matrice de traçabilité](docs/02-requirements/05-traceability-matrix.md)
- [Plan de tests](docs/02-requirements/06-test-plan.md)
- [MVP, KPI et arbitrages](docs/02-requirements/07-mvp-scope.md)

- [Politiques métier et matrice des permissions](docs/02-requirements/08-business-policies.md)

### Phase 3 — Analyse et conception UML (v0.11)

- [Index UML et hypothèses](docs/03-uml/README.md)
- [Diagramme de contexte](docs/03-uml/01-system-context.md)
- [Acteurs](docs/03-uml/02-actors.md)
- [Catalogue des 42 cas d'utilisation](docs/03-uml/03-use-case-catalog.md)
- [Matrice EF ↔ CU](docs/03-uml/04-traceability-matrix.md)
- [Huit diagrammes et sources PlantUML](docs/03-uml/use-case-diagrams/README.md)

- [Spécifications textuelles des 42 CU](docs/03-uml/use-case-specifications/README.md)
- [Arbitrages résolus et précisions](docs/03-uml/use-case-specifications/10-open-issues.md)

- [Dix diagrammes d'activités DA-01–DA-10 (SVG et PlantUML)](docs/03-uml/activity-diagrams/README.md)
- [Matrice de traçabilité des activités](docs/03-uml/activity-diagrams/01-traceability-matrix.md)

- [Modèle de classes (30 classes, 64 associations, 17 énumérations)](docs/03-uml/class-diagrams/README.md)
- [Traçabilité du modèle de classes](docs/03-uml/class-diagrams/04-traceabilite.md)

- [Quinze diagrammes de séquence DS-01–DS-15 (SVG et PlantUML)](docs/03-uml/sequence-diagrams/README.md)
- [Matrice de traçabilité des séquences](docs/03-uml/sequence-diagrams/01-traceability-matrix.md)

- [Huit diagrammes d'états-transitions DET-01–DET-08](docs/03-uml/state-diagrams/README.md)
- [Traçabilité des états et invariants](docs/03-uml/state-diagrams/01-traceability-matrix.md)
- [Arbitrages techniques et opérationnels](docs/03-uml/state-diagrams/02-invariants-et-arbitrages.md)

### Phase 4 — Architecture technique (v0.18)

- [Index de la phase 4](docs/04-architecture/README.md)
- [AT-01–AT-16 : choix technologiques validés](docs/04-architecture/01-technology-decisions.md)
- [Implications MySQL 8.4 LTS](docs/04-architecture/02-mysql-design-implications.md)
- [Traçabilité technologique](docs/04-architecture/03-technology-traceability.md)
- [Arbitrages ouverts et feuille de route](docs/04-architecture/04-open-architecture-decisions.md)

Stack validée : Laravel 13 / PHP 8.5, React 19.2 / TypeScript 6 strict, Redux Toolkit 2 / React Redux 9 / createAsyncThunk, React Router 6.30, Bootstrap 5.3 / React Bootstrap 2, MySQL 8.4 LTS, Node 24 LTS / npm 11, Vite 8, Axios 1, Sanctum SPA sessions/cookies, Scheduler / Database Queue / Mailpit, PHPUnit / Vitest / React Testing Library puis Playwright, Docker Compose, domaine commun SPA/API (fournisseur ouvert).

Architecture globale validée (AG-01–AG-12) : monolithe modulaire, monorepo backend/frontend, SPA feature-based, Apache + PHP, origine commune, topologie Compose adaptée, environnements isolés.

- [Architecture globale](docs/04-architecture/05-global-architecture.md)
- [Catalogue des neuf modules](docs/04-architecture/06-module-catalog.md)
- [Organisation du monorepo](docs/04-architecture/07-repository-organization.md)
- [Topologie Apache/PHP et Compose](docs/04-architecture/08-deployment-topology.md)
- [Traçabilité architecturale](docs/04-architecture/09-architecture-traceability.md)
- [Douze ADR AG-01–AG-12](docs/04-architecture/adr/README.md)
- [Quatre diagrammes d'architecture](docs/04-architecture/diagrams/README.md)

Modèle relationnel MySQL validé (BD-01–BD-12) : 30 tables métier + journal technique générique, BIGINT interne/ULID public, DATETIME(6) UTC, contraintes conditionnelles et FK composites. Tailles DECIMAL résolues en v0.15 par D38-A.

- [Phase 4.3 — conception MySQL](docs/04-architecture/database-design/README.md)
- [MLD](docs/04-architecture/database-design/01-mld.md) · [MPD et dictionnaire](docs/04-architecture/database-design/02-dictionnaire.md)
- [Décisions BD](docs/04-architecture/database-design/06-arbitrages.md) · [Traçabilité BD](docs/04-architecture/database-design/07-database-traceability.md)

### Phase 5 — UX/UI (proposition v0.5)

- [Index UX/UI](docs/05-ux-ui/README.md)
- [Architecture de l'information et sitemap](docs/05-ux-ui/01-information-architecture.md)
- [Parcours utilisateurs](docs/05-ux-ui/02-user-flows.md)
- [Inventaire des 27 gabarits et composants préliminaires](docs/05-ux-ui/03-screen-inventory.md)
- [Galerie des 27 wireframes et spécifications](docs/05-ux-ui/wireframes/README.md)
- [Revue UX v0.15](docs/05-ux-ui/04-ux-validation.md) · [Matrice CU/EF](docs/05-ux-ui/05-traceability-matrix.md) · [États UI et responsive](docs/05-ux-ui/06-ui-states-responsive.md)
- [Galerie des 27 maquettes haute fidélité](docs/05-ux-ui/mockups/README.md) · [Bibliothèque visuelle](docs/05-ux-ui/mockups/MF-design-system.svg)

Phase 5 : 27 croquis et 27 maquettes desktop, revue documentaire v0.15, traçabilité 42 CU/46 EF, exemples mobiles basse fidélité et états UI ; propositions à valider, variantes et prototype interactif ouverts.

### Identité visuelle — proposition v1.1
- [Charte graphique RepairFlow](docs/02-design/charte-graphique.md)
- [Logo horizontal](docs/02-design/assets/logo-horizontal.svg) · [Logotype](docs/02-design/assets/logo-wordmark.svg) · [Symbole](docs/02-design/assets/logo-symbol.svg) · [Version sombre](docs/02-design/assets/logo-dark.svg)

La charte et les maquettes statiques sont des propositions à valider ; variantes et prototype interactif restent ouverts.

### Documents de conception (instantanés v0.2)
- [Document de conception (Word)](docs/Document_de_conception.docx)
- [Document de conception (Markdown)](docs/conception.md)
- [Historique des modifications](CHANGELOG.md)

## État du projet

Phases 1 et 2 documentées, référentiel métier v0.11 consolidé : D01–D45, 87 RG, 46 EF, 34 ENF. UML v0.11 : 42 CU, huit diagrammes de cas d'utilisation, 42 spécifications textuelles, dix diagrammes d'activités, huit vues du modèle de classes, quinze diagrammes de séquence et huit diagrammes d'états-transitions. Annulation selon phase, compte vérifié, accord numérique, dernier plafond accepté, réservation complète, dette motivée, sortie présumée consommée, décision abandon gérant. Aucun test exécuté. Phase 4.1 : AT-01–AT-16 validés (v0.12). Phase 4.2 : AG-01–AG-12 validés (v0.13). Phase 4.3 : BD-01–BD-12 validées (v0.14). Phase 4.4 : BK-01–BK-10 et D38-A–F validés (v0.15). Phase 4.5 : API-01–API-12 validées (v0.16). Phase 4.6 : FE-01–FE-12 validées (v0.17). Phase 4.7 : SEC-01–SEC-12 validées (v0.18). Prochaine étape technique : phase 4.8 — transactions, concurrence et fiabilité ; phase 5 UX/UI lancée avec les propositions 5.1–5.3 et 27/27 premiers croquis desktop, revue UX documentaire v0.4 et 27/27 maquettes haute fidélité v0.5. Aucun développement, migration, installation ou test effectué. D39–D45 validées ; D38-A–F résolvent les arbitrages validés ; D45 préserve les modalités résiduelles, D44 prévoit durée configurable et relance automatique à préciser. O10 partiellement résolu par AT-01–AT-16, AG-01–AG-12, BD-01–BD-12, BK-01–BK-10 , API-01–API-12 et FE-01–FE-12 ; O11–O12 et précisions résiduelles ouvertes.

## Organisation

Conserver les instantanés de découverte et maintenir le référentiel d'exigences courant ; synchroniser le document de conception Word et Markdown lors de sa prochaine révision. Consigner les modifications dans CHANGELOG.md. Le README de livraison sera complété avec captures, installation, comptes de test, fonctionnalités réalisées/non réalisées, bugs connus, architecture et répartition du travail.

Architecture backend v0.15 : [catalogue et diagrammes](docs/04-architecture/backend-design/README.md) · [D38-A–F](docs/04-architecture/backend-design/06-arbitrages-D38.md). Les travaux UX/UI parallèles sont conservés.

API REST v0.17 : 93 opérations / 74 chemins anglais kebab-case ; JSON snake_case, ULID, Problem Details, pagination 20/100, Sanctum même origine. [Contrats et catalogue](docs/04-architecture/api-design/README.md) · [OpenAPI 3.1.2](docs/04-architecture/api-design/openapi.yaml) · [Matrice CU/EF/TX et permissions](docs/04-architecture/api-design/04-traceabilite.md). Aucune implémentation.

Architecture frontend v0.17 : [conception](docs/04-architecture/frontend-design/README.md) · [FE-01–12](docs/04-architecture/frontend-design/08-arbitrages.md) · [traçabilité](docs/04-architecture/frontend-design/06-traceabilite.md). FE-11 ajoute seulement API-E93 DELETE conditionnel des pièces ; CT-09 et FE-O02–12 ouverts. [Diagrammes DFE-01–04](docs/04-architecture/frontend-design/README.md#diagrammes) consolidés ; transports de secrets hors Redux. Aucun code ni test exécuté.

Architecture sécurité v0.18 : [conception](docs/04-architecture/security-design/README.md) · [SEC-01–12](docs/04-architecture/security-design/10-security-decisions.md) · [traçabilité](docs/04-architecture/security-design/09-traceability-matrix.md). Sessions MySQL, 30 min idle/8 h absolues, Argon2id, Sanctum, jetons opaques hachés 24 h, RBAC/scope, preuve versionnée et audit append-only. Seuils anti-abus, rétention chiffrée, droits fins et autres arbitrages ouverts. 137 décisions et compléments ; API v0.17 et MPD métier inchangés ; aucun code ni test.

