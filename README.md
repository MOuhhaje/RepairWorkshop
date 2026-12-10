# Gestion d’un atelier de réparation

RepairWorkshop / RepairFlow — produit professionnel de gestion d’atelier (GP-12). Le mini-projet académique simplifié est distinct ; les documents OFPPT historiques restent conservés.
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

### Phase 4 — Architecture technique (v0.20)

- [Index de la phase 4](docs/04-architecture/README.md)
- [AT-01–AT-16 : choix technologiques validés](docs/04-architecture/01-technology-decisions.md)
- [Implications MySQL 8.4 LTS](docs/04-architecture/02-mysql-design-implications.md)
- [Traçabilité technologique](docs/04-architecture/03-technology-traceability.md)
- [Arbitrages ouverts et feuille de route](docs/04-architecture/04-open-architecture-decisions.md)

Stack validée : Laravel 13 / PHP 8.5, React 19.2 / TypeScript 6 strict, Redux Toolkit 2 / React Redux 9 / createAsyncThunk, React Router 6.30, Tailwind CSS v4 / shadcn/ui / Base UI (CG-05), MySQL 8.4 LTS, Node 24 LTS / npm 11, Vite 8, Axios 1, Sanctum SPA sessions/cookies, Scheduler / Database Queue / Mailpit, PHPUnit / Vitest / React Testing Library puis Playwright, Docker Compose, domaine commun SPA/API (fournisseur ouvert).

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

### Phase 5 — UX/UI (v0.9 — stabilisation, recette ouverte)

- [Index UX/UI](docs/05-ux-ui/README.md)
- [Architecture de l'information et sitemap](docs/05-ux-ui/01-information-architecture.md)
- [Parcours utilisateurs](docs/05-ux-ui/02-user-flows.md)
- [Inventaire des 27 gabarits et composants préliminaires](docs/05-ux-ui/03-screen-inventory.md)
- [Galerie des 27 wireframes et spécifications](docs/05-ux-ui/wireframes/README.md)
- [Revue UX v0.15](docs/05-ux-ui/04-ux-validation.md) · [Matrice CU/EF](docs/05-ux-ui/05-traceability-matrix.md) · [États UI et responsive](docs/05-ux-ui/06-ui-states-responsive.md)
- [Galerie des 27 maquettes haute fidélité](docs/05-ux-ui/mockups/README.md) · [Bibliothèque visuelle](docs/05-ux-ui/mockups/MF-design-system.svg)
- [Prototype interactif historique v0.6](docs/05-ux-ui/prototype/README.md) · [PT-01–10 validées](docs/05-ux-ui/07-prototype-proposals.md)

Phase 5 : 27 croquis et 27 maquettes desktop, revue documentaire v0.15, traçabilité 42 CU/46 EF, exemples mobiles basse fidélité et états UI ; prototypes v0.6/v0.7 historiques et v0.8 charte v2.0 ; UX-01–14 validées, recette navigateur et validation finale ouvertes.

### Identité visuelle — v2.0 validée (CG-01–08)
- [Charte graphique RepairFlow](docs/02-design/charte-graphique.md)
- [Logo horizontal](docs/02-design/assets/logo-horizontal.svg) · [Logotype](docs/02-design/assets/logo-wordmark.svg) · [Symbole](docs/02-design/assets/logo-symbol.svg) · [Version sombre](docs/02-design/assets/logo-dark.svg)

Charte v2.0 approuvée : bleu/navy/cuivre, Geist, Light/Dark/System ; maquettes et variantes à recetter.

### Phase 6 — Gestion de projet (GP-01–14 validées)

- [Plan directeur et index](docs/06-project-management/README.md) · [WBS](docs/06-project-management/02-wbs.md) · [Backlog](docs/06-project-management/03-product-backlog.md)
- [PERT](docs/06-project-management/04-pert.md) · [Gantt](docs/06-project-management/05-gantt.md) · [Sprints](docs/06-project-management/06-sprints.md) · [Risques](docs/06-project-management/07-risks.md)
- [Releases et qualité](docs/06-project-management/08-delivery-strategy.md) · [Traçabilité EF/UX](docs/06-project-management/09-traceability.md) · [Portes](docs/06-project-management/10-decisions-gates.md) · [Décisions GP](docs/06-project-management/11-gp-decisions.md)

Baseline : 44 EF pilote, 2 extensions reportées ; 18 lots, 38 éléments, 188 JH + 29 réserve = 217 JH ; 24 h/semaine, sprints 2 semaines, horizon 28 sprints. O11 partiellement résolu sur planification ; O12 et modalités restantes ouvertes. Recette prototype v0.9 : [20 essais Chromium ciblés PASS](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48594646972), 24 groupes moteur ; ne clôture pas les 36 RUX ni les P0. Phase 6 documentée et validée ; phase 7.1 (plan du socle) validée, initialisation non commencée.

### Phase 7 — Initialisation professionnelle (7.1 validée)

- [Index et plan](docs/07-initialization/README.md) · [INIT-01–12](docs/07-initialization/01-init-decisions.md) · [Compatibilité](docs/07-initialization/02-compatibility.md)
- [Préparation monorepo 7.2](docs/07-initialization/03-monorepo-preparation.md) · [Infrastructure](docs/07-initialization/04-infrastructure.md) · [Qualité et CI](docs/07-initialization/05-quality-ci.md)
- [Plan et portes](docs/07-initialization/06-initialization-plan.md) · [FT-01–16](docs/07-initialization/07-foundation-tests.md) · [Sources et limites](docs/07-initialization/08-verification.md)

12 INIT validées ; versions correctives conditionnelles, sept services et deux réseaux, monorepo Laravel/React séparés, TS strict, Tailwind v4 / shadcn Base UI, lockfiles et digests, CI distincte du prototype. 0/16 FT exécuté ; lot B 10 JH conservé. 7.2 : fichiers racine et dossiers réservés préparés, aucune initialisation ou installation autorisée par cette publication ; aucun code applicatif, migration, configuration exécutable ni déploiement. Les arbitrages résiduels, OpenAPI v0.19 et MPD restent intacts.

### Documents de conception (instantanés v0.2)
- [Document de conception (Word)](docs/Document_de_conception.docx)
- [Document de conception (Markdown)](docs/conception.md)
- [Historique des modifications](CHANGELOG.md)

## État du projet

Phases 1 et 2 documentées, référentiel métier v0.11 consolidé : D01–D45, 87 RG, 46 EF, 34 ENF. UML v0.11 : 42 CU, huit diagrammes de cas d'utilisation, 42 spécifications textuelles, dix diagrammes d'activités, huit vues du modèle de classes, quinze diagrammes de séquence et huit diagrammes d'états-transitions. Annulation selon phase, compte vérifié, accord numérique, dernier plafond accepté, réservation complète, dette motivée, sortie présumée consommée, décision abandon gérant. Aucun test applicatif exécuté. Phase 4.1 : AT-01–AT-16 validés (v0.12). Phase 4.2 : AG-01–AG-12 validés (v0.13). Phase 4.3 : BD-01–BD-12 validées (v0.14). Phase 4.4 : BK-01–BK-10 et D38-A–F validés (v0.15). Phase 4.5 : API-01–API-12 validées (v0.16). Phase 4.6 : FE-01–FE-12 validées (v0.17). Phase 4.7 : SEC-01–SEC-12 validées (v0.18). Phase 4.8 : TR-01–16 et D44-A–F validées (v0.19). Phase 4.9 : OP-01–20 validées (v0.20), phase 4 clôturée au niveau documentaire ; prochaines étapes recette UX/UI et planification O11 ; phase 5 UX/UI lancée avec les propositions 5.1–5.3 et 27/27 premiers croquis desktop, revue UX documentaire v0.4 et 27/27 maquettes haute fidélité v0.5 et première version prototype v0.6 (PT-01–10 validées, huit groupes d'assertions du moteur réussis). Aucun développement de production, migration, installation ou test applicatif effectué. D39–D45 validées ; D38-A–F résolvent les arbitrages validés ; D45 préserve les modalités résiduelles, D44-A–F fixent durée 48 h configurable, échéance, libération, relance et reprise explicite ; catalogue des tests requis et paramètres résiduels ouverts. O10 partiellement résolu par AT/AG/BD/BK/API/FE/SEC/TR/OP ; compatibilité et infrastructure effective ouvertes ; O11–O12 et précisions résiduelles ouvertes.

## Organisation

Conserver les instantanés de découverte et maintenir le référentiel d'exigences courant ; synchroniser le document de conception Word et Markdown lors de sa prochaine révision. Consigner les modifications dans CHANGELOG.md. Le README de livraison sera complété avec captures, installation, comptes de test, fonctionnalités réalisées/non réalisées, bugs connus, architecture et répartition du travail.

Architecture backend v0.15 : [catalogue et diagrammes](docs/04-architecture/backend-design/README.md) · [D38-A–F](docs/04-architecture/backend-design/06-arbitrages-D38.md). Les travaux UX/UI parallèles sont conservés.

API REST v0.19 : 94 opérations / 75 chemins anglais kebab-case ; JSON snake_case, ULID, Problem Details, pagination 20/100, Sanctum même origine. [Contrats et catalogue](docs/04-architecture/api-design/README.md) · [OpenAPI 3.1.2](docs/04-architecture/api-design/openapi.yaml) · [Matrice CU/EF/TX et permissions](docs/04-architecture/api-design/04-traceabilite.md). Aucune implémentation.

Architecture frontend v0.17 : [conception](docs/04-architecture/frontend-design/README.md) · [FE-01–12](docs/04-architecture/frontend-design/08-arbitrages.md) · [traçabilité](docs/04-architecture/frontend-design/06-traceabilite.md). FE-11 ajoute seulement API-E93 DELETE conditionnel des pièces ; CT-09 et FE-O02–04 / FE-O06–12 ouverts ; FE-O05 résolu au contrat par E94. [Diagrammes DFE-01–04](docs/04-architecture/frontend-design/README.md#diagrammes) consolidés ; transports de secrets hors Redux. Aucun code ni test exécuté.

Architecture sécurité v0.18 : [conception](docs/04-architecture/security-design/README.md) · [SEC-01–12](docs/04-architecture/security-design/10-security-decisions.md) · [traçabilité](docs/04-architecture/security-design/09-traceability-matrix.md). Sessions MySQL, 30 min idle/8 h absolues, Argon2id, Sanctum, jetons opaques hachés 24 h, RBAC/scope, preuve versionnée et audit append-only. Seuils anti-abus, rétention chiffrée, droits fins et autres arbitrages ouverts. 137 décisions et compléments ; API v0.17 et MPD métier inchangés ; aucun code ni test.


Transactions v0.19 : [conception](docs/04-architecture/transaction-design/README.md) · [registre](docs/04-architecture/transaction-design/14-transaction-decisions.md) · [traçabilité](docs/04-architecture/transaction-design/13-traceability-matrix.md). 159 décisions et compléments du référentiel métier/technique (hors PT-01–10 UX) ; 25 TX, 27 TRT candidats, 8 diagrammes. Seuls compléments API : TR-10 et E94. Aucune implémentation de production pour cette phase ; prototype UX v0.6 conservé.


Conception opérationnelle v0.20 : [index](docs/04-architecture/operational-design/README.md) · [registre OP-01–20](docs/04-architecture/operational-design/19-operational-decisions.md) · [traçabilité](docs/04-architecture/operational-design/18-traceability-matrix.md). 179 décisions et compléments métier/techniques (hors PT-01–10), 191 scénarios documentés/candidats (100 T, 16 FET, 20 SEC-T, 27 TRT, 28 OPT), avec recouvrements. Aucun test applicatif exécuté ; huit groupes d'assertions du moteur prototype distincts. OpenAPI v0.19, MPD et prototype inchangés. Paramètres opérationnels candidats, CT-09, O11/O12 et autres écarts conservés. Aucun code ni configuration exécutable ajouté.


Phase 5.8 : [UX-01–14](docs/05-ux-ui/ux-finalization/14-ux-decisions.md) validées le 10 décembre 2026 ; [prototype v0.7](docs/05-ux-ui/prototype-v0.7/README.md), [audit et variantes](docs/05-ux-ui/ux-finalization/README.md), [36 RUX](docs/05-ux-ui/ux-finalization/11-ux-test-plan.md), [rapport](docs/05-ux-ui/ux-finalization/15-acceptance-report.md). 14 groupes moteur v0.7 et 35 générations HTML contrôlés en JS isolé ; 0 RUX navigateur et 0 test applicatif. Phase 5.9 et anomalies résiduelles ouvertes. Architecture v0.20, 179 décisions métier/techniques, OpenAPI v0.19 et MPD inchangés.


## Révision graphique — 10 décembre 2026
[Charte v2.0](docs/02-design/charte-graphique.md) · [tokens](docs/02-design/design-tokens-v2.md) · [registre CG](docs/02-design/cg-decisions-v2.md) · [avenant frontend](docs/04-architecture/frontend-design/09-cg-revision.md) · [maquettes v2](docs/05-ux-ui/mockups-v2/README.md) · [prototype v0.8](docs/05-ux-ui/prototype-v0.8/README.md). AT-07/FE-10 révisées uniquement dans leur volet graphique ; React/Redux/thunks/Router et API/MPD inchangés. Les 36 RUX restent non exécutés au navigateur ; 14 groupes moteur rejoués en JS isolé. Phase 5.9 ouverte, aucune implémentation Laravel/React. Les CT d'origine demeurent une référence historique, pas une dérogation académique attestée.


## Stabilisation UX — prototype v0.9
[Prototype autonome v0.9](https://github.com/MOuhhaje/RepairWorkshop/tree/main/docs/05-ux-ui/prototype-v0.9) · [rapport](https://github.com/MOuhhaje/RepairWorkshop/blob/main/docs/05-ux-ui/ux-finalization/17-stabilization-report.md). Corrections focus/drawer, confirmations, compte/thème, statuts, historique et jetons fictifs ; 24 groupes moteur et 37 générations HTML vérifiés hors navigateur. Suite Playwright ciblée ajoutée pour automatiser les contrôles ; pas de certification des 36 RUX. Recette ouverte, limites fonctionnelles conservées, aucune modification Laravel/React, API ou MPD.


### Phase 7.2 — Monorepo Foundation

[Organisation et fichiers racine](docs/07-initialization/09-monorepo-foundation.md) · [backend réservé](backend/README.md) · [frontend réservé](frontend/README.md) · [Docker réservé](docker/README.md). Conventions Git/EditorConfig, exclusions et exemple local Compose préparés. Les dossiers ne sont pas des projets installés. Aucune dépendance, lockfile, migration ou configuration Compose exécutable. Phase 7.3 et 7.4 non autorisées à ce stade. FT : 0/16. Les branches documentaires et de préparation restent à fusionner dans main si la publication directe est bloquée.


### Phase 7.3 — Laravel Foundation (préparation)

[Scaffold backend et procédure](docs/07-initialization/10-laravel-foundation.md). Branche de travail descendante de 7.2 ; main non fusionnée au contrôle initial. PHP 8.5 / Laravel 13.46.0, Sanctum, PHPUnit, Pint/Larastan ; configuration et tests smoke préparés. Aucun lockfile, installation, démarrage, migration, React ou module métier. FT 0/16 ; validation effective à terminer.


### Phase 7.4 — React Foundation (préparation)

[Scaffold frontend](docs/07-initialization/11-react-foundation.md). React 19.2/TS6/Vite8, Tailwind v4, registry shadcn Base UI, Redux Toolkit (store vide), Router6.30 et transport Axios même origine ; thème RepairFlow v2.0 et tests smoke préparés. Aucun module métier, installation ni lockfile. Backend intact ; installation des deux applications à la phase Docker 7.5. FT 0/16. Branche de travail descendante de 7.3, main non fusionnée au contrôle initial.


### Phase 7.5 — Docker Infrastructure

[Procédure et preuves](docs/07-initialization/12-docker-foundation.md) · [Compose](compose.yaml). Sept services, deux réseaux, cinq volumes, deux ports loopback ; jobs profil différé jusqu'au DDL. Génération locale de .env sans écrasement, bootstrap des dépendances et contrôles sans migration. 21 assertions proxy Apache sur stubs et 7 contrôles secrets locaux réussis ; Docker absent de l'environnement de préparation. Workflow QA ciblé sur branche dédiée, preuves à consulter dans Actions. Aucun lockfile publié par cette préparation ; FT 0/16 certifié, phase 7.5 reste à vérifier sur Docker réel. Aucun déploiement.


**Résultats Docker réels :** [run complet](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48609838996) bloqué par npm audit (React Router 6.30) ; [run backend indépendant](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48610714175) réussi : lock Composer identique, 3 tests PHPUnit/4 assertions, Pint 19 fichiers, Larastan, Laravel/MySQL/Mailpit healthy, base vide (0 table). Lockfiles disponibles en artefacts, non commités ; npm refusé, INIT-R01 proposé, aucune migration ni certification FT complète. Voir [rapport](docs/07-initialization/12-docker-foundation.md).


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](docs/04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.


### Phase 7.6 — Quality & API Contract

[Plan de qualité et contrat](docs/07-initialization/13-quality-api-contract.md). Next.js App Router ; run initial 48612825904 : 8 tests, 15 contrôles HTTP, 5 services et audits réussis, formatage à corriger. Lockfiles et digests à publier par procédure ponctuelle vérifiée. Aucun DDL ni feature métier.


**Consolidation Next.js :** [4792e8d](https://github.com/MOuhhaje/RepairWorkshop/commit/4792e8df962a9f54061ae74e25aac88ccb94c179), [preuves Docker](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48614815524). Les trois locks sont versionnés et les cinq images de base épinglées. Tous les contrôles applicatifs du socle passent, audits sans avis signalé, cinq services healthy ; le lint OpenAPI échoue sur QA-C01 (nom accentué), contrat préservé. [Rapport 7.6](docs/07-initialization/13-quality-api-contract.md). Pas de migration, jobs différés, FT intégral non certifié.


**Contrat API actif :** [v0.19.1](docs/04-architecture/api-design/openapi-v0.19.1.yaml), correctif QA-C01 ; [historique v0.19](docs/04-architecture/api-design/openapi.yaml) préservé. Contrôle de dérive et génération TypeScript isolée via quality/ ; aucun module métier.

**Phase 7.6 clôturée pour le socle :** [contrat actif v0.19.1](docs/04-architecture/api-design/openapi-v0.19.1.yaml), [rapport QA](docs/07-initialization/13-quality-api-contract.md), [workflow contractuel réussi](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48616702374) et [recette Docker réussie](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48616702551). Deux avertissements de gouvernance suivis ; types et lock versionnés. Aucune migration ; pipeline permanent et FT intégral à venir.


### Phase 7.7 — CI professionnelle
[Pipeline et stratégie de release](docs/07-initialization/14-continuous-integration.md) ; [CI](.github/workflows/ci.yml) permanente en lecture seule, contrôles applicatifs/contrat, secrets, images et SBOM. Workflows ponctuels archivés ; aucune migration ni déploiement. Protection main à appliquer par le propriétaire ; preuves à consigner.

**Résultat CI 7.7 :** [premier run](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48618749432) : contrôles applicatifs/contrat/secrets PASS, gate FAIL pour 11 occurrences critiques dans les images de développement. [Inventaires corrigés](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48619816090/artifacts/16440675212) : 104/104 backend, 574/574 frontend, 34/34 quality. CI-S01 bloque la fusion/release ; aucune exception automatique. Voir [rapport](docs/07-initialization/14-continuous-integration.md).
