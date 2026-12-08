# RepairWorkshop — 05-Architecture

Git commit: `d33fc6d9be4135cebc8e4e9c4604f85e2df85416`

Original source content, grouped for project import. Relative links in the original text refer to the original repository paths.

## Original file: `docs/04-architecture/01-technology-decisions.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/01-technology-decisions.md)

# Registre des choix technologiques — v0.12

Les 16 décisions AT ci-dessous sont validées explicitement par le porteur du projet le 8 décembre 2026. Elles sont distinctes de D01–D45. La sélection MySQL 8.4 LTS prévaut sur la recommandation PostgreSQL de l'analyse initiale.

| ID | Choix validé | Justification / rôle | Alternatives et réserves |
| --- | --- | --- | --- |
| AT-01 | Laravel 13.x | D14 ; API, validation, policies, services métier et transactions. | Laravel 12 non retenu. |
| AT-02 | PHP 8.5.x | Runtime commun dev, CI, production. | PHP 8.4 non retenu ; pas de substitution sans nouvelle validation. |
| AT-03 | React 19.2.x | SPA, composants et hooks ; version choisie par utilisateur. | React 18/19.3 non retenus. |
| AT-04 | TypeScript 6.x strict | Types des contrats API, états et actions ; contrôle à la compilation, validation serveur toujours requise. | JS seul et TS 5.9 non retenus ; conformité pédagogique à confirmer. |
| AT-05 | Redux Toolkit 2.x + React Redux 9.x + createAsyncThunk | CT-05–09 ; configureStore, slices, thunks, pending/fulfilled/rejected, Provider/hooks, selectors. | RTK Query seul, Zustand et TanStack Query seul non conformes. |
| AT-06 | React Router 6.30.x | CT-10/11/18 ; Routes, Route element, useParams, Outlet, route protégée, 404 et filtres URL. | v7/v8 non retenues sans dérogation. |
| AT-07 | Bootstrap 5.3.x + React Bootstrap 2.x + CSS | CT-12/13 ; composants accessibles et responsive, styles personnalisés. | Tailwind seul non conforme ; charte graphique non validée. |
| AT-08 | MySQL 8.4 LTS | Base relationnelle transactionnelle ; moteur InnoDB recommandé, contraintes et exactitude décimale. | PostgreSQL, MariaDB et SQLite non retenus comme SGBD cible. |
| AT-09 | Node.js 24 LTS + npm 11.x | Environnement de développement/build reproductible. | Node 26 et autres gestionnaires non retenus. |
| AT-10 | Vite 8.x | Build SPA, assets et développement local. | CRA, Next.js et Vite 7 non retenus. |
| AT-11 | Axios 1.x | Client HTTP centralisé appelé depuis thunks ; erreurs normalisées à concevoir. | Fetch seul non retenu. |
| AT-12 | Laravel Sanctum SPA avec sessions/cookies | Session serveur, CSRF, vérification e-mail, même origine ; autorisations backend. | Tokens SPA stockés dans le navigateur et JWT personnalisé non retenus. |
| AT-13 | Laravel Scheduler + Database Queue + Mailpit | D44 relance automatique et vérification e-mail ; Mailpit uniquement en développement/test local. | Redis non retenu au MVP ; fournisseur SMTP production ouvert. |
| AT-14 | PHPUnit + Vitest + React Testing Library ; Playwright ensuite | Tests unitaires/intégration, UI et ensuite E2E ; MySQL réel pour intégrité/concurrence. | Pest non retenu ; Playwright progressif. |
| AT-15 | Docker Compose | Environnement de développement reproductible ; mêmes branches technologiques en CI/prod. | Installation native seule non retenue comme référence ; images et services exacts ouverts. |
| AT-16 | Domaine commun SPA/API ; fournisseur à définir | Même origine proposée, API /api/v1, fallback SPA sur routes non API ; HTTPS et F5. | Sous-domaines séparés non retenus ; fournisseur, DNS, TLS, topologie et proxy à définir. |


## Contraintes d'intégration

- Laravel 13/PHP 8.5 : vérifier Composer, extensions requises (dont PDO MySQL), dépendances et versions correctives. Pas de changement automatique de branche si échec.
- Frontend : vérifier peerDependencies React 19.2, TypeScript 6 strict, Redux Toolkit 2/React Redux 9, Router 6.30 et React Bootstrap 2 ; compatibilité Vite 8, Vitest et Node 24/npm 11. TypeScript ne remplace pas la validation serveur et le livrable académique conserve l'état global JavaScript commenté. Confirmer acceptation pédagogique TypeScript.
- Redux : données sources et états de requêtes, thunks explicites, listes filtrées dérivées via sélecteurs ; URL comme source des filtres, état local pour formulaires. Pagination et KPI serveur vs client à décider, pas de KPI global calculé sur une seule page. DevTools pour démonstration sur données de test, politique production à définir.
- Sanctum SPA : session serveur et cookies, CSRF, contrôles rôle/ressource/phase côté Laravel. Aucun secret serveur dans bundle ; aucun bearer token persistant dans localStorage comme mode SPA. Même domaine, cible même origine ; routes, session store, flags, révocation, durée et topologie à concevoir.
- Scheduler et Database Queue : distinguer déclenchement et exécution. Prévoir disponibilité du scheduler et du worker, reprise et déduplication ; envoi e-mail local Mailpit uniquement. D44 n'impose encore ni cadence ni durée par défaut.
- MySQL 8.4 LTS : voir [implications](02-mysql-design-implications.md). Tests de concurrence/contraintes sur même moteur, pas de substitution SQLite pour ces tests.
- Docker Compose : proposition de services PHP/Laravel, MySQL, frontend Node et Mailpit, scheduler/worker selon topologie à définir. Aucune image ni configuration créée. Les dépendances exactes seront verrouillées lors de l'initialisation (composer.lock/package-lock.json).
- Tests : PHPUnit, Vitest et React Testing Library d'abord, Playwright ensuite ; ≥6 tests réussis pour CT-15 et progression selon le plan T01–T100. Les 100 scénarios sont documentés, pas exécutés.

## Outils complémentaires non validés par AT

VS Code, Git/GitHub existant, Composer 2, Pint, ESLint, Prettier, Bruno, DBeaver, PlantUML, Figma/Penpot, Jira/GitHub Projects, GitHub Actions, Lucide/Recharts/Sass restent des outils candidats ou déjà utilisés pour la documentation ; leurs versions et choix supplémentaires ne sont pas imposés. Le fournisseur d'hébergement n'est pas choisi.

## Références techniques officielles (points d'entrée)

- [Laravel 13](https://laravel.com/docs/13.x) ; [Sanctum](https://laravel.com/docs/13.x/sanctum) ; [queues](https://laravel.com/docs/13.x/queues) ; [scheduler](https://laravel.com/docs/13.x/scheduling).
- [PHP : versions supportées](https://www.php.net/supported-versions.php), [React](https://react.dev/versions), [TypeScript](https://www.typescriptlang.org/docs/), [Redux Toolkit](https://redux-toolkit.js.org/), [React Redux](https://react-redux.js.org/), [React Router v6](https://reactrouter.com/6.30.1), [Bootstrap 5.3](https://getbootstrap.com/docs/5.3/), [React Bootstrap](https://react-bootstrap.github.io/).
- [MySQL 8.4](https://dev.mysql.com/doc/refman/8.4/en/), [Node.js](https://nodejs.org/en/about/previous-releases), [Vite](https://vite.dev/guide/), [Axios](https://axios-http.com/docs/intro), [Vitest](https://vitest.dev/), [Docker Compose](https://docs.docker.com/compose/).

Les branches sont les choix validés, pas une affirmation de compatibilité exhaustive des versions correctives. Vérification pratique ultérieure ; aucun build ni installation exécutés.



---

## Original file: `docs/04-architecture/02-mysql-design-implications.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/02-mysql-design-implications.md)

# MySQL 8.4 LTS — implications de conception (AT-08)

MySQL 8.4 LTS est le SGBD retenu. InnoDB est la recommandation de conception pour les tables métier ; son utilisation effective, les types, collations, clés, contraintes, index et niveaux d'isolation seront spécifiés en 4.3/4.8. Aucun DDL définitif.

## Unicité conditionnelle

MySQL ne propose pas la syntaxe d'index partiel PostgreSQL CREATE UNIQUE INDEX ... WHERE. Ne pas transposer cette syntaxe dans les migrations. Deux familles de solutions candidates :

- Colonne générée nullable représentant la clé seulement quand la condition est vraie, avec index UNIQUE (MySQL autorise plusieurs NULL dans un index UNIQUE). Exemples conceptuels : identifiant d'appareil si dossier non clôturé, identifiant de devis si version en vigueur, identifiant de dossier si paiement valide. Les conditions exactes et les colonnes sources doivent être évaluables à partir de la même ligne ; si une condition dépend de relations externes, utiliser une représentation cohérente ou une autre stratégie.
- Table de garde unique ou pointeur unique géré transactionnellement avec verrou sur le parent stable et relecture des gardes. Préserver historique et unicité ; ne pas se limiter à un test applicatif non verrouillé.

RG08 (un actif/appareil), RG19/RG75 (version en vigueur et décision unique), RG31 (un paiement valide) sont des invariants, non des schémas validés. RG73/74/77 utilisent une unicité logique par dossier ; contraintes relationnelles et cardinalités à définir.

## Stock et finance

| Invariant | Implication candidate à valider |
|---|---|
| RG21, RG22, RG50, RG68 | CHECK sur les quantités d'une même ligne, FK et transactions ; contrôler les sommes inter-lignes en service ; verrouillage des références dans ordre stable à étudier ; tout-ou-rien. |
| RG23, RG52, RG70, RG71 | Historique lié à sortie, contrôle quantités cumulées ; aucun retour ou perte ne recrée automatiquement une réserve. |
| RG15, RG53, RG56, RG79 | DECIMAL exact pour montants, éviter FLOAT/DOUBLE et calculs financiers en flottant PHP/JS ; montants client à deux décimales. D38-A–B fixent DECIMAL(15,2)/(19,6) et HALF_UP ; transport JSON à arbitrer. |
| RG82 | Remplacement, création, suspension et libération cohérents atomiquement. |
| RG84 | Même situation financière, journal rectifications distinct, concurrence avec paiement/restitution. |
| RG85 | Validité temporelle serveur, relance complète, traitement expiration/renouvellement à préciser. |

## Transactions

InnoDB fournit transactions et verrous d'enregistrement. Laravel DB::transaction et lockForUpdate sont des mécanismes candidats. Les index et requêtes affectent les verrous, dont les verrous de plage. Le niveau d'isolation, l'ordre global des verrous, la stratégie de retry sur deadlocks/timeouts, les clés d'idempotence et les limites des transactions ne sont pas arrêtés. Une reprise technique ne doit jamais reproduire une sortie ou remise d'espèces réelle. Les gardes sont relues dans la transaction. Aucun verrou maintenu pendant une opération humaine ; rapprochement physique à concevoir.

Tests sur MySQL 8.4 réel avec connexions concurrentes, pas uniquement SQLite : T11, T29, T30, T32, T50, T51, T54, T76, T77, T81, T90, T95, T98. Préserver D01–D45 et les 25 frontières logiques TX existantes/proposées (22 initiales + 3 compléments v0.11), pas de nouveaux TX validés ici.

## Références MySQL 8.4

- [Index et unicité des NULL](https://dev.mysql.com/doc/refman/8.4/en/create-index.html)
- [Colonnes générées](https://dev.mysql.com/doc/refman/8.4/en/create-table-generated-columns.html) et [index de colonnes générées](https://dev.mysql.com/doc/refman/8.4/en/create-table-secondary-indexes.html)
- [CHECK](https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html)
- [Verrouillage et transactions InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-transaction-model.html) ; [erreurs InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-error-handling.html)
- [Types DECIMAL](https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html)

Ces mécanismes sont des options de conception, non des décisions AT supplémentaires. Aucun script SQL écrit ni exécuté.

## Consolidation v0.14 — décisions BD

[MLD/MPD et BD-01–BD-12](database-design/README.md) prévalent sur les options initiales : InnoDB, BIGINT/ULID, colonnes générées et FK composites retenues ; paiement invalide_le synchronisé ; compteurs stock ; journal générique D32 ; DATETIME(6) UTC. Les tables de garde alternatives ne sont pas retenues pour BD-05/06. Les expressions exactes restent candidates à prototyper ; tailles DECIMAL validées en v0.15 (D38-A), aucune cadence/durée par défaut de réservation (D44). Aucune migration.

D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. [D38](backend-design/06-arbitrages-D38.md).



---

## Original file: `docs/04-architecture/03-technology-traceability.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/03-technology-traceability.md)

# Traçabilité technologique — v0.12

Lien documentaire de contribution des choix AT aux exigences et tests existants, pas preuve de satisfaction. Les références « — » désignent un outil transverse sans liaison métier directe. La matrice normative EF/RG/D demeure [ici](../02-requirements/05-traceability-matrix.md). Les tests T01–T100 restent inchangés.

## AT vers référentiel métier et académique

| AT | D | RG | EF | ENF | CT | Tests existants (exemples) |
| --- | --- | --- | --- | --- | --- | --- |
| AT-01 | D14,D24,D41,D43 | RG02,RG34,RG82,RG84 | EF-02,EF-13,EF-34,EF-45 | ENF-02,ENF-05,ENF-16,ENF-20 | CT-01,CT-04 | T01,T58,T90,T94 |
| AT-02 | D14 | — | — | ENF-20,ENF-24 | CT-01,CT-22 | — |
| AT-03 | D05 | RG04 | EF-24,EF-25,EF-26 | ENF-10,ENF-11,ENF-21 | CT-13,CT-14,CT-16 | T14,T16,T18 |
| AT-04 | D37,D45 | RG46,RG78 | EF-15,EF-34 | ENF-20,ENF-21,ENF-34 | CT-23 | T80,T82 |
| AT-05 | D05 | RG04,RG58 | EF-24,EF-25,EF-26 | ENF-08,ENF-11,ENF-20 | CT-05,CT-06,CT-07,CT-08,CT-09,CT-17,CT-25 | T14,T16,T18 |
| AT-06 | D05,D23 | RG02,RG04 | EF-02,EF-24,EF-26 | ENF-03,ENF-08,ENF-23 | CT-10,CT-11,CT-18,CT-20,CT-25 | T06,T14,T15,T17 |
| AT-07 | — | — | EF-04,EF-17,EF-28 | ENF-10,ENF-13,ENF-14,ENF-21 | CT-12,CT-13,CT-14,CT-16 | T48 |
| AT-08 | D19,D28,D29,D32,D33,D34,D36,D41,D43,D44 | RG08,RG19,RG21,RG22,RG31,RG50,RG53,RG68,RG73,RG74,RG75,RG77,RG82,RG84,RG85 | EF-06,EF-07,EF-09,EF-13,EF-18,EF-21,EF-34,EF-38,EF-40,EF-43 | ENF-09,ENF-15,ENF-16,ENF-17,ENF-18,ENF-19,ENF-26,ENF-29,ENF-30 | CT-02,CT-03,CT-04 | T11,T29,T30,T32,T43,T50,T51,T54,T74,T76,T77,T81,T90,T95,T98 |
| AT-09 | — | — | — | ENF-23,ENF-24 | CT-22 | — |
| AT-10 | — | — | — | ENF-23,ENF-24 | CT-13,CT-20,CT-22 | T17 |
| AT-11 | D14 | — | EF-01,EF-26 | ENF-04,ENF-05,ENF-08,ENF-11,ENF-12 | CT-01,CT-06,CT-16 | T14,T16 |
| AT-12 | D05,D12,D20,D23,D25,D26,D39 | RG01,RG02,RG03,RG04,RG43,RG57,RG58,RG65,RG66,RG80 | EF-01,EF-02,EF-03,EF-24,EF-31,EF-37 | ENF-01,ENF-02,ENF-03,ENF-04,ENF-25,ENF-28,ENF-32,ENF-33 | CT-19,CT-25 | T06,T09,T10,T21,T46,T47,T60,T61,T86 |
| AT-13 | D20,D44 | RG57,RG85 | EF-31,EF-38,EF-39 | ENF-16,ENF-26,ENF-31,ENF-32 | CT-01 | T46,T97,T98 |
| AT-14 | D38,D44,D45 | RG79,RG85,RG86,RG87 | EF-16,EF-38 | ENF-16,ENF-17,ENF-22,ENF-26 | CT-15,CT-26 | T08,T29,T32,T84,T98,T99,T100 |
| AT-15 | — | — | — | ENF-19,ENF-24 | CT-22 | — |
| AT-16 | D05,D14 | RG04 | EF-01,EF-24,EF-26 | ENF-04,ENF-08,ENF-09,ENF-23,ENF-24 | CT-20,CT-22,CT-25 | T15,T16,T17 |


## Contraintes académiques CT-01–26

| CT | AT associés | Preuve attendue / phase |
| --- | --- | --- |
| CT-01 | AT-01,AT-02,AT-11,AT-12 | Communication SPA/API, validation serveur ; 4.4–4.5. |
| CT-02 | AT-08 | Relations et contraintes ; 4.3. |
| CT-03 | AT-01,AT-08 | CRUD clients et pièces, restrictions historiques ; 4.3–4.5. |
| CT-04 | AT-01,AT-08,AT-11,AT-12 | Refus métier côté serveur, messages UI ; 4.4–4.5. |
| CT-05 | AT-05 | configureStore et createSlice ; 4.6. |
| CT-06 | AT-05,AT-11 | createAsyncThunk, pending/fulfilled/rejected ; 4.6. |
| CT-07 | AT-05 | Provider, useSelector, useDispatch ; 4.6. |
| CT-08 | AT-05 | Sélecteurs externes et createSelector mémorisé ; 4.6. |
| CT-09 | AT-05 | Liste filtrée calculée, non stockée ; 4.6. |
| CT-10 | AT-06 | React Router v6, ≥6 routes ; 4.6. |
| CT-11 | AT-06,AT-12 | useParams, Outlet, route protégée et 404 ; 4.6–4.7. |
| CT-12 | AT-07 | Bootstrap/react-bootstrap ; UI/UX. |
| CT-13 | AT-03,AT-07,AT-10 | Transition/keyframes et assets importés ; UI/UX. |
| CT-14 | AT-03,AT-04 | Deux hooks personnalisés utilisés chacun deux fois ; 4.6. |
| CT-15 | AT-14 | Au moins six tests réussis à démontrer ; 4.9 puis tests. |
| CT-16 | AT-03,AT-05,AT-11 | États chargement/erreur/vide/rempli ; 4.6. |
| CT-17 | AT-05,AT-08 | Quatre KPI calculés ; agrégats serveur si données incomplètes ; 4.5–4.6. |
| CT-18 | AT-05,AT-06 | Recherche et deux filtres combinables dans URL ; 4.6. |
| CT-19 | AT-01,AT-12 | Cinq rôles, contrôle serveur ; 4.7. |
| CT-20 | AT-06,AT-10,AT-16 | Déploiement HTTPS, fallback SPA et F5 ; 4.2/4.9. |
| CT-21 | — | Git/GitHub déjà utilisé, répartition des ≥20 commits sur période ; O11. |
| CT-22 | AT-02,AT-09,AT-15,AT-16 | README installation et livraison, captures à produire. |
| CT-23 | AT-04,AT-05,AT-06,AT-07 | Document 3–6 pages et état global JS commenté même si TS ; à finaliser. |
| CT-24 | — | Binôme ou trinôme sur dérogation ; autorisation individuelle non acquise ; O11. |
| CT-25 | AT-05,AT-06,AT-11,AT-12,AT-16 | Démo et soutenance : time travel avec données de test, serveur arrêté, F5, KPI et droits. |
| CT-26 | AT-14,AT-16 | Bilan, compteurs, code et URL ; livraison. |


Les CT-21, CT-24 relèvent de l'organisation, pas d'un choix de version. L'autorisation de travail individuel et la répartition restent O11. Chaque preuve académique reste à produire. Aucun test réussi revendiqué.

## Liens UML

| AT | Modèles impactés en conception technique | Vérification future |
| --- | --- | --- |
| AT-01,AT-12 | CU-01–04, DS-01, DET-01 ; autres CU protégés | Policies et gardes par rôle/ressource/phase |
| AT-08 | DCL-COMPLET, CI, DS-02/05–14, DET-02/04–08 | Schéma, invariants, conflits et historiques |
| AT-13 | DA-06, DS-05/07, DET-06 ; DS-01 | Validité réserve, jobs, e-mail |
| AT-03–07,AT-10–11 | DS-15, CU-34–37 et autres interfaces | Routes, thunks, selectors, états et filtres |
| AT-14 | Toutes vues, plan T01–100 | Tests de garde, intégration et concurrence |
| AT-15–16 | DS-01, DS-15, CT-20 | Environnement et accès déployé |


Aucun diagramme UML métier ne change de sens ni d'identifiant.

## Architecture globale v0.13

[AG-01–AG-12 ↔ D/AT/ENF/CT/tests et modèles](09-architecture-traceability.md). Apache + PHP validé (AG-08), topologie adaptée ; référentiel métier et technologique inchangé. Liaisons de conception, aucune preuve de tests exécutés.

## Conception relationnelle v0.14

[BD-01–BD-12 ↔ décisions, CI/RG et tests](database-design/07-database-traceability.md) ; 64 AS référencées, 31 tables dont journal technique générique, 17 énumérations préservées. D38 tailles DECIMAL ouvertes ; DATETIME(6) UTC validé. Aucun changement des exigences ou modèles métier, aucune preuve d'exécution.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.



---

## Original file: `docs/04-architecture/04-open-architecture-decisions.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/04-open-architecture-decisions.md)

# Arbitrages ouverts — après phase 4.7 (v0.18)

AT-01–AT-16, AG-01–AG-12, BD-01–BD-12, BK-01–BK-10, D38-A–F API-01–API-12 FE-01–FE-12 et SEC-01–SEC-12 validés. O10 partiellement résolu (branches, SGBD, mode authentification, outils, même origine, modules, monorepo, Apache/PHP, réseaux, environnements, identifiants hybrides, modèle relationnel, stratégies contraintes et dates UTC) ; aucun autre arbitrage validé implicitement. D38, D44, D45, O11 et O12 restent applicables.

| Phase | Arbitrage à traiter | Limite |
| --- | --- | --- |
| 4.2 / 4.9 | Architecture globale validée ; restent version Apache/SAPI PHP, images et configurations Compose, ports effectifs, healthchecks, provisioning, proxy/TLS/DNS, fournisseur et topologie matérielle | Variante de référence à sept services documentée ; pas de configuration effective. |
| 4.3 / 4.9 | BD-01–BD-12 validées ; prototype des expressions MySQL, tailles/longueurs résiduelles, normalisation e-mail/référence, index EXPLAIN, liste ULID API validée (19 tables), ordre DDL et fixtures | 31 tables candidates ; invariants RG08/19/31/73–77 inchangés ; aucune migration. |
| 4.4 / 4.7–4.9 | D38-A–F validés ; restent taux chiffrés, limites métier, unités commerciales, représentation du temps/taux et preuves, dépenses avant début, pertes non atelier et motifs d’ajustement | Aucun nouveau barème ; DECIMAL et arrondis fixés ; plafond D27 maintenu. |
| 4.4 / 4.7 | BK-01–10 validés ; détails des méthodes, historique, preuves et sécurité à préciser | Architecture validée ; ne pas réouvrir D01–45. |
| 4.5 / 4.7–4.9 | API-01–12 validées ; restent références preuves/taux, droits fins de lecture, limites texte/export, affichage local, normalisation e-mail, sécurité et contrôle contractuel réel | 93 opérations ; 74 chemins anglais ; aucun endpoint implémenté. |
| 4.6 / 4.7–4.9 | FE-01–12 validées ; FE-O01 résolu au contrat par API-E93 ; FE-O02–12, CT-09 à confirmer pédagogiquement, charte/variantes, outillage types, cache et KPI O12 ouverts | Aucun test ni implémentation ; CT-03 à démontrer. |
| 4.7 / 4.8–4.9 | SEC-01–12 validées ; DDL sessions/jetons, paramètres cookies/Argon2id, seuils anti-abus, renvoi et courses révocation, changement adresse, auto-désactivation hors dernier G, droits fins, format preuves/journal, liste événements et rétention chiffrée ouverts | API v0.17 et MPD métier inchangés ; voir registre SEC-O. |
| 4.8 | D44 : durée par défaut, point de départ, expiration, renouvellement, libération, relance automatique, gestion pendant travaux | Aucune perte d'accord ni réserve partielle ; cadence non fixée. |
| 4.8 | Verrous, isolation, deadlocks, idempotence, jobs, rapprochement physique, audit, gestion erreurs et retries | Aucune transaction ouverte pendant une action humaine ; pas de réexécution physique aveugle. |
| 4.9 | Tests, versions correctives, peerDependencies, build, CI/CD, sauvegardes et restauration, performances, sécurité et observabilité | O12 : objectifs et environnement de mesure à confirmer ; aucun test exécuté. |
| Validation métier | Catalogue de tests requis par catégorie, motifs de perte/retour, justificatifs/dette, abandon exceptionnel, droits lecture fins, conformité fiscale et droit de rétention | Ne pas substituer une décision technique à l'accord métier. |
| Phase 6 / O11 | Taille MVP, répartition, autorisation individuelle, Gantt, PERT et Scrum | Le cahier des charges reste applicable. |
| O12 | Périodes KPI, fuseau, seuils et population, rétention et environnement de test | Aucun seuil nouveau validé. |


Les vérifications de compatibilité et d'environnement (PHP/extensions, Composer, Node/npm, React/TypeScript, Vite/Vitest, MySQL et Docker) restent à faire. Pas de fallback vers une autre branche sans accord. Le choix d'un hébergeur devra permettre HTTPS, PHP 8.5/MySQL 8.4, cron/scheduler, worker ou solution compatible, stockage, SMTP et sauvegardes. Prochaine étape : 4.8, conception uniquement. [Registre BD](database-design/06-arbitrages.md). [Topologie](08-deployment-topology.md) et [ADR](adr/README.md).

D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. [Registre](backend-design/06-arbitrages-D38.md). Version de Brick Math, formats de preuve API résiduels, test des bornes, D44, réconciliation physique, idempotence et outbox restent ouverts.

[Registre API-01–12](api-design/06-arbitrages.md) : les décisions de contrat sont validées, pas les détails de sécurité et d'intégrité reportés en 4.7–4.8.

[Registre FE](frontend-design/08-arbitrages.md) · [Écarts résiduels](frontend-design/07-ecarts-tests.md). Aucun autre complément API validé.

[Registre SEC-01–12 et SEC-O](security-design/10-security-decisions.md) : principes validés, modalités candidates conservées ouvertes ; aucun nouveau droit/API/MPD métier.



---

## Original file: `docs/04-architecture/05-global-architecture.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/05-global-architecture.md)

# Architecture globale — v0.13

Phase 4.2 validée le 8 décembre 2026. Base : [v0.12](https://github.com/MOuhhaje/RepairWorkshop/tree/6c1bf3163bbd03027fcf9ebf6c770aa32c461aab/docs). D01–D45 et AT-01–AT-16 inchangés. [ADR](adr/README.md).

| ID | Domaine | Décision validée |
| --- | --- | --- |
| AG-01 | Architecture globale | Monolithe modulaire Laravel + SPA React |
| AG-02 | Organisation interne | Architecture multicouche pragmatique inspirée de Clean Architecture |
| AG-03 | Modules métier | Neuf modules métier et composants transversaux selon le catalogue proposé |
| AG-04 | Coordination | Workflows inter-modules synchrones, transactions communes et Jobs pour traitements différés |
| AG-05 | Dépôt | Monorepo avec backend/ et frontend/ |
| AG-06 | Frontend | Feature-based Architecture avec app/, features/ et shared/ |
| AG-07 | Entrée HTTP | Même origine, passerelle unique, API /api/v1 et fallback SPA distinct |
| AG-08 | Serveur et Compose | Apache + PHP et topologie Compose à adapter |
| AG-09 | Réseaux | Réseaux edge/application, exposition locale de la passerelle et de Mailpit uniquement |
| AG-10 | Persistance et disponibilité | Volumes persistants, healthchecks et migrations contrôlées séparément |
| AG-11 | Production | SPA statique + Laravel + scheduler + worker + MySQL privé ; fournisseur ouvert |
| AG-12 | Environnements | Development, Testing et Production isolés |

## Comparaison
| Option | Atout | Limite | Choix |
| --- | --- | --- | --- |
| MVC classique | Démarrage simple | Couplage croissant | Non retenu seul |
| Monolithe modulaire | Transactions communes, séparation métier | Discipline des dépendances | Retenu |
| Clean/hexagonale stricte | Isolation et testabilité | Coût d'abstractions | Principes retenus, pas stricte |
| Microservices | Déploiements indépendants | Transactions distribuées, réseau et coût | Non retenus |
| Événementiel distribué | Découplage temporel | Cohérence éventuelle des écritures critiques | Non retenu ; jobs internes différés |

Pondérations indicatives (30/20/20/10/15/5 % : intégrité, maintenabilité, simplicité développement, testabilité, déploiement, évolutivité). Notes estimées sur 5 : MVC 4.05, modulaire 4.75, Clean stricte 4.2, microservices 2.6. Pas de benchmark. Une architecture multicouche organise le code d'un monolithe, ce n'est pas un mode de déploiement.

## Couches
| Couche | Responsabilité |
| --- | --- |
| React SPA | Router v6, Bootstrap, Redux slices/thunks/selectors, Axios ; URL pour filtres, local pour formulaires ; pas d'autorité métier. |
| Passerelle Apache | Même origine, distribution SPA/proxy ; pas d'accès direct MySQL. |
| HTTP Laravel | Controllers, Form Requests, Resources, Sanctum, Policies ; rôle/ressource/phase. |
| Application | Cas d'utilisation, propriétaire de transaction, orchestration des contrats publics. |
| Métier | Invariants, calculs et transitions, propriété logique des écritures. |
| Infrastructure | Eloquent, MySQL, stockage privé, queue et mail. |
| Lecture | Projections autorisées, documents, KPI et historiques, pas de seconde vérité. |
| Scheduler/Worker | Déclenchement/consommation jobs et réutilisation des cas d'utilisation. |

Les modules ne dépendent pas de contrôleurs ni des workflows et ne mutent pas les détails internes d'autres modules. Les contrats publics et workflows évitent les cycles ; lectures inter-domaines via contrats/projections. Pas d'HTTP inter-modules. Eloquent permis dans modules, pas d'interface/repository/DTO artificiels. Les noms de classes techniques restent indicatifs.
## Workflows critiques
| Workflow indicatif | Modules coordonnés | TX |
| --- | --- | --- |
| OpenRepairCase | Identity, Reception, Dossiers | TX03 |
| AcceptDiagnosticTerms | Identity, Dossiers, Diagnostic | TX05 |
| AcceptQuote | Identity, Quotes, Stock, Dossiers | TX09 |
| ReviseQuote | Quotes, Stock, Interventions, Dossiers | TX10 |
| IssueParts | Stock, Interventions, Dossiers | TX12 |
| StartIntervention | Dossiers, Quotes, Stock, Interventions | TX14 |
| FinalizeAmount | Dossiers, Diagnostic, Quotes, Stock, Finance | TX16 |
| FinishWithoutRepair | Dossiers, Diagnostic, Quotes, Interventions, Stock | TX16-F |
| RectifyAmount | Finance, Dossiers | TX16-R |
| CancelRepairCase | Dossiers, Interventions, Stock | TX19 |
| ReturnDevice | Dossiers, Finance, Stock | TX22 |
| RetryReservations | Quotes, Stock, Dossiers, Settings | TX11 / D44 |

22 frontières initiales + 3 compléments v0.11 restent des frontières logiques ; aucune nouvelle TX validée ici. Les écritures atomiques partagent une connexion MySQL. Manque de stock : accord client conservé, aucune réserve partielle ; erreur technique avant commit : aucune confirmation fictive. Découpage exact TX09 et reprise à arbitrer 4.8. Jobs non critiques après commit, revalidation/idempotence, jamais démarrage automatique de réparation. Aucun verrou pendant une action humaine, aucun geste physique répété aveuglément.

## Risques
Surarchitecture : limiter abstractions. Cycles : contrats/workflows. Doubles jobs : gardes/idempotence. Fallback API : séparation routes et tests F5/JSON. Perte données : sauvegarde/restauration. Fuite : droits serveur, secrets isolés. Hébergeur : vérifier capacités. [Arbitrages ouverts](04-open-architecture-decisions.md). [Diagrammes](diagrams/README.md).



---

## Original file: `docs/04-architecture/06-module-catalog.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/06-module-catalog.md)

# Catalogue des modules — AG-03 / AG-04

Chaque classe et énumération métier a un propriétaire logique unique ; chaque CU a un propriétaire principal, sans exclure la coordination. Aucun nouveau modèle métier.
| ID | Module | Classes | Énumérations | CU | Responsabilité |
| --- | --- | --- | --- | --- | --- |
| MOD-01 | Identity | Utilisateur | Role | CU-01, CU-02, CU-03, CU-04 | Comptes, rôle unique, activation, preuve e-mail ; aucun rattachement historique. |
| MOD-02 | Reception | Client, CategorieAppareil, Appareil | — | CU-05, CU-06 | Fiches clients et appareils, propriété et historique. |
| MOD-03 | Dossiers | DossierReparation, AffectationTechnicien, HistoriqueStatut, Annulation, Abandon, Restitution | Avancement, ResultatTechnique, OrigineAction, DecisionAbandon | CU-07, CU-08, CU-09, CU-33, CU-41, CU-42 | Cycle de vie, technicien unique, fin explicite avant travaux, annulation, abandon et restitution ; CU-29 coordonné avec Finance. |
| MOD-04 | Diagnostic | TarifDiagnostic, AccordDiagnostic, Diagnostic | — | CU-10, CU-11, CU-12 | Tarif historique, accord propriétaire et diagnostic unique. |
| MOD-05 | Quotes | Devis, VersionDevis, LigneDevis, DecisionDevis | ChoixDevis, EtatVersionDevis, TypeLigneDevis | CU-13, CU-14, CU-15, CU-16, CU-17, CU-19 | Versions, décision unique, remise, immutabilité. |
| MOD-06 | Stock | Piece, DemandePiece, ReservationStock, EvenementReservation, MouvementStock | TypeEvenementReservation, TypeMouvementStock | CU-20, CU-21, CU-22, CU-23, CU-24, CU-25 | Réservations complètes, mouvements, coût historique, validité et relance. |
| MOD-07 | Interventions | Intervention, TestTechnique | EtatIntervention, ResultatTest | CU-26, CU-27 | Planification distincte du début, tentatives et tests requis. |
| MOD-08 | Finance | FraisReel, SituationFinanciere, Paiement, CorrectionPaiement, RectificationMontant | NatureFrais, EtatFinancier, ModePaiement, TypeCorrection, DecisionDette | CU-28, CU-29, CU-30, CU-31, CU-32 | Montant final, espèces, dette, rectification et correction distinctes. |
| MOD-09 | Settings | ParametresAtelier | — | CU-18 | Paramètres atelier, durée devis, support D44 ; détails ouverts. |

## Composants transversaux
| Composant | CU | Responsabilité |
| --- | --- | --- |
| ReadModels | CU-34 | Espace client, projections autorisées |
| Documents | CU-35 | Consultation/impression devis et reçus selon droits |
| Reporting | CU-36, CU-37, CU-38 | KPI, recherche et historiques |
| Notifications | CU-39 | Notifications métier facultatives ; vérification e-mail obligatoire reste Identity |
| Export | CU-40 | Export autorisé facultatif |

Contrats publics : Identity fournit identité/activité/rôle ; Reception propriété et appareil ; Dossiers état et affectation ; Diagnostic accord et tarif historique ; Quotes autorisation et versions ; Stock disponibilité et mouvements ; Interventions tentatives/tests ; Finance dette et paiement ; Settings paramètres. Les workflows coordonnent, les modules possèdent leurs écritures. OrigineAction est rattachée à Dossiers pour le catalogue ; mutualisation dans Shared à étudier. Les droits et priorités restent ceux des [spécifications](../03-uml/use-case-specifications/README.md).

Contrôle : 30 classes, 17 énumérations, 42 CU attribués une fois ; neuf modules et cinq composants transversaux. Pas de classes techniques comptées.



---

## Original file: `docs/04-architecture/07-repository-organization.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/07-repository-organization.md)

# Monorepo et packages — AG-05 / AG-06

Arborescence cible indicative. Deux applications, builds et dépendances distincts ; documentation commune ; aucun dossier applicatif créé.

```text
RepairWorkshop/
├── backend/
│   ├── app/
│   │   ├── Http/{Controllers/Api/V1,Middleware,Requests,Resources}/
│   │   ├── Application/Workflows/
│   │   ├── Modules/
│   │   │   ├── Identity/
│   │   │   ├── Reception/
│   │   │   ├── Dossiers/
│   │   │   ├── Diagnostic/
│   │   │   ├── Quotes/
│   │   │   ├── Stock/
│   │   │   ├── Interventions/
│   │   │   ├── Finance/
│   │   │   └── Settings/
│   │   ├── ReadModels/
│   │   ├── Documents/
│   │   ├── Jobs/
│   │   ├── Notifications/
│   │   ├── Policies/
│   │   ├── Console/
│   │   ├── Shared/
│   │   └── Providers/
│   ├── bootstrap/
│   ├── config/
│   ├── database/
│   ├── public/
│   ├── routes/
│   ├── storage/
│   ├── tests/
│   ├── artisan
│   └── composer.json
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── app/{router,store,providers}/
│   │   ├── features/{auth,users,clients,devices,dossiers,diagnostics,quotes,stock,interventions,finance,settings,dashboard,portal,documents}/
│   │   ├── shared/{api,components,hooks,layouts,types,utils}/
│   │   ├── assets/
│   │   ├── styles/
│   │   └── main.tsx
│   ├── tests/
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── docker/{apache,php}/
├── docs/ (existant)
├── .github/workflows/
├── compose.yaml
├── .gitignore
├── .env.example
├── CONTRIBUTING.md
├── README.md
└── CHANGELOG.md
```
Accolades : groupes de sous-dossiers, pas noms littéraux. Un module complexe peut contenir Models, Actions, Services, Contracts, DTOs, Enums, Exceptions selon nécessité ; pas d'abstraction systématique. app assemble, features porte pages/composants/hooks/api/store/types, shared ne dépend pas des features. Exemple dossiers : dossiersSlice.ts, dossiersThunks.ts, dossiersSelectors.ts. Thunks explicites, client Axios central, selectors externes, données filtrées non stockées, URL recherche + deux filtres. Pagination API-07, stratégie Redux/URL FE-04–06 et KPI serveur FE-12 validés ; CT-09 et périodes KPI à confirmer. Document académique JS commenté malgré TS strict. Conventions détaillées, lockfiles, branches, CI/CD, secrets et répartition des commits restent ouverts. Aucun fichier exécutable ajouté.

[Architecture frontend validée v0.17](frontend-design/README.md). Arborescence cible, pas de dossier applicatif créé.



---

## Original file: `docs/04-architecture/08-deployment-topology.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/08-deployment-topology.md)

# Topologie Apache/PHP et Compose — AG-07–AG-12

AG-08 choisit Apache + PHP et remplace la proposition Nginx/PHP-FPM. Variante de référence de conception : sept services, passerelle Apache reverse proxy et backend Apache/PHP privé, reliés par HTTP interne. Cette séparation respecte AG-09 (gateway sans accès DB). SAPI PHP, version Apache, images, VirtualHosts, modules, ressources et ports effectifs ouverts ; aucune configuration créée. Un regroupement gateway/backend demanderait de revoir l'isolation, il n'est pas retenu ici.

## Développement
| Service | Rôle | Réseaux | Port interne indicatif | Exposition hôte |
| --- | --- | --- | --- | --- |
| gateway | Apache reverse proxy | edge | 80 | 127.0.0.1:8080 → 80 |
| frontend | Node 24 / Vite / HMR | edge | 5173 | Aucune |
| backend | Apache + PHP 8.5 / Laravel 13 ; DocumentRoot public/ | edge, application | 80 | Aucune |
| db | MySQL 8.4 LTS, InnoDB candidat | application | 3306 | Aucune |
| scheduler | Laravel Scheduler, même release | application | — | Aucune |
| worker | Database Queue, même release | application | — | Aucune |
| mailpit | SMTP local et UI | application | 1025, 8025 | 127.0.0.1:8025 → 8025 (UI) |

Gateway parle HTTP/WebSocket à Vite et HTTP au backend ; backend/scheduler/worker parlent SQL à db ; backend/worker utilisent Mailpit SMTP. Gateway n'a pas d'interface application ; Vite/DB/SMTP/backend non publiés. Réseau privé ne remplace pas droits métier. Deux réseaux logiques, pas un pare-feu déjà configuré.

## Routage de même origine
Exemples http://localhost:8080 et https://repairworkshop.example.com (domaine fictif). Routes Laravel prioritaires ; route API inconnue = JSON et statut approprié, pas index.html 200.
| Requête illustrative (contrats 4.5/4.7 ouverts) | Développement | Production |
| --- | --- | --- |
| GET /, GET /dossiers/42, GET /login | Proxy Vite | React dist/ et Router |
| /api/v1 et sous-chemins, toutes méthodes | Proxy backend avec préfixe | Backend Laravel |
| GET /sanctum/csrf-cookie ; POST /login ; POST /logout | Backend | Backend |
| Inscription/vérification e-mail et autres chemins Laravel retenus | Backend ; liste à définir | Backend ; redirection SPA contrôlée |
| Assets, HMR | Vite HTTP + WebSocket | Assets statiques ; pas de HMR |
| Route SPA inconnue GET/HEAD | React 404 | React 404 |
| Route API/auth inconnue ou méthode non admise | Erreur backend sans fallback | Erreur backend sans fallback |

Conserver hôte/protocole d'origine selon trusted proxies à définir, en-têtes/status JSON ; CSRF/cookies/session. Proxy inverse seulement. DocumentRoot Laravel public/, ne pas exposer .env/vendor/storage privé. Candidats mod_proxy/mod_proxy_http et rewrite, WebSocket HMR ; SAPI (par exemple image PHP variante apache/mod_php) et configuration à préciser, pas de validation implicite. 

## Persistance et démarrage
| Ressource | Politique |
| --- | --- |
| mysql_data | Persistant, distinct par environnement ; sauvegarde séparée, restauration vérifiée ultérieurement |
| Sources/dépendances | Montages dev ; vendor/node_modules reproductibles, release immuable en prod |
| Stockage privé | Partagé selon besoin entre backend/worker/scheduler, droits et rétention à définir |
| Secrets | Séparés dev/test/prod, jamais Git ni bundle |
| Initialisation | DB disponible ; migration contrôlée une fois ; API et jobs après schéma prêt ; pas de migrations concurrentes |
| Healthchecks | DB/backend prêts ; surveillance scheduler/worker ; gérer indisponibilités après démarrage |
| Release | Même code Laravel/dépendances pour backend/scheduler/worker ; redémarrage coordonné des workers, migrations compatibles à concevoir |

D44 : scheduler déclenche, worker traite ; recontrôler autorisation, validité réserve et besoins restants ; lot atomique complet ou rien. Cadence, expiration, renouvellement, libération, gestion travaux actifs, idempotence et retries ouverts en 4.8. Jobs dépendants d'une mutation après commit, mécanisme fiable à préciser. Aucun démarrage automatique de réparation.

## Production
HTTPS 443 → Apache cible distribuant dist/ et proxy vers backend Laravel/PHP privé (HTTP interne si séparation retenue). Scheduler/worker supervisés, même release ; MySQL privé, stockage durable, sauvegardes protégées séparées, SMTP réel. Pas de Vite ni Mailpit en production, debug off. Node nécessaire au build, pas runtime SPA statique. Fournisseur, TLS/DNS, SAPI, topologie matérielle, supervision et observabilité ouverts. Vérifier PHP 8.5, MySQL 8.4, HTTPS, F5, scheduler, worker compatible, stockage privé, SMTP et sauvegardes avant sélection.

## Environnements
| Environnement | Isolation et usage |
| --- | --- |
| Development | Compose, Vite, Mailpit, données fictives et secrets locaux ; Redux DevTools |
| Testing | MySQL 8.4 dédié, secrets/volumes distincts, fixtures ; PHPUnit, Vitest, RTL puis Playwright ; vrai moteur pour concurrence |
| Production | Données réelles protégées, TLS, SMTP réel, sauvegardes ; aucun test sur production |

Staging facultatif non imposé. Aucune installation, migration, configuration Compose ou test exécuté.
## Références
- [Apache mod_proxy](https://httpd.apache.org/docs/2.4/mod/mod_proxy.html), [mod_rewrite](https://httpd.apache.org/docs/2.4/mod/mod_rewrite.html).
- [PHP image officielle](https://hub.docker.com/_/php), [Docker Compose](https://docs.docker.com/compose/), [réseaux](https://docs.docker.com/compose/how-tos/networking/).
- [Laravel deployment](https://laravel.com/docs/13.x/deployment), [Sanctum](https://laravel.com/docs/13.x/sanctum), [queue](https://laravel.com/docs/13.x/queues), [scheduler](https://laravel.com/docs/13.x/scheduling).



---

## Original file: `docs/04-architecture/09-architecture-traceability.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/09-architecture-traceability.md)

# Matrice AG — v0.13

Contributions documentaires et tests existants, pas preuve de réalisation. Matrices métier et AT inchangées.
| AG | D | AT | ENF | CT | Tests | Diagrammes |
| --- | --- | --- | --- | --- | --- | --- |
| AG-01 | D28,D41,D43 | AT-01,AT-03,AT-08 | ENF-16,ENF-20,ENF-26 | CT-01,CT-02 | T32,T50,T90,T95 | DCMP-01,DPKG-01 |
| AG-02 | D45 | AT-01,AT-14 | ENF-05,ENF-20,ENF-22 | CT-04,CT-15 | T58,T94 | DPKG-01 |
| AG-03 | D01,D23,D32,D34,D36 | AT-01,AT-05 | ENF-03,ENF-20,ENF-21 | CT-02,CT-05,CT-19 | T74,T76,T81 | DCMP-01,DPKG-01 |
| AG-04 | D19,D28,D29,D41,D43,D44 | AT-01,AT-08,AT-13 | ENF-16,ENF-18,ENF-26,ENF-29,ENF-30 | CT-04 | T29,T32,T50,T51,T54,T69,T90,T95,T98 | DCMP-01,DPKG-01 |
| AG-05 | D14,D45 | AT-01,AT-03,AT-15 | ENF-20,ENF-24 | CT-21,CT-22,CT-23 | — | DPKG-01 |
| AG-06 | D05,D23 | AT-03,AT-04,AT-05,AT-06,AT-07,AT-11 | ENF-11,ENF-20,ENF-21 | CT-05,CT-06,CT-07,CT-08,CT-09,CT-10,CT-11,CT-12,CT-13,CT-14,CT-16,CT-17,CT-18 | T14,T16,T18 | DPKG-01 |
| AG-07 | D05,D14,D20 | AT-06,AT-11,AT-12,AT-16 | ENF-04,ENF-08,ENF-23,ENF-32 | CT-01,CT-11,CT-20,CT-25 | T06,T15,T16,T17,T46 | DCMP-01,DDEP-01,DDEP-02 |
| AG-08 | D14,D44,D45 | AT-01,AT-02,AT-09,AT-13,AT-15,AT-16 | ENF-04,ENF-20,ENF-24 | CT-01,CT-20,CT-22 | T17 | DDEP-01,DDEP-02 |
| AG-09 | D20,D23,D39 | AT-08,AT-12,AT-13,AT-15 | ENF-03,ENF-04,ENF-25 | CT-19,CT-20 | T09,T10,T47,T86 | DDEP-01,DDEP-02 |
| AG-10 | D29,D43,D44 | AT-08,AT-13,AT-15 | ENF-09,ENF-15,ENF-19,ENF-26 | CT-22 | T32,T95 | DDEP-01,DDEP-02 |
| AG-11 | D20,D44 | AT-10,AT-13,AT-16 | ENF-04,ENF-08,ENF-09,ENF-19,ENF-32 | CT-20,CT-22,CT-25 | T15,T17,T46,T97,T98 | DDEP-02 |
| AG-12 | D45 | AT-08,AT-14,AT-15 | ENF-19,ENF-22,ENF-24,ENF-26 | CT-15,CT-22,CT-26 | T29,T32,T90,T95,T98 | DDEP-01,DDEP-02 |

## Liens fonctionnels
| Domaines | EF principales | UML | Tests |
| --- | --- | --- | --- |
| Identity, Reception, Dossiers | EF-01,02,03,04,05,06,07,31 | DA-01/02, DS-01/02, DET-01/02 | T11,T60,T76,T86 |
| Diagnostic, Quotes | EF-09,10,11,12,13,32,37,41,42 | DA-03–05, DS-03–06, DET-03/04 | T61,T74,T89,T90,T91 |
| Stock, Interventions | EF-14,16,17,18,19,38,39,40,46 | DA-06/07, DS-07/08, DET-05/06 | T29,T50,T51,T92,T97,T98,T99 |
| Finance, Dossiers | EF-15,21,22,23,33,34,35,43,44,45 | DA-08–10, DS-09–14, DET-02/07/08 | T54,T58,T65,T87,T93,T94,T95 |
| Lecture et documents | EF-24,25,26,27,28 | DS-15, CU-34–38 | T14,T15,T16,T17 |

[Catalogue](06-module-catalog.md) : 42 CU, 30 classes, 17 énumérations répartis une fois. [Architecture](05-global-architecture.md) : workflows ↔ TX. [CT-01–26 ↔ AT](03-technology-traceability.md) maintenue ; CT-24 et autorisation individuelle restent O11. Aucun test exécuté.

## Conception relationnelle v0.14

[BD-01–BD-12 ↔ décisions, CI/RG et tests](database-design/07-database-traceability.md) ; 64 AS référencées, 31 tables dont journal technique générique, 17 énumérations préservées. D38 tailles DECIMAL ouvertes ; DATETIME(6) UTC validé. Aucun changement des exigences ou modèles métier, aucune preuve d'exécution.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.

## Sécurité et preuves v0.18
[SEC-01–12 ↔ CU/API/ENF/CT/T et SEC-T](security-design/09-traceability-matrix.md). Aucune modification des référentiels, 20 scénarios locaux candidats, aucune preuve d’exécution.



---

## Original file: `docs/04-architecture/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/README.md)

# Phase 4 — Architecture technique (v0.18)

Phase 4.1 validée le 8 décembre 2026 : AT-01–AT-16, sur la base du [référentiel v0.11](https://github.com/MOuhhaje/RepairWorkshop/tree/4695101f6147eb47e02d99189a13650eef638093/docs). Phase 4.2 validée le 8 décembre 2026 : AG-01–AG-12, base [v0.12](https://github.com/MOuhhaje/RepairWorkshop/tree/6c1bf3163bbd03027fcf9ebf6c770aa32c461aab/docs). Phase 4.3 validée le 8 décembre 2026 : BD-01–BD-12, base [v0.13](https://github.com/MOuhhaje/RepairWorkshop/tree/add303705e59da2583aba139d013879d2077055e/docs). Les 45 décisions métier, 87 RG, 46 EF, 34 ENF, 26 CT, 46 CA, 100 scénarios et 42 CU restent inchangés.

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
- [Conception MySQL (MLD, MPD, BD, DR-00–04)](database-design/README.md)
- [Traçabilité BD](database-design/07-database-traceability.md)

| Phase | Livrable | Statut |
|---|---|---|
| 4.1 | Choix technologiques | Validés, compatibilité pratique à vérifier |
| 4.2 | Architecture globale et organisation du dépôt | Validés et publiés ; détails techniques ouverts |
| 4.3 | Modèle relationnel, contraintes, index | Validés ; tailles DECIMAL résolues par D38-A ; prototype ouvert |
| 4.4 | Architecture backend, services et calculs | Validés et publiés — BK-01–10 et D38-A–F |
| 4.5 | API REST, contrats, erreurs | Validés et publiés — API-01–12 |
| 4.6 | Architecture React/Redux | Validée et publiée — FE-01–12 |
| 4.7 | Sécurité et preuve | Validée et publiée — SEC-01–12 ; détails ouverts |
| 4.8 | Transactions, concurrence, stock et relances | À concevoir |
| 4.9 | Qualité, tests, sauvegardes, CI/CD | À concevoir |

Aucun code, migration, Dockerfile, compose.yaml, workflow ou installation créé. Les choix de détail et versions correctives ne sont pas validés ; aucun test exécuté. L'architecture globale est validée ; Apache + PHP retenu. La topologie précise, images et configurations restent à spécifier. Modèle MySQL validé, 31 tables dont journal technique générique ; DATETIME(6) UTC et tailles DECIMAL validées. Contrats API validés en v0.16 et complétés uniquement par API-E93 en v0.17 ; architecture frontend validée. SEC-01–12 validées en v0.18 ; API v0.17 et MPD métier inchangés. Prochaine étape : 4.8 — transactions, concurrence et fiabilité.

- [Architecture backend v0.15](backend-design/README.md)
- [Arbitrages D38-A–F](backend-design/06-arbitrages-D38.md)
- [Traçabilité BK](backend-design/07-traceabilite-et-validation.md)

- [API REST v0.17](api-design/README.md)
- [OpenAPI 3.1.2](api-design/openapi.yaml)
- [Traçabilité API](api-design/04-traceabilite.md)

- [Architecture frontend v0.17](frontend-design/README.md)
- [Registre FE](frontend-design/08-arbitrages.md)
- [Traçabilité MF/CU/API/CT](frontend-design/06-traceabilite.md)

- [Sécurité et preuves v0.18](security-design/README.md)
- [Registre SEC et écarts](security-design/10-security-decisions.md)
- [Traçabilité SEC](security-design/09-traceability-matrix.md)



---

## Original file: `docs/04-architecture/adr/AG-01.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-01.md)

# AG-01 — Architecture globale

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D28,D41,D43. AT : AT-01,AT-03,AT-08. ENF : ENF-16,ENF-20,ENF-26. CT : CT-01,CT-02.

## Alternatives
MVC classique ; microservices ; événementiel distribué.

## Décision
Monolithe modulaire Laravel + SPA React.

## Conséquences
Une application métier et une base commune ; cohérence transactionnelle et déploiement simple ; discipline de séparation des modules.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T32,T50,T90,T95. Diagrammes : [DCMP-01](../diagrams/DCMP-01.puml), [DPKG-01](../diagrams/DPKG-01.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-02.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-02.md)

# AG-02 — Organisation interne

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D45. AT : AT-01,AT-14. ENF : ENF-05,ENF-20,ENF-22. CT : CT-04,CT-15.

## Alternatives
MVC sans séparation métier ; Clean/hexagonale stricte.

## Décision
Architecture multicouche pragmatique inspirée de Clean Architecture.

## Conséquences
Adaptateurs HTTP, application, métier, infrastructure ; éviter repository, DTO et interfaces artificiels pour chaque classe.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T58,T94. Diagrammes : [DPKG-01](../diagrams/DPKG-01.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-03.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-03.md)

# AG-03 — Modules métier

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D01,D23,D32,D34,D36. AT : AT-01,AT-05. ENF : ENF-03,ENF-20,ENF-21. CT : CT-02,CT-05,CT-19.

## Alternatives
Packages purement techniques ; services distribués.

## Décision
Neuf modules métier et composants transversaux selon le catalogue proposé.

## Conséquences
Propriété logique des 30 classes et 42 CU ; lecture séparée, sans seconde source de vérité.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T74,T76,T81. Diagrammes : [DCMP-01](../diagrams/DCMP-01.puml), [DPKG-01](../diagrams/DPKG-01.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-04.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-04.md)

# AG-04 — Coordination

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D19,D28,D29,D41,D43,D44. AT : AT-01,AT-08,AT-13. ENF : ENF-16,ENF-18,ENF-26,ENF-29,ENF-30. CT : CT-04.

## Alternatives
HTTP inter-modules ; événements asynchrones pour écritures critiques.

## Décision
Workflows inter-modules synchrones, transactions communes et Jobs pour traitements différés.

## Conséquences
Un propriétaire de transaction par commande ; contrats publics ; relecture des gardes ; jobs non critiques après commit, pas de duplication des règles.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T29,T32,T50,T51,T54,T69,T90,T95,T98. Diagrammes : [DCMP-01](../diagrams/DCMP-01.puml), [DPKG-01](../diagrams/DPKG-01.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-05.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-05.md)

# AG-05 — Dépôt

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D14,D45. AT : AT-01,AT-03,AT-15. ENF : ENF-20,ENF-24. CT : CT-21,CT-22,CT-23.

## Alternatives
Deux dépôts ; React dans resources Laravel.

## Décision
Monorepo avec backend/ et frontend/.

## Conséquences
Contrats et documentation synchronisés ; deux applications et builds distincts.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : —. Diagrammes : [DPKG-01](../diagrams/DPKG-01.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-06.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-06.md)

# AG-06 — Frontend

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D05,D23. AT : AT-03,AT-04,AT-05,AT-06,AT-07,AT-11. ENF : ENF-11,ENF-20,ENF-21. CT : CT-05,CT-06,CT-07,CT-08,CT-09,CT-10,CT-11,CT-12,CT-13,CT-14,CT-16,CT-17,CT-18.

## Alternatives
Organisation seulement par type de fichier.

## Décision
Feature-based Architecture avec app/, features/ et shared/.

## Conséquences
app assemble ; features portent comportements métier ; shared indépendant de features. Redux/Router/Bootstrap imposés.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T14,T16,T18. Diagrammes : [DPKG-01](../diagrams/DPKG-01.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-07.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-07.md)

# AG-07 — Entrée HTTP

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D05,D14,D20. AT : AT-06,AT-11,AT-12,AT-16. ENF : ENF-04,ENF-08,ENF-23,ENF-32. CT : CT-01,CT-11,CT-20,CT-25.

## Alternatives
Origines séparées ; fallback global aveugle.

## Décision
Même origine, passerelle unique, API /api/v1 et fallback SPA distinct.

## Conséquences
Cookies/CSRF simplifiés ; router méthodes et chemins Laravel avant fallback, préserver erreurs JSON ; HMR local.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T06,T15,T16,T17,T46. Diagrammes : [DCMP-01](../diagrams/DCMP-01.puml), [DDEP-01](../diagrams/DDEP-01.puml), [DDEP-02](../diagrams/DDEP-02.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-08.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-08.md)

# AG-08 — Serveur et Compose

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D14,D44,D45. AT : AT-01,AT-02,AT-09,AT-13,AT-15,AT-16. ENF : ENF-04,ENF-20,ENF-24. CT : CT-01,CT-20,CT-22.

## Alternatives
Nginx/PHP-FPM proposé initialement.

## Décision
Apache + PHP et topologie Compose à adapter.

## Conséquences
Variante de conception à sept services : passerelle Apache reverse proxy et backend Apache/PHP privé via HTTP ; SAPI, versions exactes et configuration à préciser.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T17. Diagrammes : [DDEP-01](../diagrams/DDEP-01.puml), [DDEP-02](../diagrams/DDEP-02.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-09.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-09.md)

# AG-09 — Réseaux

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D20,D23,D39. AT : AT-08,AT-12,AT-13,AT-15. ENF : ENF-03,ENF-04,ENF-25. CT : CT-19,CT-20.

## Alternatives
Réseau plat ; tous ports publiés.

## Décision
Réseaux edge/application, exposition locale de la passerelle et de Mailpit uniquement.

## Conséquences
edge : gateway/frontend/backend ; application : backend/db/scheduler/worker/mailpit. Gateway sans accès direct DB ; UI Mailpit loopback ; SMTP privé.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T09,T10,T47,T86. Diagrammes : [DDEP-01](../diagrams/DDEP-01.puml), [DDEP-02](../diagrams/DDEP-02.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-10.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-10.md)

# AG-10 — Persistance et disponibilité

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D29,D43,D44. AT : AT-08,AT-13,AT-15. ENF : ENF-09,ENF-15,ENF-19,ENF-26. CT : CT-22.

## Alternatives
Données éphémères ; migrations concurrentes à chaque démarrage.

## Décision
Volumes persistants, healthchecks et migrations contrôlées séparément.

## Conséquences
MySQL/stockage privé durables, schéma prêt avant API/jobs ; healthcheck ne remplace ni gestion d'erreur ni sauvegarde.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T32,T95. Diagrammes : [DDEP-01](../diagrams/DDEP-01.puml), [DDEP-02](../diagrams/DDEP-02.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-11.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-11.md)

# AG-11 — Production

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D20,D44. AT : AT-10,AT-13,AT-16. ENF : ENF-04,ENF-08,ENF-09,ENF-19,ENF-32. CT : CT-20,CT-22,CT-25.

## Alternatives
Vite public ; Mailpit en production ; hébergement sans worker.

## Décision
SPA statique + Laravel + scheduler + worker + MySQL privé ; fournisseur ouvert.

## Conséquences
Apache/HTTPS comme cible, dist statique, SMTP réel, stockage privé et sauvegardes ; fournisseur/topologie matérielle ouverts.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T15,T17,T46,T97,T98. Diagrammes : [DDEP-02](../diagrams/DDEP-02.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/AG-12.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/AG-12.md)

# AG-12 — Environnements

Statut : acceptée le 8 décembre 2026 ; base v0.12, version v0.13.

## Contexte
D : D45. AT : AT-08,AT-14,AT-15. ENF : ENF-19,ENF-22,ENF-24,ENF-26. CT : CT-15,CT-22,CT-26.

## Alternatives
Base partagée ; staging obligatoire.

## Décision
Development, Testing et Production isolés.

## Conséquences
Même branches technologiques, secrets et bases distincts ; MySQL réel pour concurrence ; staging facultatif.
Détails non validés dans [arbitrages ouverts](../04-open-architecture-decisions.md). Aucun code ou test exécuté.

## Traçabilité
Tests : T29,T32,T90,T95,T98. Diagrammes : [DDEP-01](../diagrams/DDEP-01.puml), [DDEP-02](../diagrams/DDEP-02.puml). [Matrice](../09-architecture-traceability.md).



---

## Original file: `docs/04-architecture/adr/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/adr/README.md)

# ADR — v0.13

AG-01–12 validées le 8 décembre 2026 ; D/AT inchangées.

| ID | Sujet | Statut |
| --- | --- | --- |
| [AG-01](AG-01.md) | Architecture globale | Acceptée |
| [AG-02](AG-02.md) | Organisation interne | Acceptée |
| [AG-03](AG-03.md) | Modules métier | Acceptée |
| [AG-04](AG-04.md) | Coordination | Acceptée |
| [AG-05](AG-05.md) | Dépôt | Acceptée |
| [AG-06](AG-06.md) | Frontend | Acceptée |
| [AG-07](AG-07.md) | Entrée HTTP | Acceptée |
| [AG-08](AG-08.md) | Serveur et Compose | Acceptée |
| [AG-09](AG-09.md) | Réseaux | Acceptée |
| [AG-10](AG-10.md) | Persistance et disponibilité | Acceptée |
| [AG-11](AG-11.md) | Production | Acceptée |
| [AG-12](AG-12.md) | Environnements | Acceptée |



---

## Original file: `docs/04-architecture/api-design/01-endpoints.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/01-endpoints.md)

# Catalogue des opérations REST — v0.17

Base [v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355). Les chemins sont complets, pas de DELETE générique ; exceptions CU05 pour fiche strictement sans compte, historique ni dépendance et CU23/FE-11 pour pièce inutilisée, sans historique ni dépendance, compteurs nuls. Codes API-E stables dans ce dossier ; priorité CU M/S/C. Les rôles sont des restrictions, jamais une garantie d’autorisation. Les requêtes sans corps ne transmettent aucun attribut autoritaire.

| ID | Méthode | URI | CU | Rôles | Opération | Entrée | Sortie / HTTP | Garde | Priorité |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| API-E01 | GET | `/sanctum/csrf-cookie` | 01 | PUBLIC | InitializeCsrf | — | — / 204 | Route infrastructure AT-12, pas un CU autonome. | M |
| API-E02 | POST | `/login` | 01 | PUBLIC | Authenticate | Login | Compte / 200 | Compte actif ; non vérifié limité au parcours de vérification. | M |
| API-E03 | POST | `/logout` | 01 | AUTH | EndSession | — | — / 204 | Invalider session ; même compte non vérifié. | M |
| API-E04 | GET | `/api/v1/me` | 01 | AUTH | GetSession | — | Compte / 200 | Session active, aucune permission métier supplémentaire. | M |
| API-E05 | POST | `/api/v1/auth/registrations` | 02 | PUBLIC | RegisterClient | Inscription | Compte / 201 | CLIENT imposé ; nouvelle fiche, aucun rattachement. | M |
| API-E06 | POST | `/api/v1/auth/email-verification` | 03 | C_NV | VerifyEmail | Verification | Compte / 200 | Compte actif, jeton lié, authentique, temporaire ; format 4.7. | M |
| API-E07 | POST | `/api/v1/auth/email-verification/resend` | 03 | C_NV | ResendVerificationEmail | — | — / 202 | Renvoi candidat, politique 4.7 ; acceptation du traitement ne garantit pas livraison. | M |
| API-E08 | GET | `/api/v1/users` | 04 | G | ListAccounts | — | Compte[] / 200 | G seul ; données minimales. | M |
| API-E09 | POST | `/api/v1/users` | 04 | G | CreateInternalAccount | CompteInterne | Compte / 201 | Rôle interne unique, email unique. | M |
| API-E10 | GET | `/api/v1/users/{user}` | 04 | G | GetAccount | — | Compte / 200 |  | M |
| API-E11 | PATCH | `/api/v1/users/{user}` | 04 | G | UpdateInternalProfile | ProfilInterne | Compte / 200 | Nom/prénom seuls ; changement email/rôle ouvert ; compte interne uniquement. | M |
| API-E12 | PATCH | `/api/v1/users/{user}/activity` | 04 | G | SetAccountActivity | Activite | Compte / 200 | D39 ; révocation et dernier gérant 4.7. | M |
| API-E13 | GET | `/api/v1/clients` | 05 | GR | ListClients | — | Client[] / 200 | Pas de liaison historique. | M |
| API-E14 | POST | `/api/v1/clients` | 05 | GR | CreateClient | ClientInput | Client / 201 | Fiche administrative sans compte, ne permet pas ouverture dossier sans propriétaire vérifié ; aucun rattachement. | M |
| API-E15 | GET | `/api/v1/clients/{client}` | 05 | GR | GetClient | — | Client / 200 |  | M |
| API-E16 | PATCH | `/api/v1/clients/{client}` | 05 | GR | UpdateClient | ClientPatch | Client / 200 | Coordonnées de fiche, jamais modification du compte associé ni rattachement. | M |
| API-E17 | GET | `/api/v1/device-categories` | 06,10 | GR | ListCategories | — | Categorie[] / 200 | Lecture de référence pour réception/tarifs. | M |
| API-E18 | GET | `/api/v1/devices` | 06 | GR | ListDevices | — | Appareil[] / 200 | Périmètre autorisé. | M |
| API-E19 | POST | `/api/v1/devices` | 06 | GR | CreateDevice | AppareilInput | Appareil / 201 | Client existant, propriété vérifiée à ouverture dossier. | M |
| API-E20 | GET | `/api/v1/devices/{device}` | 06 | GR | GetDevice | — | Appareil / 200 |  | M |
| API-E21 | PATCH | `/api/v1/devices/{device}` | 06 | GR | UpdateDevice | AppareilPatch | Appareil / 200 | Pas de transfert propriétaire ; garde historique catégorie ouverte. | M |
| API-E22 | GET | `/api/v1/repair-cases` | 08,37 | GRT | ListRepairCases | — | Dossier[] / 200 | T uniquement affectés ; filtres avant pagination. | M |
| API-E23 | POST | `/api/v1/repair-cases` | 07 | GR | OpenRepairCase | DossierInput | Dossier / 201 | D25/RG08 ; un actif/appareil, compte actif vérifié. | M |
| API-E24 | GET | `/api/v1/repair-cases/{repair_case}` | 08 | GRT | GetRepairCase | — | Dossier / 200 | T affecté ; projection minimale sans finance. | M |
| API-E25 | POST | `/api/v1/repair-cases/{repair_case}/assignment` | 09 | GR | AssignTechnician | AffectationInput | Affectation / 201 | Technicien actif, affectation unique D33. | M |
| API-E26 | GET | `/api/v1/device-categories/{category}/diagnostic-tariff` | 10 | G | GetDiagnosticTariff | — | Tarif / 200 |  | M |
| API-E27 | PUT | `/api/v1/device-categories/{category}/diagnostic-tariff` | 10 | G | SetDiagnosticTariff | TarifInput | Tarif / 200 | Montant positif ; snapshots inchangés. | M |
| API-E28 | GET | `/api/v1/repair-cases/{repair_case}/diagnostic-terms` | 11 | GR | ReadDiagnosticTermsStaff | — | ConditionsDiagnostic / 200 | Communication uniquement. | M |
| API-E29 | GET | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-terms` | 11 | C | ReadDiagnosticTerms | — | ConditionsDiagnostic / 200 | Propriétaire vérifié. | M |
| API-E30 | POST | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | 11 | C | AcceptDiagnosticTerms | Consentement | Accord / 201 | D26, recontrôler montant/conditions présentés ; auteur serveur. | M |
| API-E31 | GET | `/api/v1/repair-cases/{repair_case}/diagnostic` | 12 | T | GetDiagnostic | — | Diagnostic / 200 | Affecté ; droits lecture personnel autres ouverts. | M |
| API-E32 | POST | `/api/v1/repair-cases/{repair_case}/diagnostic` | 12 | T | StartDiagnostic | — | Diagnostic / 201 | Accord préalable, diagnostic unique. | M |
| API-E33 | POST | `/api/v1/diagnostics/{diagnostic}/completion` | 12 | T | CompleteDiagnostic | DiagnosticConclusion | Diagnostic / 200 | Affecté, constats historiques préservés. | M |
| API-E34 | POST | `/api/v1/diagnostics/{diagnostic}/investigations` | 12 | T | AppendInvestigation | Investigation | InvestigationResult / 201 | Journal générique append-only, pas de deuxième tarif. | M |
| API-E35 | GET | `/api/v1/repair-cases/{repair_case}/quotes` | 13,14,17 | GR | GetQuote | — | Devis / 200 |  | M |
| API-E36 | POST | `/api/v1/repair-cases/{repair_case}/quotes` | 13 | GR | CreateQuoteDraft | BrouillonInput | Devis / 201 | Devis logique unique, diagnostic snapshot serveur. | M |
| API-E37 | PUT | `/api/v1/quote-versions/{version}/lines` | 13 | GR | UpdateQuoteDraft | BrouillonInput | Version / 200 | Remplacement complet des lignes du brouillon ; remise existante doit rester admissible. | M |
| API-E38 | POST | `/api/v1/quote-versions/{version}/submission` | 14 | GR | SubmitQuote | — | Version / 200 | Brouillon en vigueur ; fige contenu et échéance. | M |
| API-E39 | POST | `/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision` | 15,16 | C | DecideQuote | DecisionInput | DecisionResult / 201 | AcceptQuote/RejectQuote ; version soumise courante, avant échéance, propriétaire ; insuffisance stock = succès avec ATTENTE_PIECES. | M |
| API-E40 | POST | `/api/v1/quotes/{quote}/versions` | 17 | GR | ReviseQuote | RevisionInput | Version / 201 | Remplacement atomique D41 ; suspendre travaux concernés, libérer restant. | M |
| API-E41 | GET | `/api/v1/workshop-settings` | 18 | G | GetWorkshopSettings | — | Settings / 200 |  | M |
| API-E42 | PATCH | `/api/v1/workshop-settings/quote-validity` | 18 | G | SetQuoteValidity | ValiditeInput | Settings / 200 | Aucune modification historique ; durée réserve D44 ouverte. | M |
| API-E43 | PUT | `/api/v1/quote-versions/{version}/discount` | 19 | G | ApplyQuoteDiscount | RemiseInput | Version / 200 | Brouillon uniquement ; sinon créer nouvelle version. Hors diagnostic, plafond sous-total. | M |
| API-E44 | GET | `/api/v1/parts/catalog` | 20 | T | ListPartsForRequest | — | PieceLimitée[] / 200 | Projection minimale ; demandes seulement sur dossier affecté. | M |
| API-E45 | POST | `/api/v1/repair-cases/{repair_case}/part-requests` | 20 | T | RequestParts | DemandeInput | Demande / 201 | T affecté ; pas de sortie. | M |
| API-E46 | GET | `/api/v1/part-requests` | 21 | GS | ListPartRequests | — | Demande[] / 200 | Données logistiques nécessaires seulement. | M |
| API-E47 | GET | `/api/v1/stock-reservations` | 21 | GS | ListReservations | — | Reservation[] / 200 | Données logistiques seulement. | M |
| API-E48 | POST | `/api/v1/repair-cases/{repair_case}/stock-reservations` | 21 | GS | ReserveRemainingParts | ReserveInput | ReservationResult / 200 | Lot complet ou aucun ; résultat insuffisant normal, D44 revalidation. | M |
| API-E49 | POST | `/api/v1/stock-reservations/{reservation}/releases` | 22 | GS | ReleaseReservations | LiberationInput | Reservation / 200 | Restant non sorti, motif et état compatibles. | M |
| API-E50 | GET | `/api/v1/parts` | 23 | GS | ListParts | — | Piece[] / 200 | Stock et coûts réservés personnel habilité. | M |
| API-E51 | POST | `/api/v1/parts` | 23 | GS | CreatePart | PieceInput | Piece / 201 | Référence unique ; stock initial serveur zéro. | M |
| API-E52 | GET | `/api/v1/parts/{part}` | 23 | GS | GetPart | — | Piece / 200 |  | M |
| API-E53 | PATCH | `/api/v1/parts/{part}` | 23 | GS | UpdatePart | PiecePatch | Piece / 200 | Pas de mutation directe stock/CUMP/référence historique. | M |
| API-E93 | DELETE | `/api/v1/parts/{part}` | 23 | GS | DeleteUnusedPart | — | — / 204 | Gérant/gestionnaire stock actifs. CU-23 / FE-11 : uniquement référence sans historique ni dépendance (mouvements, réservations, demandes, lignes de devis, frais ou autres liens), stock physique et réservé nuls. Vérification et suppression atomiques, RESTRICT, aucune cascade ; refus 409 si garde non satisfaite. | M |
| API-E54 | POST | `/api/v1/stock-movements` | 24 | GS | RecordStockMovement | MouvementInput | Mouvement / 201 | TX12 ; coûts serveur, quantités, réserve, origine et dossier cohérents. | M |
| API-E55 | GET | `/api/v1/alerts/low-stock` | 25 | GS | ListLowStock | — | Piece[] / 200 | Seuil disponible candidat ; priorité S. | S |
| API-E56 | GET | `/api/v1/repair-cases/{repair_case}/interventions` | 26 | T | ListInterventions | — | Intervention[] / 200 | T affecté. | M |
| API-E57 | POST | `/api/v1/repair-cases/{repair_case}/interventions` | 26 | T | PlanIntervention | PlanInput | Intervention / 201 | Version acceptée et affectation unique ; ne démarre pas travaux. | M |
| API-E58 | POST | `/api/v1/interventions/{intervention}/start` | 26 | T | StartIntervention | — | Intervention / 200 | T affecté ; PLANIFIEE ; accord/réserve valides. | M |
| API-E59 | POST | `/api/v1/interventions/{intervention}/suspension` | 26 | T | SuspendIntervention | Motif | Intervention / 200 | T affecté ; EN_COURS ; trace. | M |
| API-E60 | POST | `/api/v1/interventions/{intervention}/resume` | 26 | T | ResumeIntervention | — | Intervention / 200 | T affecté ; SUSPENDUE admissible ; mêmes autorisation et affectation. | M |
| API-E61 | POST | `/api/v1/interventions/{intervention}/completion` | 26 | T | CompleteIntervention | InterventionFin | Intervention / 200 | T affecté ; Non terminale selon DET-06 ; résultat technique séparé. | M |
| API-E62 | POST | `/api/v1/interventions/{intervention}/tests` | 27 | T | RecordTechnicalTest | TestInput | Test / 201 | Catalogue requis ouvert ; résultat test ≠ issue dossier. | M |
| API-E63 | POST | `/api/v1/repair-cases/{repair_case}/technical-outcome` | 27 | T | DetermineTechnicalOutcome | IssueInput | Dossier / 200 | Succès après validation tests requis ; état admissible. | M |
| API-E64 | POST | `/api/v1/repair-cases/{repair_case}/actual-expenses` | 28 | GR | RecordActualExpense | FraisInput | Frais / 201 | D27/D30/D38 : coût et taux calculés/contrôlés, justificatifs, pas de doublon. | M |
| API-E65 | GET | `/api/v1/repair-cases/{repair_case}/actual-expenses` | 28 | GR | ListActualExpenses | — | Frais[] / 200 | Lecture GR. | M |
| API-E66 | POST | `/api/v1/repair-cases/{repair_case}/finish-without-repair` | 29 | GR | FinishWithoutRepair | Motif | Dossier / 200 | D40 ; avant premier début ; distinct de CU42 et CU33. | M |
| API-E67 | POST | `/api/v1/repair-cases/{repair_case}/financial-situation` | 29 | GR | FinalizeAmount | — | Finance / 201 | Issue connue, plafond D27, D36 ; zéro admis, aucune entrée montant. | M |
| API-E68 | POST | `/api/v1/financial-situations/{financial_situation}/amount-rectifications` | 29 | G | RectifyAmount | RectificationInput | Rectification / 201 | D43 avant tout paiement historique et restitution/clôture ; recalcul même situation. | M |
| API-E69 | POST | `/api/v1/financial-situations/{financial_situation}/payments` | 30 | GR | RecordCashPayment | PaiementInput | Paiement / 201 | Espèces exactes >0, reçu unique ; aucun retry aveugle. | M |
| API-E70 | POST | `/api/v1/payments/{payment}/correction` | 31 | G | CorrectPayment | CorrectionInput | Correction / 201 | Annulation fictive vs remboursement intégral ; dette explicite ; original préservé. | M |
| API-E71 | GET | `/api/v1/repair-cases/{repair_case}/financial-history` | 32 | GR | GetFinancialHistory | — | FinanceHistorique / 200 | Correction distincte rectification ; aucune preuve privée brute. | M |
| API-E72 | POST | `/api/v1/repair-cases/{repair_case}/return` | 33 | GR | ReturnDevice | RestitutionInput | Restitution / 201 | Issue connue, solde nul, tests si succès, libération et clôture atomiques ; geste réel. | M |
| API-E73 | GET | `/api/v1/portal/repair-cases` | 34 | C | ListOwnCases | — | DossierClient[] / 200 | Compte vérifié, propriétaire seulement. | M |
| API-E74 | GET | `/api/v1/portal/repair-cases/{repair_case}` | 34 | C | GetClientPortal | — | PortailDetail / 200 | Aucun brouillon ni données de coût/tech privé. | M |
| API-E75 | GET | `/api/v1/portal/repair-cases/{repair_case}/quotes` | 34,35 | C | ListOwnSubmittedVersions | — | Version[] / 200 | Versions effectivement soumises, propriétaire ; historique immuable. | M |
| API-E76 | GET | `/api/v1/quote-versions/{version}/document` | 35 | DOC | GetPrintableQuote | — | HTML / 200 | G/R ou C propriétaire vérifié ; autres droits fins ouverts et refus par défaut ; soumis uniquement. | M |
| API-E77 | GET | `/api/v1/payments/{payment}/receipt` | 35 | DOC | GetReceipt | — | HTML / 200 | G/R ou C propriétaire vérifié ; reçu corrigé marqué comme tel. | M |
| API-E78 | GET | `/api/v1/dashboard` | 36 | G | GetDashboard | — | Dashboard / 200 | KPI candidats ; périodes/population O12 ouvertes. | M |
| API-E79 | GET | `/api/v1/repair-cases/{repair_case}/status-history` | 38 | GR | GetCaseHistory | — | HistoriqueStatut[] / 200 | Droits fins T ouverts ; GR minimum. | S |
| API-E80 | GET | `/api/v1/stock-movements` | 38 | GS | GetStockHistory | — | Mouvement[] / 200 | Historique stock seul. | S |
| API-E81 | GET | `/api/v1/exports/repair-cases` | 40 | G | ExportAuthorizedData | — | CSV / 200 | Facultatif, périmètre G ; limites et format CSV facultatif, aucune exportation privée brute. | C |
| API-E82 | POST | `/api/v1/repair-cases/{repair_case}/abandonment-reports` | 41 | GR | SignalAbandon | Motif | Abandon / 201 | G/R signalent selon matrice ; pas de clôture automatique. | S |
| API-E83 | POST | `/api/v1/repair-cases/{repair_case}/pending-abandonment/decision` | 41 | G | DecideAbandon | AbandonDecision | Abandon / 200 | Cible logique signalement courant unique à vérifier ; ambiguïté = conflit, pas de sélection BIGINT. | S |
| API-E84 | POST | `/api/v1/repair-cases/{repair_case}/cancellation` | 42 | GR | CancelRepairCase | Motif | Annulation / 201 | G/R avant début, G seul après ; jamais après succès/clôture. | M |
| API-E85 | DELETE | `/api/v1/clients/{client}` | 05 | GR | DeleteUnlinkedClient | — | — / 204 | CU05 : uniquement fiche sans compte lié, sans historique et sans dépendance ; refus atomique sinon. Aucune cascade. | M |
| API-E86 | GET | `/api/v1/assignable-technicians` | 09 | GR | ListAssignableTechnicians | — | TechnicienRef[] / 200 | Techniciens actifs ; disponible signifie admissible à affectation, pas disponibilité horaire. | M |
| API-E87 | GET | `/api/v1/quotes/{quote}/versions` | 13,17,35 | GR | ListQuoteVersions | — | Version[] / 200 | Historique personnel autorisé, brouillon courant compris. | M |
| API-E88 | GET | `/api/v1/quote-versions/{version}` | 13,17,35 | GR | GetQuoteVersion | — | Version / 200 | Version historique ou brouillon, personnel autorisé seulement. | M |
| API-E89 | GET | `/api/v1/portal/profile` | 34 | C | GetOwnProfile | — | ProfilClient / 200 | Fiche propre uniquement. | M |
| API-E90 | GET | `/api/v1/portal/devices` | 34 | C | ListOwnDevices | — | AppareilClient[] / 200 | Appareils propres uniquement. | M |
| API-E91 | GET | `/api/v1/portal/repair-cases/{repair_case}/payments` | 34,35 | C | ListOwnPayments | — | PaiementClient[] / 200 | Paiements historiques propres ; invalidation explicite, aucun coût ou preuve interne. | M |
| API-E92 | GET | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | 34,11 | C | GetOwnDiagnosticConsent | — | Accord / 200 | Accord propre s’il existe, 404 sinon. | M |

## Légende
| Code | Périmètre |
| --- | --- |
| PUBLIC | Visiteur (CSRF anonyme) |
| AUTH | Compte actif authentifié (C non vérifié limité) |
| C_NV | Client actif authentifié, parcours vérification |
| G | Gérant actif |
| GR | Gérant/réceptionniste actifs |
| GRT | Gérant/réceptionniste ou technicien affecté |
| C | Client actif vérifié propriétaire |
| T | Technicien actif affecté (catalogue minimal si hors dossier) |
| GS | Gérant/gestionnaire stock actifs |
| DOC | G/R ou client actif vérifié propriétaire ; autres droits ouverts |

CU39 : notification différée facultative, pas de route publique de déclenchement ; NotifyAuthorizedRecipient après commit. CU21/22 relance automatique via workflow/job interne, pas de compte HTTP système. CU17 création de version et CU19 remise sur brouillon, puis soumission et accord distincts. Les points ouverts sont listés dans 06-arbitrages.md.

## Correspondance de nomenclature (API-02)

Les anciens chemins sont retirés du contrat, sans alias de compatibilité ni redirection.

| Brouillon français | v0.16 anglais |
| --- | --- |
| `/api/v1/auth/inscriptions` | `/api/v1/auth/registrations` |
| `/api/v1/auth/verification-email` | `/api/v1/auth/email-verification` |
| `/api/v1/auth/verification-email/renvoi` | `/api/v1/auth/email-verification/resend` |
| `/api/v1/utilisateurs` | `/api/v1/users` |
| `/api/v1/utilisateurs/{utilisateur}` | `/api/v1/users/{user}` |
| `/api/v1/utilisateurs/{utilisateur}/activite` | `/api/v1/users/{user}/activity` |
| `/api/v1/categories-appareil` | `/api/v1/device-categories` |
| `/api/v1/appareils` | `/api/v1/devices` |
| `/api/v1/appareils/{appareil}` | `/api/v1/devices/{device}` |
| `/api/v1/dossiers` | `/api/v1/repair-cases` |
| `/api/v1/dossiers/{dossier}` | `/api/v1/repair-cases/{repair_case}` |
| `/api/v1/dossiers/{dossier}/affectation` | `/api/v1/repair-cases/{repair_case}/assignment` |
| `/api/v1/categories-appareil/{categorie}/tarif-diagnostic` | `/api/v1/device-categories/{category}/diagnostic-tariff` |
| `/api/v1/dossiers/{dossier}/conditions-diagnostic` | `/api/v1/repair-cases/{repair_case}/diagnostic-terms` |
| `/api/v1/portail/dossiers/{dossier}/conditions-diagnostic` | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-terms` |
| `/api/v1/portail/dossiers/{dossier}/accord-diagnostic` | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` |
| `/api/v1/dossiers/{dossier}/diagnostic` | `/api/v1/repair-cases/{repair_case}/diagnostic` |
| `/api/v1/diagnostics/{diagnostic}/conclusion` | `/api/v1/diagnostics/{diagnostic}/completion` |
| `/api/v1/dossiers/{dossier}/devis` | `/api/v1/repair-cases/{repair_case}/quotes` |
| `/api/v1/versions-devis/{version}/lignes` | `/api/v1/quote-versions/{version}/lines` |
| `/api/v1/versions-devis/{version}/soumission` | `/api/v1/quote-versions/{version}/submission` |
| `/api/v1/portail/dossiers/{dossier}/versions-devis/{version}/decision` | `/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision` |
| `/api/v1/devis/{devis}/versions` | `/api/v1/quotes/{quote}/versions` |
| `/api/v1/parametres-atelier` | `/api/v1/workshop-settings` |
| `/api/v1/parametres-atelier/validite-devis` | `/api/v1/workshop-settings/quote-validity` |
| `/api/v1/versions-devis/{version}/remise` | `/api/v1/quote-versions/{version}/discount` |
| `/api/v1/pieces/catalogue` | `/api/v1/parts/catalog` |
| `/api/v1/dossiers/{dossier}/demandes-piece` | `/api/v1/repair-cases/{repair_case}/part-requests` |
| `/api/v1/demandes-piece` | `/api/v1/part-requests` |
| `/api/v1/reservations-stock` | `/api/v1/stock-reservations` |
| `/api/v1/dossiers/{dossier}/reservations-stock` | `/api/v1/repair-cases/{repair_case}/stock-reservations` |
| `/api/v1/reservations-stock/{reservation}/liberations` | `/api/v1/stock-reservations/{reservation}/releases` |
| `/api/v1/pieces` | `/api/v1/parts` |
| `/api/v1/pieces/{piece}` | `/api/v1/parts/{part}` |
| `/api/v1/mouvements-stock` | `/api/v1/stock-movements` |
| `/api/v1/alertes/stock-faible` | `/api/v1/alerts/low-stock` |
| `/api/v1/dossiers/{dossier}/interventions` | `/api/v1/repair-cases/{repair_case}/interventions` |
| `/api/v1/interventions/{intervention}/demarrage` | `/api/v1/interventions/{intervention}/start` |
| `/api/v1/interventions/{intervention}/reprise` | `/api/v1/interventions/{intervention}/resume` |
| `/api/v1/interventions/{intervention}/terminaison` | `/api/v1/interventions/{intervention}/completion` |
| `/api/v1/dossiers/{dossier}/resultat-technique` | `/api/v1/repair-cases/{repair_case}/technical-outcome` |
| `/api/v1/dossiers/{dossier}/frais-reels` | `/api/v1/repair-cases/{repair_case}/actual-expenses` |
| `/api/v1/dossiers/{dossier}/fin-sans-travaux` | `/api/v1/repair-cases/{repair_case}/finish-without-repair` |
| `/api/v1/dossiers/{dossier}/situation-financiere` | `/api/v1/repair-cases/{repair_case}/financial-situation` |
| `/api/v1/situations-financieres/{situation}/rectifications` | `/api/v1/financial-situations/{financial_situation}/amount-rectifications` |
| `/api/v1/situations-financieres/{situation}/paiements` | `/api/v1/financial-situations/{financial_situation}/payments` |
| `/api/v1/paiements/{paiement}/correction` | `/api/v1/payments/{payment}/correction` |
| `/api/v1/dossiers/{dossier}/historique-financier` | `/api/v1/repair-cases/{repair_case}/financial-history` |
| `/api/v1/dossiers/{dossier}/restitution` | `/api/v1/repair-cases/{repair_case}/return` |
| `/api/v1/portail/dossiers` | `/api/v1/portal/repair-cases` |
| `/api/v1/portail/dossiers/{dossier}` | `/api/v1/portal/repair-cases/{repair_case}` |
| `/api/v1/portail/dossiers/{dossier}/devis` | `/api/v1/portal/repair-cases/{repair_case}/quotes` |
| `/api/v1/versions-devis/{version}/document` | `/api/v1/quote-versions/{version}/document` |
| `/api/v1/paiements/{paiement}/recu` | `/api/v1/payments/{payment}/receipt` |
| `/api/v1/tableau-de-bord` | `/api/v1/dashboard` |
| `/api/v1/dossiers/{dossier}/historique-statut` | `/api/v1/repair-cases/{repair_case}/status-history` |
| `/api/v1/exports/dossiers` | `/api/v1/exports/repair-cases` |
| `/api/v1/dossiers/{dossier}/abandons` | `/api/v1/repair-cases/{repair_case}/abandonment-reports` |
| `/api/v1/dossiers/{dossier}/abandon-en-attente/decision` | `/api/v1/repair-cases/{repair_case}/pending-abandonment/decision` |
| `/api/v1/dossiers/{dossier}/annulation` | `/api/v1/repair-cases/{repair_case}/cancellation` |
| `/api/v1/techniciens-disponibles` | `/api/v1/assignable-technicians` |
| `/api/v1/versions-devis/{version}` | `/api/v1/quote-versions/{version}` |
| `/api/v1/portail/profil` | `/api/v1/portal/profile` |
| `/api/v1/portail/appareils` | `/api/v1/portal/devices` |
| `/api/v1/portail/dossiers/{dossier}/paiements` | `/api/v1/portal/repair-cases/{repair_case}/payments` |



---

## Original file: `docs/04-architecture/api-design/02-conventions-contrats.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/02-conventions-contrats.md)

# Conventions et contrats — v0.17

## Transport et routes
API-02 : chemins anglais kebab-case ; variables de chemin anglaises snake_case ; clés JSON et paramètres de requête snake_case du vocabulaire métier v0.15 (français), sans traduction des 17 enums. Les operationId et API-E restent stables.
Même origine Apache, HTTPS production ; `/api/v1` métier, `/sanctum/csrf-cookie`, POST `/login` et POST `/logout` infrastructure. GET `/login` SPA distinct par méthode ; routes inconnues API/auth ne tombent jamais dans index.html. `Accept: application/json` ; `Content-Type: application/json` seulement si corps. Sanctum cookie de session, XSRF-TOKEN puis X-XSRF-TOKEN pour écritures, pas de JWT/localStorage. Nom cookie, durée, SameSite, Secure, rotation, révocation, lien/renvoi et limitation en 4.7. Page SPA de vérification reçoit un jeton opaque candidat puis POST authentifié ; aucune mutation sur GET. Ne jamais journaliser jeton. 

## JSON et identifiants
Relecture du MPD : **19** tables portent public_id : utilisateurs, clients, categories_appareil, appareils, dossiers_reparation, accords_diagnostic, diagnostics, devis, versions_devis, interventions, pieces, demandes_piece, reservations_stock, mouvements_stock, frais_reels, situations_financieres, paiements, corrections_paiement, rectifications_montant. `id` et références `*_id` sont ULID publics (canonique 26 caractères, premier 0–7) ; BIGINT interne et colonnes générées jamais sérialisés. Les 12 autres tables sont adressées par parent/singleton ou collections append-only (tarif via catégorie, affectation/annulation/restitution via dossier, décision via version, lignes via brouillon complet, test via intervention, événement de journal sans accès générique). Abandon en attente : identifier par dossier, vérifier unicité opérationnelle ; si ambiguïté bloquer, aucun nouvel invariant validé. Aucune modification de schéma imposée. Références imprimées distinctes de l’identifiant.

`{ "data": ... }` succès ; listes paginées `{ "data": [], "meta": { "page":1, "per_page":20, "total":0, "last_page":1 } }`. 204 sans corps ; 202 accepté sans garantie livraison ; 201 enregistrement nouveau, Location lorsque URI canonique disponible. Dates `YYYY-MM-DDTHH:mm:ss.ffffffZ`. Chaînes décimales exactes `"550.00"`, `"113.809524"` (point, pas de séparateur milliers, pas de notation exponentielle). Quantités entières positives sauf compteurs zéro. Aucun `float` dans calcul ni JS comme autorité. D38-B arrondi serveur par poste puis somme, coût à six décimales. Ne jamais soumettre total, auteur, rôle client, date serveur, CUMP de sortie, solde ou état arbitraire. Corps strict, clés inconnues refusées. Null = absence explicitement autorisée, omission PATCH = inchangé ; pas de PATCH vide (garde). Représentation des preuves et durée/taux à arrêter 4.7, références opaques non équivalentes à autorisation. Les limites de transport des textes sont candidates, pas limites métier validées.

## Pagination/filtres
Offset page/per_page (20 par défaut, max 100 validés). Ordre stable et tie-break interne, aucun id interne retourné. /repair-cases : q (référence dossier/appareil, recherche nom client réservée G/R si décidée), avancement, resultat, technicien_id (G/R ; T limité à soi), sort = -recu_le/recu_le/reference/-reference ; défaut -recu_le. URL React porte q, filtres et page ; changement filtre remet page 1. Filtrer après périmètre Policy et avant count/page. Liste hors page vide avec total et last_page ≥1. Les autres collections utilisent sort asc/desc sur champ fixe (utilisateurs/clients nom, pièces référence, chronologies date, versions numero, appareils designation ; tie-break interne). Filtres non reconnus refusés (422). Les dates/périodes KPI et export limites O12 restent ouvertes. Les index et EXPLAIN en 4.9 ; pas de filtre généralisé arbitraire. 

## Autorisation et projection
Tous comptes actifs ; client non vérifié limité à session/vérification. Propriétaire contrôlé sur chaque parent/enfant ; technicien affecté, stock limité aux données logistiques, G/R finance. Le rôle ne suffit pas : revalidation transactionnelle. Hors périmètre confidentiel 404, rôle incompatible 403, pas de contournement G. Aucun retour brut Eloquent ou preuve JSON brute, pas de hash, secrets, coût interne dans portail, brouillon non soumis, données autres clients. Les droits fins de lecture ouverts ne sont pas étendus. `FinanceClient` sans situation = NON_FINALISE et montants null ; zéro finalisé = NON_FACTURABLE et chaînes 0.00. 

## Documents et opérations différées
HTML imprimable même origine pour devis soumis et reçus ; marquer historique/remplacé/corrigé ; pas de TVA automatique. HTML échappé et accès contrôlé ; `Cache-Control: no-store` candidat pour données privées. PDF non imposé. Export CSV facultatif G, compatible Excel (alternative XLSX à arbitrer selon CU40), neutralisation formules, taille/format à définir. Notifications facultatives CU39 internes après commit, email de vérification obligatoire distinct. D44 scheduler/job interne, pas de route système publique. Aucun POST de mouvement, paiement, remboursement ou restitution rejoué automatiquement ; en conflit ou résultat réseau incertain, lire état, rapprochement manuel selon 4.8. Idempotency-Key et If-Match étudiés en 4.8, non imposés dans OpenAPI.

Références : [Sanctum 13](https://laravel.com/docs/13.x/sanctum), [OpenAPI 3.1.2](https://spec.openapis.org/oas/3.1.2.html), [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).

## Complément FE-11
API-E93 DELETE /api/v1/parts/{part} : ULID, session et CSRF, aucun corps ; G/S actifs ; 204 sans corps uniquement si aucun historique ni dépendance et physique/réservé nuls. 409 sinon ; 403 rôle incompatible, 404 absent/confidentiel. Vérification atomique + RESTRICT, aucun effacement en cascade. Aucun replay automatique ; relecture après succès, conflit ou résultat réseau incertain.



---

## Original file: `docs/04-architecture/api-design/03-erreurs.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/03-erreurs.md)

# Erreurs — API-05 validée

`application/problem+json` RFC 9457 : type (URI stable relative `/problems/<code>`), title, status, detail, extensions code, request_id, errors (validation), instance facultative. HTTP et status concordants. Messages localisables, code stable pour Redux ; aucune donnée personnelle, SQL, trace ni détail d’une ressource hors périmètre. 419 convention Laravel non standard, adaptation JSON retenue ; 409 métier, 422 forme. Une insuffisance lors de la tentative complète de réservation est un résultat normal 200/201 avec ATTENTE_PIECES, jamais une erreur annulant l’accord. Une panne avant commit est un échec technique ; résultat réseau incertain ≠ preuve de rollback.

| HTTP | Code | Signification |
| --- | --- | --- |
| 400 | MALFORMED_JSON | Syntaxe illisible |
| 401 | UNAUTHENTICATED | Session absente/expirée |
| 401 | INVALID_CREDENTIALS | Réponse uniforme pour mauvais identifiants/compte inactif à la connexion |
| 403 | FORBIDDEN | Rôle incompatible |
| 403 | EMAIL_NOT_VERIFIED | Compte client non vérifié |
| 403 | ACCOUNT_INACTIVE | Compte désactivé (session existante) |
| 404 | RESOURCE_NOT_FOUND | Ressource absente ou confidentielle hors périmètre |
| 409 | ACTIVE_DOSSIER_EXISTS | RG08 |
| 409 | TECHNICIAN_ALREADY_ASSIGNED | D33 |
| 409 | DIAGNOSTIC_ALREADY_EXISTS | D32 |
| 409 | CONSENT_CONTEXT_CHANGED | Tarif/conditions présentés changés |
| 409 | QUOTE_IMMUTABLE | Version soumise D41 |
| 409 | QUOTE_NOT_CURRENT | Version remplacée |
| 409 | QUOTE_EXPIRED | Échéance atteinte |
| 409 | QUOTE_ALREADY_DECIDED | Décision existante |
| 409 | TRANSITION_NOT_ALLOWED | État incompatible |
| 409 | RESERVATION_INVALID | Réserve non valide, D44 |
| 409 | STOCK_INVARIANT_VIOLATION | Sortie/ajustement impossible |
| 409 | PART_DELETE_FORBIDDEN | API-E93 : historique, dépendance ou compteurs non nuls ; message sans détail confidentiel |
| 409 | EXPENSE_NOT_ADMISSIBLE | Frais sans autorisation/justification ou doublon |
| 409 | ACCEPTED_CAP_EXCEEDED | D27, dépassement bloque |
| 409 | REQUIRED_TESTS_NOT_PASSED | D44 |
| 409 | AMOUNT_NOT_FINALIZABLE | Issue inconnue/absence garde |
| 409 | PAYMENT_AMOUNT_MISMATCH | Somme ≠ dette exacte |
| 409 | PAYMENT_ALREADY_VALID | Paiement valide existe |
| 409 | CORRECTION_ALREADY_EXISTS | Correction unique |
| 409 | RECTIFICATION_FORBIDDEN | Paiement historique/restitution/clôture D43 |
| 409 | BALANCE_NOT_ZERO | Restitution bloquée |
| 409 | CONCURRENT_MODIFICATION | Conflit concurrent |
| 419 | CSRF_TOKEN_MISMATCH | Convention Laravel non standard |
| 422 | VALIDATION_FAILED | Champs invalides ; errors par champ |
| 422 | AMOUNT_OUT_OF_RANGE | Capacité DECIMAL ou format |
| 429 | RATE_LIMITED | Retry-After lorsque connu |
| 500 | INTERNAL_ERROR | Aucune donnée privée ou stack trace |
| 503 | SERVICE_UNAVAILABLE | Indisponibilité ; pas de retry aveugle sur geste réel |

Les conflits d’unicité email/référence peuvent être 409 `DUPLICATE_REFERENCE` ou `DUPLICATE_EMAIL` (proposition ; ne pas divulguer existence du compte dans parcours publics au-delà du besoin métier). 405 méthode non admise, 415 type de contenu non admis : réponses Problem Details gérées globalement, pas répétées dans chaque opération.



---

## Original file: `docs/04-architecture/api-design/04-traceabilite.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/04-traceabilite.md)

# Matrice CU → API → backend → TX → EF → tests

Source : [catalogue backend v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355/docs/04-architecture/backend-design/02-catalogue-actions-workflows.md). EF-02 et CA correspondants transversaux ; les liens sont des contributions, aucun test exécuté. CU39 couvert par mécanisme interne, non endpoint.

| CU | Module | Opération backend | Endpoints | TX | EF | Tests | Priorité |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CU-01 | Identity | Authenticate / EndSession | API-E01, API-E02, API-E03, API-E04 | — | EF-01 | T09,T10 | M |
| CU-02 | Identity/Reception | RegisterClient | API-E05 | TX01 | EF-31 | T60 | M |
| CU-03 | Identity | VerifyEmail | API-E06, API-E07 | TX02 | EF-31 | T46,T60 | M |
| CU-04 | Identity | CreateInternalAccount / SetAccountActivity | API-E08, API-E09, API-E10, API-E11, API-E12 | TX02-A | EF-03 | T86 | M |
| CU-05 | Reception | ManageClient | API-E13, API-E14, API-E15, API-E16, API-E85 | — | EF-04 | T60 | M |
| CU-06 | Reception | ManageDevice | API-E17, API-E18, API-E19, API-E20, API-E21 | — | EF-05 | T11,T60 | M |
| CU-07 | Dossiers | OpenRepairCase | API-E23 | TX03 | EF-06 | T11,T60,T80 | M |
| CU-08 | Dossiers | ListRepairCases / GetRepairCase | API-E22, API-E24 | lecture | EF-06/08 | T47 | M |
| CU-09 | Dossiers | AssignTechnician | API-E25, API-E86 | TX04 | EF-07 | T75,T76,T85 | M |
| CU-10 | Diagnostic | SetDiagnosticTariff | API-E17, API-E26, API-E27 | — | EF-36 | T70 | M |
| CU-11 | Diagnostic | AcceptDiagnosticTerms / ReadDiagnosticTerms | API-E28, API-E29, API-E30, API-E92 | TX05 | EF-32/37 | T61,T70 | M |
| CU-12 | Diagnostic | StartDiagnostic / CompleteDiagnostic / AppendInvestigation | API-E31, API-E32, API-E33, API-E34 | TX06 | EF-09/15/32 | T74,T85 | M |
| CU-13 | Quotes | CreateQuoteDraft | API-E35, API-E36, API-E37, API-E87, API-E88 | TX07 | EF-10/32 | T12,T77 | M |
| CU-14 | Quotes | SubmitQuote | API-E35, API-E38 | TX08 | EF-11/15/41 | T44,T89 | M |
| CU-15 | Quotes/Stock | AcceptQuote | API-E39 | TX09 | EF-12/15/38/41 | T50,T91 | M |
| CU-16 | Quotes | RejectQuote | API-E39 | TX09 | EF-12/15 | T77,T91 | M |
| CU-17 | Quotes/Stock/Interventions | ReviseQuote | API-E35, API-E40, API-E87, API-E88 | TX10 | EF-13/15/39 | T49,T90 | M |
| CU-18 | Settings | SetQuoteValidity | API-E41, API-E42 | — | EF-41 | T44 | M |
| CU-19 | Quotes | ApplyQuoteDiscount | API-E43 | TX07/TX10 | EF-42 | T45,T89 | M |
| CU-20 | Stock | RequestParts | API-E44, API-E45 | — | EF-19 | T27,T78 | M |
| CU-21 | Stock | ReserveRemainingParts / RetryReservations | API-E46, API-E47, API-E48 | TX11 | EF-19/38 | T29,T50,T98 | M |
| CU-22 | Stock | ReleaseReservations | API-E49 | TX12 ou parent | EF-39 | T49,T57 | M |
| CU-23 | Stock | ManagePart | API-E50, API-E51, API-E52, API-E53, API-E93 | — | EF-17 | À spécifier (FET-11 UI) | M |
| CU-24 | Stock | ReceiveParts / IssueParts / ReturnParts / RecordLoss / AdjustStock | API-E54 | TX12 | EF-18/40/46 | T13,T32,T43,T51,T53,T66,T67 | M |
| CU-25 | Stock/Reporting | ListLowStock | API-E55 | lecture | EF-20 | T18 | S |
| CU-26 | Interventions | Plan / Start / Suspend / Resume / CompleteIntervention | API-E56, API-E57, API-E58, API-E59, API-E60, API-E61 | TX13/TX14 | EF-14/15/46 | T69,T78,T79,T92,T97 | M |
| CU-27 | Interventions | RecordTechnicalTest / DetermineTechnicalOutcome | API-E62, API-E63 | TX15 | EF-15/16 | T08,T99 | M |
| CU-28 | Finance | RecordActualExpense | API-E64, API-E65 | — | EF-33 | T55,T62,T63,T71 | M |
| CU-29 | Finance/Dossiers | FinishWithoutRepair / FinalizeAmount / RectifyAmount | API-E66, API-E67, API-E68 | TX16-F/TX16/TX16-R | EF-34/15/35/43 | T72,T73,T80,T81,T87,T88,T93,T94,T95,T96 | M |
| CU-30 | Finance | RecordCashPayment | API-E69 | TX17 | EF-21 | T30,T54,T95 | M |
| CU-31 | Finance | CorrectPayment / RecordFullRefund | API-E70 | TX18 | EF-22/43 | T54,T64,T65 | M |
| CU-32 | Finance | GetFinancialHistory | API-E71 | lecture | EF-43 | T64,T65 | M |
| CU-33 | Dossiers/Finance | ReturnDevice | API-E72 | TX22 | EF-15/23/35/39 | T65,T81,T95,T99 | M |
| CU-34 | ReadModels | GetClientPortal | API-E73, API-E74, API-E75, API-E89, API-E90, API-E91, API-E92 | lecture | EF-24 | T47,T60 | M |
| CU-35 | Documents | GetPrintableQuote / GetReceipt | API-E75, API-E76, API-E77, API-E87, API-E88, API-E91 | lecture | EF-28 | T48,T64 | M |
| CU-36 | Reporting | GetDashboard | API-E78 | lecture | EF-25 | T18 | M |
| CU-37 | Reporting | SearchRepairCases | API-E22 | lecture | EF-26 | T14,T47 | M |
| CU-38 | Reporting | GetHistory | API-E79, API-E80 | lecture | EF-27 | T47 | S |
| CU-39 | Notifications | NotifyAuthorizedRecipient | Interne : événement/job | après commit | EF-29 | — | C |
| CU-40 | Export | ExportAuthorizedData | API-E81 | lecture/job optionnel | EF-30 | — | C |
| CU-41 | Dossiers/Stock | SignalAbandon / DecideAbandon | API-E82, API-E83 | TX20/TX21 | EF-44/39 | T52,T68 | S |
| CU-42 | Dossiers/Stock/Interventions | CancelRepairCase | API-E84 | TX19 | EF-15/34/35/39/45 | T57,T58,T59,T69,T82,T83 | M |

## Matrice permissions par opération
| ID | G | R | T | S | C | Public | Garde |
| --- | --- | --- | --- | --- | --- | --- | --- |
| API-E01 | — | — | — | — | — | ✓ | Route infrastructure AT-12, pas un CU autonome. |
| API-E02 | — | — | — | — | — | ✓ | Compte actif ; non vérifié limité au parcours de vérification. |
| API-E03 | ✓ | ✓ | ✓ | ✓ | ✓ | — | Invalider session ; même compte non vérifié. |
| API-E04 | ✓ | ✓ | ✓ | ✓ | ✓ | — | Session active, aucune permission métier supplémentaire. |
| API-E05 | — | — | — | — | — | ✓ | CLIENT imposé ; nouvelle fiche, aucun rattachement. |
| API-E06 | — | — | — | — | ✓ | — | Compte actif, jeton lié, authentique, temporaire ; format 4.7. |
| API-E07 | — | — | — | — | ✓ | — | Renvoi candidat, politique 4.7 ; acceptation du traitement ne garantit pas livraison. |
| API-E08 | ✓ | — | — | — | — | — | G seul ; données minimales. |
| API-E09 | ✓ | — | — | — | — | — | Rôle interne unique, email unique. |
| API-E10 | ✓ | — | — | — | — | — |  |
| API-E11 | ✓ | — | — | — | — | — | Nom/prénom seuls ; changement email/rôle ouvert ; compte interne uniquement. |
| API-E12 | ✓ | — | — | — | — | — | D39 ; révocation et dernier gérant 4.7. |
| API-E13 | ✓ | ✓ | — | — | — | — | Pas de liaison historique. |
| API-E14 | ✓ | ✓ | — | — | — | — | Fiche administrative sans compte, ne permet pas ouverture dossier sans propriétaire vérifié ; aucun rattachement. |
| API-E15 | ✓ | ✓ | — | — | — | — |  |
| API-E16 | ✓ | ✓ | — | — | — | — | Coordonnées de fiche, jamais modification du compte associé ni rattachement. |
| API-E17 | ✓ | ✓ | — | — | — | — | Lecture de référence pour réception/tarifs. |
| API-E18 | ✓ | ✓ | — | — | — | — | Périmètre autorisé. |
| API-E19 | ✓ | ✓ | — | — | — | — | Client existant, propriété vérifiée à ouverture dossier. |
| API-E20 | ✓ | ✓ | — | — | — | — |  |
| API-E21 | ✓ | ✓ | — | — | — | — | Pas de transfert propriétaire ; garde historique catégorie ouverte. |
| API-E22 | ✓ | ✓ | ✓ | — | — | — | T uniquement affectés ; filtres avant pagination. |
| API-E23 | ✓ | ✓ | — | — | — | — | D25/RG08 ; un actif/appareil, compte actif vérifié. |
| API-E24 | ✓ | ✓ | ✓ | — | — | — | T affecté ; projection minimale sans finance. |
| API-E25 | ✓ | ✓ | — | — | — | — | Technicien actif, affectation unique D33. |
| API-E26 | ✓ | — | — | — | — | — |  |
| API-E27 | ✓ | — | — | — | — | — | Montant positif ; snapshots inchangés. |
| API-E28 | ✓ | ✓ | — | — | — | — | Communication uniquement. |
| API-E29 | — | — | — | — | ✓ | — | Propriétaire vérifié. |
| API-E30 | — | — | — | — | ✓ | — | D26, recontrôler montant/conditions présentés ; auteur serveur. |
| API-E31 | — | — | ✓ | — | — | — | Affecté ; droits lecture personnel autres ouverts. |
| API-E32 | — | — | ✓ | — | — | — | Accord préalable, diagnostic unique. |
| API-E33 | — | — | ✓ | — | — | — | Affecté, constats historiques préservés. |
| API-E34 | — | — | ✓ | — | — | — | Journal générique append-only, pas de deuxième tarif. |
| API-E35 | ✓ | ✓ | — | — | — | — |  |
| API-E36 | ✓ | ✓ | — | — | — | — | Devis logique unique, diagnostic snapshot serveur. |
| API-E37 | ✓ | ✓ | — | — | — | — | Remplacement complet des lignes du brouillon ; remise existante doit rester admissible. |
| API-E38 | ✓ | ✓ | — | — | — | — | Brouillon en vigueur ; fige contenu et échéance. |
| API-E39 | — | — | — | — | ✓ | — | AcceptQuote/RejectQuote ; version soumise courante, avant échéance, propriétaire ; insuffisance stock = succès avec ATTENTE_PIECES. |
| API-E40 | ✓ | ✓ | — | — | — | — | Remplacement atomique D41 ; suspendre travaux concernés, libérer restant. |
| API-E41 | ✓ | — | — | — | — | — |  |
| API-E42 | ✓ | — | — | — | — | — | Aucune modification historique ; durée réserve D44 ouverte. |
| API-E43 | ✓ | — | — | — | — | — | Brouillon uniquement ; sinon créer nouvelle version. Hors diagnostic, plafond sous-total. |
| API-E44 | — | — | ✓ | — | — | — | Projection minimale ; demandes seulement sur dossier affecté. |
| API-E45 | — | — | ✓ | — | — | — | T affecté ; pas de sortie. |
| API-E46 | ✓ | — | — | ✓ | — | — | Données logistiques nécessaires seulement. |
| API-E47 | ✓ | — | — | ✓ | — | — | Données logistiques seulement. |
| API-E48 | ✓ | — | — | ✓ | — | — | Lot complet ou aucun ; résultat insuffisant normal, D44 revalidation. |
| API-E49 | ✓ | — | — | ✓ | — | — | Restant non sorti, motif et état compatibles. |
| API-E50 | ✓ | — | — | ✓ | — | — | Stock et coûts réservés personnel habilité. |
| API-E51 | ✓ | — | — | ✓ | — | — | Référence unique ; stock initial serveur zéro. |
| API-E52 | ✓ | — | — | ✓ | — | — |  |
| API-E53 | ✓ | — | — | ✓ | — | — | Pas de mutation directe stock/CUMP/référence historique. |
| API-E93 | ✓ | — | — | ✓ | — | — | Gérant/gestionnaire stock actifs. CU-23 / FE-11 : uniquement référence sans historique ni dépendance (mouvements, réservations, demandes, lignes de devis, frais ou autres liens), stock physique et réservé nuls. Vérification et suppression atomiques, RESTRICT, aucune cascade ; refus 409 si garde non satisfaite. |
| API-E54 | ✓ | — | — | ✓ | — | — | TX12 ; coûts serveur, quantités, réserve, origine et dossier cohérents. |
| API-E55 | ✓ | — | — | ✓ | — | — | Seuil disponible candidat ; priorité S. |
| API-E56 | — | — | ✓ | — | — | — | T affecté. |
| API-E57 | — | — | ✓ | — | — | — | Version acceptée et affectation unique ; ne démarre pas travaux. |
| API-E58 | — | — | ✓ | — | — | — | T affecté ; PLANIFIEE ; accord/réserve valides. |
| API-E59 | — | — | ✓ | — | — | — | T affecté ; EN_COURS ; trace. |
| API-E60 | — | — | ✓ | — | — | — | T affecté ; SUSPENDUE admissible ; mêmes autorisation et affectation. |
| API-E61 | — | — | ✓ | — | — | — | T affecté ; Non terminale selon DET-06 ; résultat technique séparé. |
| API-E62 | — | — | ✓ | — | — | — | Catalogue requis ouvert ; résultat test ≠ issue dossier. |
| API-E63 | — | — | ✓ | — | — | — | Succès après validation tests requis ; état admissible. |
| API-E64 | ✓ | ✓ | — | — | — | — | D27/D30/D38 : coût et taux calculés/contrôlés, justificatifs, pas de doublon. |
| API-E65 | ✓ | ✓ | — | — | — | — | Lecture GR. |
| API-E66 | ✓ | ✓ | — | — | — | — | D40 ; avant premier début ; distinct de CU42 et CU33. |
| API-E67 | ✓ | ✓ | — | — | — | — | Issue connue, plafond D27, D36 ; zéro admis, aucune entrée montant. |
| API-E68 | ✓ | — | — | — | — | — | D43 avant tout paiement historique et restitution/clôture ; recalcul même situation. |
| API-E69 | ✓ | ✓ | — | — | — | — | Espèces exactes >0, reçu unique ; aucun retry aveugle. |
| API-E70 | ✓ | — | — | — | — | — | Annulation fictive vs remboursement intégral ; dette explicite ; original préservé. |
| API-E71 | ✓ | ✓ | — | — | — | — | Correction distincte rectification ; aucune preuve privée brute. |
| API-E72 | ✓ | ✓ | — | — | — | — | Issue connue, solde nul, tests si succès, libération et clôture atomiques ; geste réel. |
| API-E73 | — | — | — | — | ✓ | — | Compte vérifié, propriétaire seulement. |
| API-E74 | — | — | — | — | ✓ | — | Aucun brouillon ni données de coût/tech privé. |
| API-E75 | — | — | — | — | ✓ | — | Versions effectivement soumises, propriétaire ; historique immuable. |
| API-E76 | ✓ | ✓ | — | — | ✓ | — | G/R ou C propriétaire vérifié ; autres droits fins ouverts et refus par défaut ; soumis uniquement. |
| API-E77 | ✓ | ✓ | — | — | ✓ | — | G/R ou C propriétaire vérifié ; reçu corrigé marqué comme tel. |
| API-E78 | ✓ | — | — | — | — | — | KPI candidats ; périodes/population O12 ouvertes. |
| API-E79 | ✓ | ✓ | — | — | — | — | Droits fins T ouverts ; GR minimum. |
| API-E80 | ✓ | — | — | ✓ | — | — | Historique stock seul. |
| API-E81 | ✓ | — | — | — | — | — | Facultatif, périmètre G ; limites et format CSV facultatif, aucune exportation privée brute. |
| API-E82 | ✓ | ✓ | — | — | — | — | G/R signalent selon matrice ; pas de clôture automatique. |
| API-E83 | ✓ | — | — | — | — | — | Cible logique signalement courant unique à vérifier ; ambiguïté = conflit, pas de sélection BIGINT. |
| API-E84 | ✓ | ✓ | — | — | — | — | G/R avant début, G seul après ; jamais après succès/clôture. |
| API-E85 | ✓ | ✓ | — | — | — | — | CU05 : uniquement fiche sans compte lié, sans historique et sans dépendance ; refus atomique sinon. Aucune cascade. |
| API-E86 | ✓ | ✓ | — | — | — | — | Techniciens actifs ; disponible signifie admissible à affectation, pas disponibilité horaire. |
| API-E87 | ✓ | ✓ | — | — | — | — | Historique personnel autorisé, brouillon courant compris. |
| API-E88 | ✓ | ✓ | — | — | — | — | Version historique ou brouillon, personnel autorisé seulement. |
| API-E89 | — | — | — | — | ✓ | — | Fiche propre uniquement. |
| API-E90 | — | — | — | — | ✓ | — | Appareils propres uniquement. |
| API-E91 | — | — | — | — | ✓ | — | Paiements historiques propres ; invalidation explicite, aucun coût ou preuve interne. |
| API-E92 | — | — | — | — | ✓ | — | Accord propre s’il existe, 404 sinon. |

AUTH ne donne aucun accès métier. C_NV limité à vérification. DOC : autres droits fins refusés par défaut jusqu’à arbitrage. G ne signe jamais pour C.


FE-11 : API-E93 ↔ CU-23 / EF-17 / CA-17 / RG05, RG26 / CT-03 ; tests serveur à spécifier ; aucun nouveau TX numéroté. Vérification et suppression atomiques, concurrence détaillée en 4.8.



---

## Original file: `docs/04-architecture/api-design/05-exemples-payloads.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/05-exemples-payloads.md)

# Exemples de contrats

Données fictives, indépendantes (pas un seul dossier chronologique). Les preuves/taux sont des références illustratives, pas des formats validés.

## Authenticate

`POST /login`

**request**

```json
{
  "email": "client@example.test",
  "mot_de_passe": "exemple-non-reel"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "nom": "Exemple",
    "prenom": "Client",
    "email": "client@example.test",
    "role": "CLIENT",
    "actif": true,
    "email_verifie_le": null
  }
}
```

## OpenRepairCase

`POST /api/v1/repair-cases`

**request**

```json
{
  "appareil_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
  "motif_depot": "Ne démarre plus"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "reference": "DOS-2026-0042",
    "appareil_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "recu_le": "2026-12-08T16:30:00.000000Z",
    "avancement": "RECU",
    "resultat": "NON_DETERMINE",
    "technicien_id": null,
    "motif_depot": "Ne démarre plus"
  }
}
```

## AcceptDiagnosticTerms

`POST /api/v1/portal/repair-cases/{repair_case}/diagnostic-consent`

**request**

```json
{
  "version_conditions": "diagnostic-v1",
  "montant_presente": "100.00"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "montant_accepte": "100.00",
    "accepte_le": "2026-12-08T16:30:00.000000Z",
    "version_conditions": "diagnostic-v1"
  }
}
```

## DecideQuote

`POST /api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision`

**request**

```json
{
  "choix": "ACCEPTE"
}
```

**response**

```json
{
  "data": {
    "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "choix": "ACCEPTE",
    "decide_le": "2026-12-08T16:30:00.000000Z",
    "avancement": "ATTENTE_PIECES",
    "reservation": "INSUFFISANTE"
  }
}
```

## ApplyQuoteDiscount

`PUT /api/v1/quote-versions/{version}/discount`

**request**

```json
{
  "remise": "50.00"
}
```

## RecordStockMovement

`POST /api/v1/stock-movements`

**request**

```json
{
  "type": "SORTIE",
  "piece_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
  "quantite": 4,
  "reservation_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
  "intervention_id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
  "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "piece_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "type": "SORTIE",
    "quantite": 4,
    "cout_unitaire_historique": "110.000000",
    "date_mouvement": "2026-12-08T16:30:00.000000Z",
    "sortie_origine_id": null,
    "responsable_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "motif": null
  }
}
```

## RecordActualExpense

`POST /api/v1/repair-cases/{repair_case}/actual-expenses`

**request**

```json
{
  "nature": "MAIN_OEUVRE",
  "libelle": "Travail effectif",
  "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
  "justificatif": {
    "reference": "preuve-exemple"
  },
  "preuve_autorisation": {
    "reference": "accord-exemple"
  },
  "duree_minutes": 90,
  "reference_taux_autorise": "taux-historique-exemple"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "nature": "MAIN_OEUVRE",
    "libelle": "Travail effectif",
    "montant": "180.00",
    "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW"
  }
}
```

## FinalizeAmount

`POST /api/v1/repair-cases/{repair_case}/financial-situation`

**error**

```json
{
  "type": "/problems/accepted-cap-exceeded",
  "title": "Plafond dépassé",
  "status": 409,
  "code": "ACCEPTED_CAP_EXCEEDED",
  "detail": "Les frais admissibles dépassent le dernier devis accepté.",
  "request_id": "req-exemple-01"
}
```

## RecordCashPayment

`POST /api/v1/financial-situations/{financial_situation}/payments`

**request**

```json
{
  "montant_recu": "550.00",
  "confirmation_encaissement": true
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "montant": "550.00",
    "mode": "ESPECES",
    "encaisse_le": "2026-12-08T16:30:00.000000Z",
    "reference_recu": "REC-0042",
    "invalide_le": null
  }
}
```

## CorrectPayment

`POST /api/v1/payments/{payment}/correction`

**request**

```json
{
  "type": "REMBOURSEMENT",
  "motif": "Remboursement autorisé",
  "decision_dette": "MAINTIEN",
  "confirmation_remboursement": true,
  "preuve": {
    "reference": "preuve-exemple"
  }
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "paiement_id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "type": "REMBOURSEMENT",
    "montant": "550.00",
    "decision_dette": "MAINTIEN",
    "corrige_le": "2026-12-08T16:30:00.000000Z",
    "motif": "Remboursement autorisé"
  }
}
```

## RectifyAmount

`POST /api/v1/financial-situations/{financial_situation}/amount-rectifications`

**request**

```json
{
  "motif": "Rectification justifiée avant paiement",
  "justificatifs": [
    {
      "reference": "preuve-exemple"
    }
  ]
}
```

**error**

```json
{
  "type": "/problems/rectification-forbidden",
  "title": "Rectification interdite",
  "status": 409,
  "code": "RECTIFICATION_FORBIDDEN",
  "detail": "Un paiement historique existe.",
  "request_id": "req-exemple-02"
}
```

## ReturnDevice

`POST /api/v1/repair-cases/{repair_case}/return`

**request**

```json
{
  "confirmation_remise": true
}
```

**response**

```json
{
  "data": {
    "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "restitue_le": "2026-12-08T16:30:00.000000Z",
    "resultat_conserve": "SUCCES",
    "avancement": "CLOTURE"
  }
}
```

## ListRepairCases

`GET /api/v1/repair-cases`

**response**

```json
{
  "data": [],
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 0,
    "last_page": 1
  }
}
```


## API-E93 — suppression conditionnelle d’une pièce (FE-11)

`DELETE /api/v1/parts/01ARZ3NDEKTSV4RRFFQ69G5FAV` — session G/S active et CSRF, aucun corps. 204 sans corps si admissible. Exemple de refus 409 :

```json
{"type":"/problems/part-delete-forbidden","title":"Suppression impossible","status":409,"code":"PART_DELETE_FORBIDDEN","detail":"La référence ne peut pas être supprimée : historique, dépendance ou stock non nul.","request_id":"req-exemple-93"}
```



---

## Original file: `docs/04-architecture/api-design/06-arbitrages.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/06-arbitrages.md)

# Registre API — décisions validées v0.16

| ID | Décision validée | Limite / précision résiduelle |
| --- | --- | --- |
| API-01 | REST + commandes explicites ; aucune suppression d’historique | Routes CRUD génériques rejetées pour états sensibles |
| API-02 | OpenAPI 3.1.2 ; routes anglaises kebab-case et JSON snake_case | Les clés JSON et enums métier restent en français ; variables de chemin anglaises snake_case |
| API-03 | id et *_id = ULID publics ; ressources sans ULID par parent | Pas de modification MPD ; abandon ambigu bloqué |
| API-04 | JSON data/meta ; MAD et coûts en chaînes exactes ; UTC à 6 décimales | Pas de float ; champs inconnus refusés |
| API-05 | Problem Details RFC 9457 et codes métier stables ; 409/422/419 distincts | Contrat retenu ; mapping des exceptions à implémenter |
| API-06 | Sanctum même origine ; CSRF /sanctum/csrf-cookie ; POST /login et /logout ; autres auth sous /api/v1 | AT-12 déjà validé ; détail sécurité 4.7 |
| API-07 | Offset page/per_page 20/100 ; filtres q,avancement,resultat,technicien_id ; tri stable | Offset retenu ; limites 20/100 validées |
| API-08 | Policies + projections par rôle, 404 confidentiel / 403 rôle ; refus par défaut | Droits fins ouverts, aucun droit nouveau |
| API-09 | HTML imprimable pour devis/reçus ; CSV compatible Excel facultatif G | PDF/XLSX non retenus ; limites et colonnes export ouvertes |
| API-10 | Pas de retry automatique pour gestes réels ; idempotence/If-Match reportés 4.8 | État incertain : lecture et rapprochement |
| API-11 | CU39 interne après commit ; D44 interne ; pas de route système publique | 202 seulement pour renvoi email candidat |
| API-12 | Contrats preuve/taux provisoires et catalogue tests requis ouverts ; pas de migration | Arbitrer 4.7–4.8, limites opérationnelles avant implémentation |

## Points non résolus
Sécurité 4.7 (session, cookie, liens, anti-abus, dernier gérant, changement email, preuves et autorisations fines) ; D38 taux chiffrés, source structurée temps/taux, frais avant début, pertes non atelier ; D44 durée/cadence/renouvellement ; 4.8 verrous, idempotence, rapprochement physique, outbox ; O12 KPI/périodes et limites export ; catalogue des tests requis ; autorisation précise des lectures T/stock/documents ; catégorie appareil et gestion de références à arbitrer sans transfert d’historique. Les endpoints de création/édition des catégories ne sont pas imposés : catalogue source CU06 ne définit pas une gestion autonome de catégories. Le renvoi et l’authentification préalable à la vérification sont des propositions de contrat, pas des règles définitivement choisies. Le statut du signalement courant d’abandon et sa cardinalité doivent être précisés si plusieurs signalements existent. Aucun CRUD générique journal, affectation, paiements, accords, tests ou version soumise.

## Complément v0.17 (FE-11)
API-01–12 inchangées ; API-E93 approuvée comme exception strictement conditionnelle CU23. Aucun autre écart frontend/API résolu. Voir [FE-11](../frontend-design/08-arbitrages.md).

## Consolidation sécurité v0.18
[SEC-01–12](../security-design/10-security-decisions.md) validées : principes session, preuve, autorisation et audit. Aucun changement OpenAPI v0.17 ni nouvelle route ; droits fins, changement e-mail, représentation preuves, limites chiffrées et modalités techniques restent ouverts. Les mentions de report 4.7 sont précisées par le registre SEC, sans réouvrir API-01–12/FE-11.



---

## Original file: `docs/04-architecture/api-design/07-controles.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/07-controles.md)

# Contrôles réalisés sur la spécification v0.16

- 92 opérations HTTP uniques, 74 chemins, 118 schémas réutilisables, 17 enums, 1282 références internes résolues (réponses erreurs mutualisées).
- 41 CU reliés à au moins une opération HTTP, CU39 interne, 42/42 tracés ; priorités et 25 TX reprises du catalogue source.
- YAML relu et comparé à sa structure source ; paramètres de chemin obligatoires et concordants ; operationId uniques ; schémas JSON vérifiés par Draft202012Validator.check_schema.
- 13 exemples, 23 corps JSON validés contre les schémas correspondants (contrôle structurel, pas exécution).
- Pas de validation complète OpenAPI par validateur spécialisé (non installé), ni tests HTTP/Laravel, ni test de sécurité, ni migrations. Les gardes inter-tables, preuves, montants positifs, contraintes métier, autorisations et effets transactionnels ne sont pas démontrés par JSON Schema. Les politiques de lecture fines restent ouvertes.

- Traduction des 74 chemins et paramètres de chemin, comparaison structurelle de chaque opération avec le brouillon après inversion de la traduction et résolution des réponses mutualisées : aucun changement de garde, rôle, schéma ou code HTTP.
- Les propriétés JSON, query params, codes métier et operationId restent inchangés.

## Contrôle différentiel v0.17
93 opérations, 74 chemins, 118 schémas, 17 enums ; 1293 références internes résolues. Comparaison structurelle YAML : les 92 opérations précédentes et tous les composants sont identiques ; ajout unique DELETE sur chemin existant. Aucun test HTTP ni validateur OpenAPI spécialisé exécuté.



---

## Original file: `docs/04-architecture/api-design/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/README.md)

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



---

## Original file: `docs/04-architecture/api-design/exemples.json`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/exemples.json)

```json
[
  {
    "operationId": "Authenticate",
    "request": {
      "email": "client@example.test",
      "mot_de_passe": "exemple-non-reel"
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "nom": "Exemple",
        "prenom": "Client",
        "email": "client@example.test",
        "role": "CLIENT",
        "actif": true,
        "email_verifie_le": null
      }
    },
    "method": "POST",
    "path": "/login"
  },
  {
    "operationId": "OpenRepairCase",
    "request": {
      "appareil_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
      "motif_depot": "Ne démarre plus"
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "reference": "DOS-2026-0042",
        "appareil_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
        "recu_le": "2026-12-08T16:30:00.000000Z",
        "avancement": "RECU",
        "resultat": "NON_DETERMINE",
        "technicien_id": null,
        "motif_depot": "Ne démarre plus"
      }
    },
    "method": "POST",
    "path": "/api/v1/repair-cases"
  },
  {
    "operationId": "AcceptDiagnosticTerms",
    "request": {
      "version_conditions": "diagnostic-v1",
      "montant_presente": "100.00"
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
        "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "montant_accepte": "100.00",
        "accepte_le": "2026-12-08T16:30:00.000000Z",
        "version_conditions": "diagnostic-v1"
      }
    },
    "method": "POST",
    "path": "/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent"
  },
  {
    "operationId": "DecideQuote",
    "request": {
      "choix": "ACCEPTE"
    },
    "response": {
      "data": {
        "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
        "choix": "ACCEPTE",
        "decide_le": "2026-12-08T16:30:00.000000Z",
        "avancement": "ATTENTE_PIECES",
        "reservation": "INSUFFISANTE"
      }
    },
    "method": "POST",
    "path": "/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision"
  },
  {
    "operationId": "ApplyQuoteDiscount",
    "request": {
      "remise": "50.00"
    },
    "method": "PUT",
    "path": "/api/v1/quote-versions/{version}/discount"
  },
  {
    "operationId": "RecordStockMovement",
    "request": {
      "type": "SORTIE",
      "piece_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
      "quantite": 4,
      "reservation_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
      "intervention_id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
      "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV"
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
        "piece_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "type": "SORTIE",
        "quantite": 4,
        "cout_unitaire_historique": "110.000000",
        "date_mouvement": "2026-12-08T16:30:00.000000Z",
        "sortie_origine_id": null,
        "responsable_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
        "motif": null
      }
    },
    "method": "POST",
    "path": "/api/v1/stock-movements"
  },
  {
    "operationId": "RecordActualExpense",
    "request": {
      "nature": "MAIN_OEUVRE",
      "libelle": "Travail effectif",
      "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
      "justificatif": {
        "reference": "preuve-exemple"
      },
      "preuve_autorisation": {
        "reference": "accord-exemple"
      },
      "duree_minutes": 90,
      "reference_taux_autorise": "taux-historique-exemple"
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
        "nature": "MAIN_OEUVRE",
        "libelle": "Travail effectif",
        "montant": "180.00",
        "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW"
      }
    },
    "method": "POST",
    "path": "/api/v1/repair-cases/{repair_case}/actual-expenses"
  },
  {
    "operationId": "FinalizeAmount",
    "error": {
      "type": "/problems/accepted-cap-exceeded",
      "title": "Plafond dépassé",
      "status": 409,
      "code": "ACCEPTED_CAP_EXCEEDED",
      "detail": "Les frais admissibles dépassent le dernier devis accepté.",
      "request_id": "req-exemple-01"
    },
    "method": "POST",
    "path": "/api/v1/repair-cases/{repair_case}/financial-situation"
  },
  {
    "operationId": "RecordCashPayment",
    "request": {
      "montant_recu": "550.00",
      "confirmation_encaissement": true
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
        "montant": "550.00",
        "mode": "ESPECES",
        "encaisse_le": "2026-12-08T16:30:00.000000Z",
        "reference_recu": "REC-0042",
        "invalide_le": null
      }
    },
    "method": "POST",
    "path": "/api/v1/financial-situations/{financial_situation}/payments"
  },
  {
    "operationId": "CorrectPayment",
    "request": {
      "type": "REMBOURSEMENT",
      "motif": "Remboursement autorisé",
      "decision_dette": "MAINTIEN",
      "confirmation_remboursement": true,
      "preuve": {
        "reference": "preuve-exemple"
      }
    },
    "response": {
      "data": {
        "id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
        "paiement_id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
        "type": "REMBOURSEMENT",
        "montant": "550.00",
        "decision_dette": "MAINTIEN",
        "corrige_le": "2026-12-08T16:30:00.000000Z",
        "motif": "Remboursement autorisé"
      }
    },
    "method": "POST",
    "path": "/api/v1/payments/{payment}/correction"
  },
  {
    "operationId": "RectifyAmount",
    "request": {
      "motif": "Rectification justifiée avant paiement",
      "justificatifs": [
        {
          "reference": "preuve-exemple"
        }
      ]
    },
    "error": {
      "type": "/problems/rectification-forbidden",
      "title": "Rectification interdite",
      "status": 409,
      "code": "RECTIFICATION_FORBIDDEN",
      "detail": "Un paiement historique existe.",
      "request_id": "req-exemple-02"
    },
    "method": "POST",
    "path": "/api/v1/financial-situations/{financial_situation}/amount-rectifications"
  },
  {
    "operationId": "ReturnDevice",
    "request": {
      "confirmation_remise": true
    },
    "response": {
      "data": {
        "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
        "restitue_le": "2026-12-08T16:30:00.000000Z",
        "resultat_conserve": "SUCCES",
        "avancement": "CLOTURE"
      }
    },
    "method": "POST",
    "path": "/api/v1/repair-cases/{repair_case}/return"
  },
  {
    "operationId": "ListRepairCases",
    "response": {
      "data": [],
      "meta": {
        "page": 1,
        "per_page": 20,
        "total": 0,
        "last_page": 1
      }
    },
    "method": "GET",
    "path": "/api/v1/repair-cases"
  }
]
```


---

## Original file: `docs/04-architecture/api-design/openapi.yaml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/api-design/openapi.yaml)

```yaml
openapi: 3.1.2
info:
  title: RepairWorkshop — API REST
  version: '0.17'
  description: Phase 4.5 validée (API-01–API-12). Base v0.15 aed95c3. Routes anglaises kebab-case, propriétés JSON snake_case
    (vocabulaire métier conservé), aucune implémentation. Preuves, sécurité, idempotence et politiques D44 restent ouvertes. Complément FE-11 - API-E93 DELETE conditionnel des pièces.
servers:
- url: /
  description: Même origine (AG-07), pas de domaine imposé
paths:
  /sanctum/csrf-cookie:
    get:
      operationId: InitializeCsrf
      summary: InitializeCsrf
      description: Visiteur (CSRF anonyme). Route infrastructure AT-12, pas un CU autonome.
      x-endpoint-id: API-E01
      x-cu:
      - CU-01
      x-priority: M
      x-policy-scope: Visiteur (CSRF anonyme)
      security:
      - {}
      responses:
        '204':
          description: Initialise cookie CSRF ; Set-Cookie généré par Laravel.
        '400':
          $ref: '#/components/responses/Error400'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /login:
    post:
      operationId: Authenticate
      summary: Authenticate
      description: Visiteur (CSRF anonyme). Compte actif ; non vérifié limité au parcours de vérification.
      x-endpoint-id: API-E02
      x-cu:
      - CU-01
      x-priority: M
      x-policy-scope: Visiteur (CSRF anonyme)
      security:
      - csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Login'
  /logout:
    post:
      operationId: EndSession
      summary: EndSession
      description: Compte actif authentifié (C non vérifié limité). Invalider session ; même compte non vérifié.
      x-endpoint-id: API-E03
      x-cu:
      - CU-01
      x-priority: M
      x-policy-scope: Compte actif authentifié (C non vérifié limité)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '204':
          description: Aucun corps
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /api/v1/me:
    get:
      operationId: GetSession
      summary: GetSession
      description: Compte actif authentifié (C non vérifié limité). Session active, aucune permission métier supplémentaire.
      x-endpoint-id: API-E04
      x-cu:
      - CU-01
      x-priority: M
      x-policy-scope: Compte actif authentifié (C non vérifié limité)
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /api/v1/auth/registrations:
    post:
      operationId: RegisterClient
      summary: RegisterClient
      description: Visiteur (CSRF anonyme). CLIENT imposé ; nouvelle fiche, aucun rattachement.
      x-endpoint-id: API-E05
      x-cu:
      - CU-02
      x-priority: M
      x-policy-scope: Visiteur (CSRF anonyme)
      security:
      - csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Inscription'
  /api/v1/auth/email-verification:
    post:
      operationId: VerifyEmail
      summary: VerifyEmail
      description: Client actif authentifié, parcours vérification. Compte actif, jeton lié, authentique, temporaire
        ; format 4.7.
      x-endpoint-id: API-E06
      x-cu:
      - CU-03
      x-priority: M
      x-policy-scope: Client actif authentifié, parcours vérification
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Verification'
  /api/v1/auth/email-verification/resend:
    post:
      operationId: ResendVerificationEmail
      summary: ResendVerificationEmail
      description: Client actif authentifié, parcours vérification. Renvoi candidat, politique 4.7 ; acceptation du traitement
        ne garantit pas livraison.
      x-endpoint-id: API-E07
      x-cu:
      - CU-03
      x-priority: M
      x-policy-scope: Client actif authentifié, parcours vérification
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '202':
          description: Renvoi accepté ; durée et limitation à préciser.
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /api/v1/users:
    get:
      operationId: ListAccounts
      summary: ListAccounts
      description: Gérant actif. G seul ; données minimales.
      x-endpoint-id: API-E08
      x-cu:
      - CU-04
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Compte'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: role
        in: query
        schema:
          $ref: '#/components/schemas/Role'
      - name: actif
        in: query
        schema: &id004
          type: boolean
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
    post:
      operationId: CreateInternalAccount
      summary: CreateInternalAccount
      description: Gérant actif. Rôle interne unique, email unique.
      x-endpoint-id: API-E09
      x-cu:
      - CU-04
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CompteInterne'
  /api/v1/users/{user}:
    get:
      operationId: GetAccount
      summary: GetAccount
      description: 'Gérant actif. '
      x-endpoint-id: API-E10
      x-cu:
      - CU-04
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: user
        in: path
        required: true
        schema: &id001
          $ref: '#/components/schemas/ULID'
    patch:
      operationId: UpdateInternalProfile
      summary: UpdateInternalProfile
      description: Gérant actif. Nom/prénom seuls ; changement email/rôle ouvert ; compte interne uniquement.
      x-endpoint-id: API-E11
      x-cu:
      - CU-04
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: user
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ProfilInterne'
  /api/v1/users/{user}/activity:
    patch:
      operationId: SetAccountActivity
      summary: SetAccountActivity
      description: Gérant actif. D39 ; révocation et dernier gérant 4.7.
      x-endpoint-id: API-E12
      x-cu:
      - CU-04
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Compte'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: user
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Activite'
  /api/v1/clients:
    get:
      operationId: ListClients
      summary: ListClients
      description: Gérant/réceptionniste actifs. Pas de liaison historique.
      x-endpoint-id: API-E13
      x-cu:
      - CU-05
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Client'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
    post:
      operationId: CreateClient
      summary: CreateClient
      description: Gérant/réceptionniste actifs. Fiche administrative sans compte, ne permet pas ouverture dossier sans
        propriétaire vérifié ; aucun rattachement.
      x-endpoint-id: API-E14
      x-cu:
      - CU-05
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Client'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ClientInput'
  /api/v1/clients/{client}:
    get:
      operationId: GetClient
      summary: GetClient
      description: 'Gérant/réceptionniste actifs. '
      x-endpoint-id: API-E15
      x-cu:
      - CU-05
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Client'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: client
        in: path
        required: true
        schema: *id001
    patch:
      operationId: UpdateClient
      summary: UpdateClient
      description: Gérant/réceptionniste actifs. Coordonnées de fiche, jamais modification du compte associé ni rattachement.
      x-endpoint-id: API-E16
      x-cu:
      - CU-05
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Client'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: client
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ClientPatch'
    delete:
      operationId: DeleteUnlinkedClient
      summary: DeleteUnlinkedClient
      description: 'Gérant/réceptionniste actifs. CU05 : uniquement fiche sans compte lié, sans historique et sans dépendance
        ; refus atomique sinon. Aucune cascade.'
      x-endpoint-id: API-E85
      x-cu:
      - CU-05
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '204':
          description: Aucun corps
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: client
        in: path
        required: true
        schema: *id001
  /api/v1/device-categories:
    get:
      operationId: ListCategories
      summary: ListCategories
      description: Gérant/réceptionniste actifs. Lecture de référence pour réception/tarifs.
      x-endpoint-id: API-E17
      x-cu:
      - CU-06
      - CU-10
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Categorie'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/devices:
    get:
      operationId: ListDevices
      summary: ListDevices
      description: Gérant/réceptionniste actifs. Périmètre autorisé.
      x-endpoint-id: API-E18
      x-cu:
      - CU-06
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Appareil'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: client_id
        in: query
        schema: *id001
      - name: categorie_id
        in: query
        schema: *id001
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
    post:
      operationId: CreateDevice
      summary: CreateDevice
      description: Gérant/réceptionniste actifs. Client existant, propriété vérifiée à ouverture dossier.
      x-endpoint-id: API-E19
      x-cu:
      - CU-06
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Appareil'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AppareilInput'
  /api/v1/devices/{device}:
    get:
      operationId: GetDevice
      summary: GetDevice
      description: 'Gérant/réceptionniste actifs. '
      x-endpoint-id: API-E20
      x-cu:
      - CU-06
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Appareil'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: device
        in: path
        required: true
        schema: *id001
    patch:
      operationId: UpdateDevice
      summary: UpdateDevice
      description: Gérant/réceptionniste actifs. Pas de transfert propriétaire ; garde historique catégorie ouverte.
      x-endpoint-id: API-E21
      x-cu:
      - CU-06
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Appareil'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: device
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AppareilPatch'
  /api/v1/repair-cases:
    get:
      operationId: ListRepairCases
      summary: ListRepairCases
      description: Gérant/réceptionniste ou technicien affecté. T uniquement affectés ; filtres avant pagination.
      x-endpoint-id: API-E22
      x-cu:
      - CU-08
      - CU-37
      x-priority: M
      x-policy-scope: Gérant/réceptionniste ou technicien affecté
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Dossier'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: avancement
        in: query
        schema:
          $ref: '#/components/schemas/Avancement'
      - name: resultat
        in: query
        schema:
          $ref: '#/components/schemas/ResultatTechnique'
      - name: technicien_id
        in: query
        schema: *id001
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - -recu_le
          - recu_le
          - reference
          - -reference
          default: -recu_le
    post:
      operationId: OpenRepairCase
      summary: OpenRepairCase
      description: Gérant/réceptionniste actifs. D25/RG08 ; un actif/appareil, compte actif vérifié.
      x-endpoint-id: API-E23
      x-cu:
      - CU-07
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Dossier'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DossierInput'
  /api/v1/repair-cases/{repair_case}:
    get:
      operationId: GetRepairCase
      summary: GetRepairCase
      description: Gérant/réceptionniste ou technicien affecté. T affecté ; projection minimale sans finance.
      x-endpoint-id: API-E24
      x-cu:
      - CU-08
      x-priority: M
      x-policy-scope: Gérant/réceptionniste ou technicien affecté
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Dossier'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/repair-cases/{repair_case}/assignment:
    post:
      operationId: AssignTechnician
      summary: AssignTechnician
      description: Gérant/réceptionniste actifs. Technicien actif, affectation unique D33.
      x-endpoint-id: API-E25
      x-cu:
      - CU-09
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Affectation'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AffectationInput'
  /api/v1/device-categories/{category}/diagnostic-tariff:
    get:
      operationId: GetDiagnosticTariff
      summary: GetDiagnosticTariff
      description: 'Gérant actif. '
      x-endpoint-id: API-E26
      x-cu:
      - CU-10
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Tarif'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: category
        in: path
        required: true
        schema: *id001
    put:
      operationId: SetDiagnosticTariff
      summary: SetDiagnosticTariff
      description: Gérant actif. Montant positif ; snapshots inchangés.
      x-endpoint-id: API-E27
      x-cu:
      - CU-10
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Tarif'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: category
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/TarifInput'
  /api/v1/repair-cases/{repair_case}/diagnostic-terms:
    get:
      operationId: ReadDiagnosticTermsStaff
      summary: ReadDiagnosticTermsStaff
      description: Gérant/réceptionniste actifs. Communication uniquement.
      x-endpoint-id: API-E28
      x-cu:
      - CU-11
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/ConditionsDiagnostic'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/portal/repair-cases/{repair_case}/diagnostic-terms:
    get:
      operationId: ReadDiagnosticTerms
      summary: ReadDiagnosticTerms
      description: Client actif vérifié propriétaire. Propriétaire vérifié.
      x-endpoint-id: API-E29
      x-cu:
      - CU-11
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/ConditionsDiagnostic'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/portal/repair-cases/{repair_case}/diagnostic-consent:
    post:
      operationId: AcceptDiagnosticTerms
      summary: AcceptDiagnosticTerms
      description: Client actif vérifié propriétaire. D26, recontrôler montant/conditions présentés ; auteur serveur.
      x-endpoint-id: API-E30
      x-cu:
      - CU-11
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Accord'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Consentement'
    get:
      operationId: GetOwnDiagnosticConsent
      summary: GetOwnDiagnosticConsent
      description: Client actif vérifié propriétaire. Accord propre s’il existe, 404 sinon.
      x-endpoint-id: API-E92
      x-cu:
      - CU-34
      - CU-11
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Accord'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/repair-cases/{repair_case}/diagnostic:
    get:
      operationId: GetDiagnostic
      summary: GetDiagnostic
      description: Technicien actif affecté (catalogue minimal si hors dossier). Affecté ; droits lecture personnel autres
        ouverts.
      x-endpoint-id: API-E31
      x-cu:
      - CU-12
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Diagnostic'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
    post:
      operationId: StartDiagnostic
      summary: StartDiagnostic
      description: Technicien actif affecté (catalogue minimal si hors dossier). Accord préalable, diagnostic unique.
      x-endpoint-id: API-E32
      x-cu:
      - CU-12
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Diagnostic'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/diagnostics/{diagnostic}/completion:
    post:
      operationId: CompleteDiagnostic
      summary: CompleteDiagnostic
      description: Technicien actif affecté (catalogue minimal si hors dossier). Affecté, constats historiques préservés.
      x-endpoint-id: API-E33
      x-cu:
      - CU-12
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Diagnostic'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: diagnostic
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DiagnosticConclusion'
  /api/v1/diagnostics/{diagnostic}/investigations:
    post:
      operationId: AppendInvestigation
      summary: AppendInvestigation
      description: Technicien actif affecté (catalogue minimal si hors dossier). Journal générique append-only, pas de
        deuxième tarif.
      x-endpoint-id: API-E34
      x-cu:
      - CU-12
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/InvestigationResult'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: diagnostic
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Investigation'
  /api/v1/repair-cases/{repair_case}/quotes:
    get:
      operationId: GetQuote
      summary: GetQuote
      description: 'Gérant/réceptionniste actifs. '
      x-endpoint-id: API-E35
      x-cu:
      - CU-13
      - CU-14
      - CU-17
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Devis'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
    post:
      operationId: CreateQuoteDraft
      summary: CreateQuoteDraft
      description: Gérant/réceptionniste actifs. Devis logique unique, diagnostic snapshot serveur.
      x-endpoint-id: API-E36
      x-cu:
      - CU-13
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Devis'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/BrouillonInput'
  /api/v1/quote-versions/{version}/lines:
    put:
      operationId: UpdateQuoteDraft
      summary: UpdateQuoteDraft
      description: Gérant/réceptionniste actifs. Remplacement complet des lignes du brouillon ; remise existante doit
        rester admissible.
      x-endpoint-id: API-E37
      x-cu:
      - CU-13
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Version'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: version
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/BrouillonInput'
  /api/v1/quote-versions/{version}/submission:
    post:
      operationId: SubmitQuote
      summary: SubmitQuote
      description: Gérant/réceptionniste actifs. Brouillon en vigueur ; fige contenu et échéance.
      x-endpoint-id: API-E38
      x-cu:
      - CU-14
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Version'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: version
        in: path
        required: true
        schema: *id001
  /api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision:
    post:
      operationId: DecideQuote
      summary: DecideQuote
      description: Client actif vérifié propriétaire. AcceptQuote/RejectQuote ; version soumise courante, avant échéance,
        propriétaire ; insuffisance stock = succès avec ATTENTE_PIECES.
      x-endpoint-id: API-E39
      x-cu:
      - CU-15
      - CU-16
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/DecisionResult'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      - name: version
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DecisionInput'
  /api/v1/quotes/{quote}/versions:
    post:
      operationId: ReviseQuote
      summary: ReviseQuote
      description: Gérant/réceptionniste actifs. Remplacement atomique D41 ; suspendre travaux concernés, libérer restant.
      x-endpoint-id: API-E40
      x-cu:
      - CU-17
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Version'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: quote
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RevisionInput'
    get:
      operationId: ListQuoteVersions
      summary: ListQuoteVersions
      description: Gérant/réceptionniste actifs. Historique personnel autorisé, brouillon courant compris.
      x-endpoint-id: API-E87
      x-cu:
      - CU-13
      - CU-17
      - CU-35
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Version'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: quote
        in: path
        required: true
        schema: *id001
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/workshop-settings:
    get:
      operationId: GetWorkshopSettings
      summary: GetWorkshopSettings
      description: 'Gérant actif. '
      x-endpoint-id: API-E41
      x-cu:
      - CU-18
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Settings'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /api/v1/workshop-settings/quote-validity:
    patch:
      operationId: SetQuoteValidity
      summary: SetQuoteValidity
      description: Gérant actif. Aucune modification historique ; durée réserve D44 ouverte.
      x-endpoint-id: API-E42
      x-cu:
      - CU-18
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Settings'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ValiditeInput'
  /api/v1/quote-versions/{version}/discount:
    put:
      operationId: ApplyQuoteDiscount
      summary: ApplyQuoteDiscount
      description: Gérant actif. Brouillon uniquement ; sinon créer nouvelle version. Hors diagnostic, plafond sous-total.
      x-endpoint-id: API-E43
      x-cu:
      - CU-19
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Version'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: version
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RemiseInput'
  /api/v1/parts/catalog:
    get:
      operationId: ListPartsForRequest
      summary: ListPartsForRequest
      description: Technicien actif affecté (catalogue minimal si hors dossier). Projection minimale ; demandes seulement
        sur dossier affecté.
      x-endpoint-id: API-E44
      x-cu:
      - CU-20
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/PieceLimitée'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/repair-cases/{repair_case}/part-requests:
    post:
      operationId: RequestParts
      summary: RequestParts
      description: Technicien actif affecté (catalogue minimal si hors dossier). T affecté ; pas de sortie.
      x-endpoint-id: API-E45
      x-cu:
      - CU-20
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Demande'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/DemandeInput'
  /api/v1/part-requests:
    get:
      operationId: ListPartRequests
      summary: ListPartRequests
      description: Gérant/gestionnaire stock actifs. Données logistiques nécessaires seulement.
      x-endpoint-id: API-E46
      x-cu:
      - CU-21
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Demande'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: dossier_id
        in: query
        schema: *id001
      - name: piece_id
        in: query
        schema: *id001
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/stock-reservations:
    get:
      operationId: ListReservations
      summary: ListReservations
      description: Gérant/gestionnaire stock actifs. Données logistiques seulement.
      x-endpoint-id: API-E47
      x-cu:
      - CU-21
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Reservation'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: dossier_id
        in: query
        schema: *id001
      - name: piece_id
        in: query
        schema: *id001
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/repair-cases/{repair_case}/stock-reservations:
    post:
      operationId: ReserveRemainingParts
      summary: ReserveRemainingParts
      description: Gérant/gestionnaire stock actifs. Lot complet ou aucun ; résultat insuffisant normal, D44 revalidation.
      x-endpoint-id: API-E48
      x-cu:
      - CU-21
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/ReservationResult'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ReserveInput'
  /api/v1/stock-reservations/{reservation}/releases:
    post:
      operationId: ReleaseReservations
      summary: ReleaseReservations
      description: Gérant/gestionnaire stock actifs. Restant non sorti, motif et état compatibles.
      x-endpoint-id: API-E49
      x-cu:
      - CU-22
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Reservation'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: reservation
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LiberationInput'
  /api/v1/parts:
    get:
      operationId: ListParts
      summary: ListParts
      description: Gérant/gestionnaire stock actifs. Stock et coûts réservés personnel habilité.
      x-endpoint-id: API-E50
      x-cu:
      - CU-23
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Piece'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
    post:
      operationId: CreatePart
      summary: CreatePart
      description: Gérant/gestionnaire stock actifs. Référence unique ; stock initial serveur zéro.
      x-endpoint-id: API-E51
      x-cu:
      - CU-23
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Piece'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PieceInput'
  /api/v1/parts/{part}:
    get:
      operationId: GetPart
      summary: GetPart
      description: 'Gérant/gestionnaire stock actifs. '
      x-endpoint-id: API-E52
      x-cu:
      - CU-23
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Piece'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: part
        in: path
        required: true
        schema: *id001
    patch:
      operationId: UpdatePart
      summary: UpdatePart
      description: Gérant/gestionnaire stock actifs. Pas de mutation directe stock/CUMP/référence historique.
      x-endpoint-id: API-E53
      x-cu:
      - CU-23
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Piece'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: part
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PiecePatch'
    delete:
      operationId: DeleteUnusedPart
      summary: DeleteUnusedPart
      description: 'Gérant/gestionnaire stock actifs. CU-23 / FE-11 : uniquement référence sans historique ni dépendance
        (mouvements, réservations, demandes, lignes de devis, frais ou autres liens), stock physique et réservé nuls.
        Vérification et suppression atomiques, RESTRICT, aucune cascade ; refus 409 si garde non satisfaite.'
      x-endpoint-id: API-E93
      x-cu:
      - CU-23
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '204':
          description: Aucun corps
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: part
        in: path
        required: true
        schema:
          $ref: '#/components/schemas/ULID'
  /api/v1/stock-movements:
    post:
      operationId: RecordStockMovement
      summary: RecordStockMovement
      description: Gérant/gestionnaire stock actifs. TX12 ; coûts serveur, quantités, réserve, origine et dossier cohérents.
      x-endpoint-id: API-E54
      x-cu:
      - CU-24
      x-priority: M
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Mouvement'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/MouvementInput'
    get:
      operationId: GetStockHistory
      summary: GetStockHistory
      description: Gérant/gestionnaire stock actifs. Historique stock seul.
      x-endpoint-id: API-E80
      x-cu:
      - CU-38
      x-priority: S
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Mouvement'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: piece_id
        in: query
        schema: *id001
      - name: type
        in: query
        schema:
          $ref: '#/components/schemas/TypeMouvementStock'
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/alerts/low-stock:
    get:
      operationId: ListLowStock
      summary: ListLowStock
      description: Gérant/gestionnaire stock actifs. Seuil disponible candidat ; priorité S.
      x-endpoint-id: API-E55
      x-cu:
      - CU-25
      x-priority: S
      x-policy-scope: Gérant/gestionnaire stock actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Piece'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/repair-cases/{repair_case}/interventions:
    get:
      operationId: ListInterventions
      summary: ListInterventions
      description: Technicien actif affecté (catalogue minimal si hors dossier). T affecté.
      x-endpoint-id: API-E56
      x-cu:
      - CU-26
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Intervention'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
    post:
      operationId: PlanIntervention
      summary: PlanIntervention
      description: Technicien actif affecté (catalogue minimal si hors dossier). Version acceptée et affectation unique
        ; ne démarre pas travaux.
      x-endpoint-id: API-E57
      x-cu:
      - CU-26
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Intervention'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PlanInput'
  /api/v1/interventions/{intervention}/start:
    post:
      operationId: StartIntervention
      summary: StartIntervention
      description: Technicien actif affecté (catalogue minimal si hors dossier). T affecté ; PLANIFIEE ; accord/réserve
        valides.
      x-endpoint-id: API-E58
      x-cu:
      - CU-26
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Intervention'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: intervention
        in: path
        required: true
        schema: *id001
  /api/v1/interventions/{intervention}/suspension:
    post:
      operationId: SuspendIntervention
      summary: SuspendIntervention
      description: Technicien actif affecté (catalogue minimal si hors dossier). T affecté ; EN_COURS ; trace.
      x-endpoint-id: API-E59
      x-cu:
      - CU-26
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Intervention'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: intervention
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Motif'
  /api/v1/interventions/{intervention}/resume:
    post:
      operationId: ResumeIntervention
      summary: ResumeIntervention
      description: Technicien actif affecté (catalogue minimal si hors dossier). T affecté ; SUSPENDUE admissible ; mêmes
        autorisation et affectation.
      x-endpoint-id: API-E60
      x-cu:
      - CU-26
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Intervention'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: intervention
        in: path
        required: true
        schema: *id001
  /api/v1/interventions/{intervention}/completion:
    post:
      operationId: CompleteIntervention
      summary: CompleteIntervention
      description: Technicien actif affecté (catalogue minimal si hors dossier). T affecté ; Non terminale selon DET-06
        ; résultat technique séparé.
      x-endpoint-id: API-E61
      x-cu:
      - CU-26
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Intervention'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: intervention
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/InterventionFin'
  /api/v1/interventions/{intervention}/tests:
    post:
      operationId: RecordTechnicalTest
      summary: RecordTechnicalTest
      description: Technicien actif affecté (catalogue minimal si hors dossier). Catalogue requis ouvert ; résultat test
        ≠ issue dossier.
      x-endpoint-id: API-E62
      x-cu:
      - CU-27
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Test'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: intervention
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/TestInput'
  /api/v1/repair-cases/{repair_case}/technical-outcome:
    post:
      operationId: DetermineTechnicalOutcome
      summary: DetermineTechnicalOutcome
      description: Technicien actif affecté (catalogue minimal si hors dossier). Succès après validation tests requis
        ; état admissible.
      x-endpoint-id: API-E63
      x-cu:
      - CU-27
      x-priority: M
      x-policy-scope: Technicien actif affecté (catalogue minimal si hors dossier)
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Dossier'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/IssueInput'
  /api/v1/repair-cases/{repair_case}/actual-expenses:
    post:
      operationId: RecordActualExpense
      summary: RecordActualExpense
      description: 'Gérant/réceptionniste actifs. D27/D30/D38 : coût et taux calculés/contrôlés, justificatifs, pas de
        doublon.'
      x-endpoint-id: API-E64
      x-cu:
      - CU-28
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Frais'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/FraisInput'
    get:
      operationId: ListActualExpenses
      summary: ListActualExpenses
      description: Gérant/réceptionniste actifs. Lecture GR.
      x-endpoint-id: API-E65
      x-cu:
      - CU-28
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Frais'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/repair-cases/{repair_case}/finish-without-repair:
    post:
      operationId: FinishWithoutRepair
      summary: FinishWithoutRepair
      description: Gérant/réceptionniste actifs. D40 ; avant premier début ; distinct de CU42 et CU33.
      x-endpoint-id: API-E66
      x-cu:
      - CU-29
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Dossier'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Motif'
  /api/v1/repair-cases/{repair_case}/financial-situation:
    post:
      operationId: FinalizeAmount
      summary: FinalizeAmount
      description: Gérant/réceptionniste actifs. Issue connue, plafond D27, D36 ; zéro admis, aucune entrée montant.
      x-endpoint-id: API-E67
      x-cu:
      - CU-29
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Finance'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/financial-situations/{financial_situation}/amount-rectifications:
    post:
      operationId: RectifyAmount
      summary: RectifyAmount
      description: Gérant actif. D43 avant tout paiement historique et restitution/clôture ; recalcul même situation.
      x-endpoint-id: API-E68
      x-cu:
      - CU-29
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Rectification'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: financial_situation
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RectificationInput'
  /api/v1/financial-situations/{financial_situation}/payments:
    post:
      operationId: RecordCashPayment
      summary: RecordCashPayment
      description: Gérant/réceptionniste actifs. Espèces exactes >0, reçu unique ; aucun retry aveugle.
      x-endpoint-id: API-E69
      x-cu:
      - CU-30
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Paiement'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: financial_situation
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/PaiementInput'
  /api/v1/payments/{payment}/correction:
    post:
      operationId: CorrectPayment
      summary: CorrectPayment
      description: Gérant actif. Annulation fictive vs remboursement intégral ; dette explicite ; original préservé.
      x-endpoint-id: API-E70
      x-cu:
      - CU-31
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Correction'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: payment
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CorrectionInput'
  /api/v1/repair-cases/{repair_case}/financial-history:
    get:
      operationId: GetFinancialHistory
      summary: GetFinancialHistory
      description: Gérant/réceptionniste actifs. Correction distincte rectification ; aucune preuve privée brute.
      x-endpoint-id: API-E71
      x-cu:
      - CU-32
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/FinanceHistorique'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/repair-cases/{repair_case}/return:
    post:
      operationId: ReturnDevice
      summary: ReturnDevice
      description: Gérant/réceptionniste actifs. Issue connue, solde nul, tests si succès, libération et clôture atomiques
        ; geste réel.
      x-endpoint-id: API-E72
      x-cu:
      - CU-33
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Restitution'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RestitutionInput'
  /api/v1/portal/repair-cases:
    get:
      operationId: ListOwnCases
      summary: ListOwnCases
      description: Client actif vérifié propriétaire. Compte vérifié, propriétaire seulement.
      x-endpoint-id: API-E73
      x-cu:
      - CU-34
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/DossierClient'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: avancement
        in: query
        schema:
          $ref: '#/components/schemas/Avancement'
      - name: resultat
        in: query
        schema:
          $ref: '#/components/schemas/ResultatTechnique'
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - -recu_le
          - recu_le
          - reference
          - -reference
          default: -recu_le
  /api/v1/portal/repair-cases/{repair_case}:
    get:
      operationId: GetClientPortal
      summary: GetClientPortal
      description: Client actif vérifié propriétaire. Aucun brouillon ni données de coût/tech privé.
      x-endpoint-id: API-E74
      x-cu:
      - CU-34
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/PortailDetail'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
  /api/v1/portal/repair-cases/{repair_case}/quotes:
    get:
      operationId: ListOwnSubmittedVersions
      summary: ListOwnSubmittedVersions
      description: Client actif vérifié propriétaire. Versions effectivement soumises, propriétaire ; historique immuable.
      x-endpoint-id: API-E75
      x-cu:
      - CU-34
      - CU-35
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/Version'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/quote-versions/{version}/document:
    get:
      operationId: GetPrintableQuote
      summary: GetPrintableQuote
      description: G/R ou client actif vérifié propriétaire ; autres droits ouverts. G/R ou C propriétaire vérifié ;
        autres droits fins ouverts et refus par défaut ; soumis uniquement.
      x-endpoint-id: API-E76
      x-cu:
      - CU-35
      x-priority: M
      x-policy-scope: G/R ou client actif vérifié propriétaire ; autres droits ouverts
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            text/html:
              schema:
                type: string
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: version
        in: path
        required: true
        schema: *id001
  /api/v1/payments/{payment}/receipt:
    get:
      operationId: GetReceipt
      summary: GetReceipt
      description: G/R ou client actif vérifié propriétaire ; autres droits ouverts. G/R ou C propriétaire vérifié ;
        reçu corrigé marqué comme tel.
      x-endpoint-id: API-E77
      x-cu:
      - CU-35
      x-priority: M
      x-policy-scope: G/R ou client actif vérifié propriétaire ; autres droits ouverts
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            text/html:
              schema:
                type: string
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: payment
        in: path
        required: true
        schema: *id001
  /api/v1/dashboard:
    get:
      operationId: GetDashboard
      summary: GetDashboard
      description: Gérant actif. KPI candidats ; périodes/population O12 ouvertes.
      x-endpoint-id: API-E78
      x-cu:
      - CU-36
      x-priority: M
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Dashboard'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /api/v1/repair-cases/{repair_case}/status-history:
    get:
      operationId: GetCaseHistory
      summary: GetCaseHistory
      description: Gérant/réceptionniste actifs. Droits fins T ouverts ; GR minimum.
      x-endpoint-id: API-E79
      x-cu:
      - CU-38
      x-priority: S
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/HistoriqueStatut'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/exports/repair-cases:
    get:
      operationId: ExportAuthorizedData
      summary: ExportAuthorizedData
      description: Gérant actif. Facultatif, périmètre G ; limites et format candidat, aucune exportation privée brute.
      x-endpoint-id: API-E81
      x-cu:
      - CU-40
      x-priority: C
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            text/csv:
              schema:
                type: string
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: avancement
        in: query
        schema:
          $ref: '#/components/schemas/Avancement'
      - name: resultat
        in: query
        schema:
          $ref: '#/components/schemas/ResultatTechnique'
  /api/v1/repair-cases/{repair_case}/abandonment-reports:
    post:
      operationId: SignalAbandon
      summary: SignalAbandon
      description: Gérant/réceptionniste actifs. G/R signalent selon matrice ; pas de clôture automatique.
      x-endpoint-id: API-E82
      x-cu:
      - CU-41
      x-priority: S
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Abandon'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Motif'
  /api/v1/repair-cases/{repair_case}/pending-abandonment/decision:
    post:
      operationId: DecideAbandon
      summary: DecideAbandon
      description: Gérant actif. Cible logique signalement courant unique à vérifier ; ambiguïté = conflit, pas de sélection
        BIGINT.
      x-endpoint-id: API-E83
      x-cu:
      - CU-41
      x-priority: S
      x-policy-scope: Gérant actif
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Abandon'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AbandonDecision'
  /api/v1/repair-cases/{repair_case}/cancellation:
    post:
      operationId: CancelRepairCase
      summary: CancelRepairCase
      description: Gérant/réceptionniste actifs. G/R avant début, G seul après ; jamais après succès/clôture.
      x-endpoint-id: API-E84
      x-cu:
      - CU-42
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
        csrfHeader: []
      responses:
        '201':
          description: Nouvel enregistrement confirmé ; Location uniquement si une URI de lecture canonique existe (pas
            de BIGINT).
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Annulation'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '409':
          $ref: '#/components/responses/Error409'
        '419':
          $ref: '#/components/responses/Error419'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/Motif'
  /api/v1/assignable-technicians:
    get:
      operationId: ListAssignableTechnicians
      summary: ListAssignableTechnicians
      description: Gérant/réceptionniste actifs. Techniciens actifs ; disponible signifie admissible à affectation, pas
        disponibilité horaire.
      x-endpoint-id: API-E86
      x-cu:
      - CU-09
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/TechnicienRef'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: q
        in: query
        schema:
          type: string
          minLength: 1
          maxLength: 150
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/quote-versions/{version}:
    get:
      operationId: GetQuoteVersion
      summary: GetQuoteVersion
      description: Gérant/réceptionniste actifs. Version historique ou brouillon, personnel autorisé seulement.
      x-endpoint-id: API-E88
      x-cu:
      - CU-13
      - CU-17
      - CU-35
      x-priority: M
      x-policy-scope: Gérant/réceptionniste actifs
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/Version'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: version
        in: path
        required: true
        schema: *id001
  /api/v1/portal/profile:
    get:
      operationId: GetOwnProfile
      summary: GetOwnProfile
      description: Client actif vérifié propriétaire. Fiche propre uniquement.
      x-endpoint-id: API-E89
      x-cu:
      - CU-34
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    $ref: '#/components/schemas/ProfilClient'
                required:
                - data
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
  /api/v1/portal/devices:
    get:
      operationId: ListOwnDevices
      summary: ListOwnDevices
      description: Client actif vérifié propriétaire. Appareils propres uniquement.
      x-endpoint-id: API-E90
      x-cu:
      - CU-34
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/AppareilClient'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
  /api/v1/portal/repair-cases/{repair_case}/payments:
    get:
      operationId: ListOwnPayments
      summary: ListOwnPayments
      description: Client actif vérifié propriétaire. Paiements historiques propres ; invalidation explicite, aucun coût
        ou preuve interne.
      x-endpoint-id: API-E91
      x-cu:
      - CU-34
      - CU-35
      x-priority: M
      x-policy-scope: Client actif vérifié propriétaire
      security:
      - sessionCookie: []
      responses:
        '200':
          description: Opération confirmée / lecture
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/PaiementClient'
                  meta:
                    $ref: '#/components/schemas/PageMeta'
                required:
                - data
                - meta
                additionalProperties: false
        '400':
          $ref: '#/components/responses/Error400'
        '401':
          $ref: '#/components/responses/Error401'
        '403':
          $ref: '#/components/responses/Error403'
        '404':
          $ref: '#/components/responses/Error404'
        '422':
          $ref: '#/components/responses/Error422'
        '429':
          $ref: '#/components/responses/Error429'
        '500':
          $ref: '#/components/responses/Error500'
        '503':
          $ref: '#/components/responses/Error503'
      parameters:
      - name: repair_case
        in: path
        required: true
        schema: *id001
      - name: page
        in: query
        schema:
          type: integer
          minimum: 1
          default: 1
      - name: per_page
        in: query
        schema:
          type: integer
          minimum: 1
          maximum: 100
          default: 20
      - name: sort
        in: query
        schema:
          type: string
          enum:
          - asc
          - desc
          default: desc
          description: Ordre sur clé métier fixe par collection ; tie-break interne.
components:
  schemas:
    ULID:
      type: string
      pattern: ^[0-7][0-9A-HJKMNP-TV-Z]{25}$
      example: 01ARZ3NDEKTSV4RRFFQ69G5FAV
    Money:
      type: string
      pattern: ^(0|[1-9][0-9]{0,12})\.[0-9]{2}$
      example: '550.00'
      description: MAD non négatif, DECIMAL(15,2). Aucun nombre JSON.
    UnitCost:
      type: string
      pattern: ^(0|[1-9][0-9]{0,12})\.[0-9]{6}$
      example: '110.000000'
    UTC:
      type: string
      format: date-time
      pattern: ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$
      example: '2026-12-08T16:30:00.000000Z'
    Role:
      type: string
      enum:
      - GERANT
      - RECEPTIONNISTE
      - TECHNICIEN
      - GESTIONNAIRE_STOCK
      - CLIENT
    Avancement:
      type: string
      enum:
      - RECU
      - ATTENTE_ACCORD_DIAGNOSTIC
      - DIAGNOSTIC
      - ATTENTE_DEVIS
      - ATTENTE_DECISION
      - ATTENTE_PIECES
      - PRET_TRAVAUX
      - EN_REPARATION
      - SUSPENDU
      - EN_TEST
      - A_RESTITUER
      - ANNULE
      - CLOTURE
    ResultatTechnique:
      type: string
      enum:
      - NON_DETERMINE
      - SUCCES
      - ECHEC
      - NON_REALISE
      - INTERROMPU
    OrigineAction:
      type: string
      enum:
      - MANUELLE
      - AUTOMATIQUE
    DecisionAbandon:
      type: string
      enum:
      - EN_ATTENTE
      - ABANDON_CONFIRME
      - NON_CONFIRME
    ChoixDevis:
      type: string
      enum:
      - ACCEPTE
      - REFUSE
    EtatVersionDevis:
      type: string
      enum:
      - BROUILLON
      - SOUMIS
      - ACCEPTE
      - REFUSE
      - EXPIRE
      - REMPLACE
    TypeLigneDevis:
      type: string
      enum:
      - PIECE
      - MAIN_OEUVRE
      - AUTRE
    EtatIntervention:
      type: string
      enum:
      - PLANIFIEE
      - EN_COURS
      - SUSPENDUE
      - TERMINEE
      - ARRETEE
    ResultatTest:
      type: string
      enum:
      - REUSSI
      - ECHOUE
    TypeEvenementReservation:
      type: string
      enum:
      - RESERVATION
      - LIBERATION
    TypeMouvementStock:
      type: string
      enum:
      - ENTREE
      - SORTIE
      - RETOUR
      - PERTE_EN_STOCK
      - PERTE_APRES_SORTIE
      - AJUSTEMENT_PLUS
      - AJUSTEMENT_MOINS
    NatureFrais:
      type: string
      enum:
      - PIECE
      - MAIN_OEUVRE
      - EXTERNE
      - AUTRE
    EtatFinancier:
      type: string
      enum:
      - NON_FINALISE
      - NON_FACTURABLE
      - A_REGLER
      - REGLE
      - DETTE_ABANDONNEE
    ModePaiement:
      type: string
      enum:
      - ESPECES
    TypeCorrection:
      type: string
      enum:
      - ANNULATION_ERREUR
      - REMBOURSEMENT
    DecisionDette:
      type: string
      enum:
      - MAINTIEN
      - ABANDON_INTEGRAL
    Login:
      type: object
      properties:
        email: &id002
          type: string
          format: email
          maxLength: 254
        mot_de_passe: &id003
          type: string
          minLength: 1
          maxLength: 1024
          writeOnly: true
          description: Politique finale 4.7, limite de transport candidate.
      required:
      - email
      - mot_de_passe
      additionalProperties: false
    Inscription:
      type: object
      properties:
        nom:
          type: string
          minLength: 1
          maxLength: 120
        prenom:
          type: string
          minLength: 1
          maxLength: 120
        email: *id002
        mot_de_passe: *id003
        telephone:
          anyOf:
          - type: string
            minLength: 1
            maxLength: 40
          - type: 'null'
      required:
      - nom
      - prenom
      - email
      - mot_de_passe
      additionalProperties: false
    Verification:
      type: object
      properties:
        jeton:
          type: string
          minLength: 1
          writeOnly: true
      required:
      - jeton
      additionalProperties: false
      description: Jeton opaque, mécanisme/durée/usage unique 4.7. Aucun id de compte fourni.
    CompteInterne:
      type: object
      properties:
        nom:
          type: string
          minLength: 1
          maxLength: 120
        prenom:
          type: string
          minLength: 1
          maxLength: 120
        email: *id002
        mot_de_passe: *id003
        role:
          type: string
          enum:
          - GERANT
          - RECEPTIONNISTE
          - TECHNICIEN
          - GESTIONNAIRE_STOCK
      required:
      - nom
      - prenom
      - email
      - mot_de_passe
      - role
      additionalProperties: false
    ProfilInterne:
      type: object
      properties:
        nom:
          type: string
          minLength: 1
          maxLength: 120
        prenom:
          type: string
          minLength: 1
          maxLength: 120
      required: []
      additionalProperties: false
    Activite:
      type: object
      properties:
        actif: *id004
      required:
      - actif
      additionalProperties: false
    ClientInput:
      type: object
      properties: &id005
        nom: &id014
          type: string
          minLength: 1
          maxLength: 120
        prenom: &id015
          type: string
          minLength: 1
          maxLength: 120
        telephone: &id016
          anyOf:
          - type: string
            minLength: 1
            maxLength: 40
          - type: 'null'
        email_contact: &id017
          anyOf:
          - *id002
          - type: 'null'
      required:
      - nom
      - prenom
      additionalProperties: false
    ClientPatch:
      type: object
      properties: *id005
      required: []
      additionalProperties: false
    AppareilInput:
      type: object
      properties:
        designation: &id006
          type: string
          minLength: 1
          maxLength: 180
        marque: &id007
          anyOf:
          - type: string
            minLength: 1
            maxLength: 120
          - type: 'null'
        modele: &id008
          anyOf:
          - type: string
            minLength: 1
            maxLength: 120
          - type: 'null'
        numero_serie: &id009
          anyOf:
          - type: string
            minLength: 1
            maxLength: 120
          - type: 'null'
        client_id: *id001
        categorie_id: *id001
      required:
      - designation
      - client_id
      - categorie_id
      additionalProperties: false
    AppareilPatch:
      type: object
      properties:
        designation: *id006
        marque: *id007
        modele: *id008
        numero_serie: *id009
        categorie_id: *id001
      required: []
      additionalProperties: false
    DossierInput:
      type: object
      properties:
        appareil_id: *id001
        motif_depot: &id010
          type: string
          minLength: 1
          maxLength: 10000
      required:
      - appareil_id
      - motif_depot
      additionalProperties: false
    AffectationInput:
      type: object
      properties:
        technicien_id: *id001
      required:
      - technicien_id
      additionalProperties: false
    Motif:
      type: object
      properties:
        motif: *id010
      required:
      - motif
      additionalProperties: false
    TarifInput:
      type: object
      properties:
        montant: &id011
          $ref: '#/components/schemas/Money'
      required:
      - montant
      additionalProperties: false
      description: Strictement positif, gardes serveur.
    Consentement:
      type: object
      properties:
        version_conditions:
          type: string
          minLength: 1
          maxLength: 128
        montant_presente: *id011
      required:
      - version_conditions
      - montant_presente
      additionalProperties: false
      description: Référence des conditions et montant exact présenté ; signature et horloge déterminées serveur ; format
        preuve 4.7.
    DiagnosticConclusion:
      type: object
      properties:
        constats: *id010
        conclusion: *id010
      required:
      - constats
      - conclusion
      additionalProperties: false
    Investigation:
      type: object
      properties:
        constats: *id010
        conclusion_complementaire:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - constats
      additionalProperties: false
    LigneInput:
      type: object
      properties:
        type:
          $ref: '#/components/schemas/TypeLigneDevis'
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        prix_unitaire: *id011
        piece_id:
          anyOf:
          - *id001
          - type: 'null'
      required:
      - type
      - libelle
      - quantite
      - prix_unitaire
      additionalProperties: false
    BrouillonInput:
      type: object
      properties:
        lignes:
          type: array
          items:
            $ref: '#/components/schemas/LigneInput'
      required:
      - lignes
      additionalProperties: false
    RevisionInput:
      type: object
      properties:
        lignes:
          type: array
          items:
            $ref: '#/components/schemas/LigneInput'
        motif: *id010
      required:
      - lignes
      - motif
      additionalProperties: false
    RemiseInput:
      type: object
      properties:
        remise: *id011
      required:
      - remise
      additionalProperties: false
    DecisionInput:
      type: object
      properties:
        choix:
          $ref: '#/components/schemas/ChoixDevis'
      required:
      - choix
      additionalProperties: false
    ValiditeInput:
      type: object
      properties:
        duree_validite_devis_jours:
          type: integer
          minimum: 1
          maximum: 4294967295
      required:
      - duree_validite_devis_jours
      additionalProperties: false
    DemandeInput:
      type: object
      properties:
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        motif:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - piece_id
      - quantite
      additionalProperties: false
    ReserveInput:
      type: object
      properties:
        version_id: *id001
      required:
      - version_id
      additionalProperties: false
    LiberationInput:
      type: object
      properties:
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        motif: *id010
      required:
      - quantite
      - motif
      additionalProperties: false
    PieceInput:
      type: object
      properties:
        reference:
          type: string
          minLength: 1
          maxLength: 64
        designation:
          type: string
          minLength: 1
          maxLength: 180
        seuil_minimal:
          type: integer
          minimum: 0
          maximum: 4294967295
      required:
      - reference
      - designation
      - seuil_minimal
      additionalProperties: false
    PiecePatch:
      type: object
      properties:
        designation:
          type: string
          minLength: 1
          maxLength: 180
        seuil_minimal:
          type: integer
          minimum: 0
          maximum: 4294967295
      required: []
      additionalProperties: false
    Mouvement_ENTREE:
      type: object
      properties:
        type:
          const: ENTREE
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        cout_unitaire_entree: &id012
          $ref: '#/components/schemas/UnitCost'
        motif: *id010
      required:
      - type
      - piece_id
      - quantite
      - cout_unitaire_entree
      - motif
      additionalProperties: false
    Mouvement_SORTIE:
      type: object
      properties:
        type:
          const: SORTIE
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        reservation_id: *id001
        intervention_id: *id001
        dossier_id: *id001
      required:
      - type
      - piece_id
      - quantite
      - reservation_id
      - intervention_id
      - dossier_id
      additionalProperties: false
    Mouvement_RETOUR:
      type: object
      properties:
        type:
          const: RETOUR
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        sortie_origine_id: *id001
        motif: *id010
      required:
      - type
      - piece_id
      - quantite
      - sortie_origine_id
      - motif
      additionalProperties: false
    Mouvement_PERTE_EN_STOCK:
      type: object
      properties:
        type:
          const: PERTE_EN_STOCK
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        motif: *id010
      required:
      - type
      - piece_id
      - quantite
      - motif
      additionalProperties: false
    Mouvement_PERTE_APRES_SORTIE:
      type: object
      properties:
        type:
          const: PERTE_APRES_SORTIE
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        sortie_origine_id: *id001
        motif: *id010
      required:
      - type
      - piece_id
      - quantite
      - sortie_origine_id
      - motif
      additionalProperties: false
    Mouvement_AJUSTEMENT_PLUS:
      type: object
      properties:
        type:
          const: AJUSTEMENT_PLUS
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        cout_unitaire_entree: *id012
        motif: *id010
      required:
      - type
      - piece_id
      - quantite
      - cout_unitaire_entree
      - motif
      additionalProperties: false
    Mouvement_AJUSTEMENT_MOINS:
      type: object
      properties:
        type:
          const: AJUSTEMENT_MOINS
        piece_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        motif: *id010
      required:
      - type
      - piece_id
      - quantite
      - motif
      additionalProperties: false
    MouvementInput:
      oneOf:
      - $ref: '#/components/schemas/Mouvement_ENTREE'
      - $ref: '#/components/schemas/Mouvement_SORTIE'
      - $ref: '#/components/schemas/Mouvement_RETOUR'
      - $ref: '#/components/schemas/Mouvement_PERTE_EN_STOCK'
      - $ref: '#/components/schemas/Mouvement_PERTE_APRES_SORTIE'
      - $ref: '#/components/schemas/Mouvement_AJUSTEMENT_PLUS'
      - $ref: '#/components/schemas/Mouvement_AJUSTEMENT_MOINS'
      description: Contrôles de correspondance, quantité nette, preuves et coût historique dans TX12 ; pas de coût de
        sortie déclaré.
    PlanInput:
      type: object
      properties:
        version_id: *id001
      required:
      - version_id
      additionalProperties: false
    InterventionFin:
      type: object
      properties:
        operations_realisees: *id010
        observations:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - operations_realisees
      additionalProperties: false
    TestInput:
      type: object
      properties:
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        resultat:
          $ref: '#/components/schemas/ResultatTest'
        observations:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - libelle
      - resultat
      additionalProperties: false
    IssueInput:
      type: object
      properties:
        resultat:
          type: string
          enum:
          - SUCCES
          - ECHEC
      required:
      - resultat
      additionalProperties: false
      description: Conclusion technique proposée par T ; serveur exige tests requis pour succès.
    PreuveRef:
      type: object
      properties:
        reference:
          type: string
          minLength: 1
          maxLength: 255
      required:
      - reference
      additionalProperties: false
      description: Référence opaque candidate ; stockage, upload, format et vérification 4.7 non définis.
    Frais_PIECE:
      type: object
      properties:
        nature:
          const: PIECE
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        version_id: *id001
        justificatif: &id013
          $ref: '#/components/schemas/PreuveRef'
        preuve_autorisation: *id013
        sortie_id: *id001
        quantite_imputee:
          type: integer
          minimum: 1
          maximum: 4294967295
      required:
      - nature
      - libelle
      - version_id
      - justificatif
      - preuve_autorisation
      - sortie_id
      - quantite_imputee
      additionalProperties: false
    Frais_MAIN_OEUVRE:
      type: object
      properties:
        nature:
          const: MAIN_OEUVRE
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        version_id: *id001
        justificatif: *id013
        preuve_autorisation: *id013
        duree_minutes:
          type: integer
          minimum: 1
          maximum: 4294967295
        reference_taux_autorise:
          type: string
          minLength: 1
          maxLength: 255
      required:
      - nature
      - libelle
      - version_id
      - justificatif
      - preuve_autorisation
      - duree_minutes
      - reference_taux_autorise
      additionalProperties: false
    Frais_EXTERNE:
      type: object
      properties:
        nature:
          const: EXTERNE
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        version_id: *id001
        justificatif: *id013
        preuve_autorisation: *id013
        montant_declare: *id011
      required:
      - nature
      - libelle
      - version_id
      - justificatif
      - preuve_autorisation
      - montant_declare
      additionalProperties: false
    Frais_AUTRE:
      type: object
      properties:
        nature:
          const: AUTRE
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        version_id: *id001
        justificatif: *id013
        preuve_autorisation: *id013
        montant_declare: *id011
      required:
      - nature
      - libelle
      - version_id
      - justificatif
      - preuve_autorisation
      - montant_declare
      additionalProperties: false
    FraisInput:
      oneOf:
      - $ref: '#/components/schemas/Frais_PIECE'
      - $ref: '#/components/schemas/Frais_MAIN_OEUVRE'
      - $ref: '#/components/schemas/Frais_EXTERNE'
      - $ref: '#/components/schemas/Frais_AUTRE'
      description: Le diagnostic réalisé est calculé séparément ; aucun taux libre ni montant final imposé. Référence
        du taux / preuve et données avant début restent à arbitrer.
    RectificationInput:
      type: object
      properties:
        motif: *id010
        justificatifs:
          type: array
          items: *id013
      required:
      - motif
      - justificatifs
      additionalProperties: false
      description: Recalcul depuis les faits autorisés, pas de montant final libre. Format preuve 4.7.
    PaiementInput:
      type: object
      properties:
        montant_recu: *id011
        confirmation_encaissement:
          const: true
      required:
      - montant_recu
      - confirmation_encaissement
      additionalProperties: false
      description: Déclaration du geste réel ; solde exact positif et mode ESPECES contrôlés serveur.
    CorrectionErreur:
      type: object
      properties:
        type:
          const: ANNULATION_ERREUR
        motif: *id010
      required:
      - type
      - motif
      additionalProperties: false
    RemboursementInput:
      type: object
      properties:
        type:
          const: REMBOURSEMENT
        motif: *id010
        decision_dette:
          $ref: '#/components/schemas/DecisionDette'
        confirmation_remboursement:
          const: true
        preuve: *id013
      required:
      - type
      - motif
      - decision_dette
      - confirmation_remboursement
      - preuve
      additionalProperties: false
    CorrectionInput:
      oneOf:
      - $ref: '#/components/schemas/CorrectionErreur'
      - $ref: '#/components/schemas/RemboursementInput'
    RestitutionInput:
      type: object
      properties:
        confirmation_remise:
          const: true
      required:
      - confirmation_remise
      additionalProperties: false
    AbandonDecision:
      type: object
      properties:
        decision:
          type: string
          enum:
          - ABANDON_CONFIRME
          - NON_CONFIRME
        motif: *id010
      required:
      - decision
      - motif
      additionalProperties: false
    Compte:
      type: object
      properties:
        id: *id001
        nom:
          type: string
          minLength: 1
          maxLength: 120
        prenom:
          type: string
          minLength: 1
          maxLength: 120
        email: *id002
        role:
          $ref: '#/components/schemas/Role'
        actif: *id004
        email_verifie_le:
          anyOf:
          - &id018
            $ref: '#/components/schemas/UTC'
          - type: 'null'
      required:
      - id
      - nom
      - prenom
      - email
      - role
      - actif
      - email_verifie_le
      additionalProperties: false
    Client:
      type: object
      properties:
        id: *id001
        nom: *id014
        prenom: *id015
        telephone: *id016
        email_contact: *id017
        compte_verifie_actif: *id004
      required:
      - id
      - nom
      - prenom
      - compte_verifie_actif
      additionalProperties: false
    Categorie:
      type: object
      properties:
        id: *id001
        libelle:
          type: string
          minLength: 1
          maxLength: 150
      required:
      - id
      - libelle
      additionalProperties: false
    Appareil:
      type: object
      properties:
        id: *id001
        designation: *id006
        marque: *id007
        modele: *id008
        numero_serie: *id009
        client_id: *id001
        categorie_id: *id001
      required:
      - id
      - designation
      - client_id
      - categorie_id
      additionalProperties: false
    Dossier:
      type: object
      properties:
        id: *id001
        reference:
          type: string
          minLength: 1
          maxLength: 64
        appareil_id: *id001
        recu_le: *id018
        avancement:
          $ref: '#/components/schemas/Avancement'
        resultat:
          $ref: '#/components/schemas/ResultatTechnique'
        technicien_id:
          anyOf:
          - *id001
          - type: 'null'
        motif_depot: *id010
      required:
      - id
      - reference
      - appareil_id
      - recu_le
      - avancement
      - resultat
      - technicien_id
      - motif_depot
      additionalProperties: false
    DossierClient:
      type: object
      properties:
        id: *id001
        reference:
          type: string
          minLength: 1
          maxLength: 64
        recu_le: *id018
        avancement:
          $ref: '#/components/schemas/Avancement'
        resultat:
          $ref: '#/components/schemas/ResultatTechnique'
        designation_appareil:
          type: string
          minLength: 1
          maxLength: 180
      required:
      - id
      - reference
      - recu_le
      - avancement
      - resultat
      - designation_appareil
      additionalProperties: false
    Affectation:
      type: object
      properties:
        dossier_id: *id001
        technicien_id: *id001
        affecte_le: *id018
      required:
      - dossier_id
      - technicien_id
      - affecte_le
      additionalProperties: false
    Tarif:
      type: object
      properties:
        categorie_id: *id001
        montant: *id011
        modifie_le: *id018
      required:
      - categorie_id
      - montant
      - modifie_le
      additionalProperties: false
    ConditionsDiagnostic:
      type: object
      properties:
        dossier_id: *id001
        montant_presente: *id011
        version_conditions:
          type: string
          minLength: 1
          maxLength: 128
        accord_deja_donne: *id004
      required:
      - dossier_id
      - montant_presente
      - version_conditions
      - accord_deja_donne
      additionalProperties: false
    Accord:
      type: object
      properties:
        id: *id001
        dossier_id: *id001
        montant_accepte: *id011
        accepte_le: *id018
        version_conditions:
          type: string
          minLength: 1
          maxLength: 128
      required:
      - id
      - dossier_id
      - montant_accepte
      - accepte_le
      - version_conditions
      additionalProperties: false
    Diagnostic:
      type: object
      properties:
        id: *id001
        dossier_id: *id001
        commence_le:
          anyOf:
          - *id018
          - type: 'null'
        realise_le:
          anyOf:
          - *id018
          - type: 'null'
        constats:
          anyOf:
          - *id010
          - type: 'null'
        conclusion:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - id
      - dossier_id
      - commence_le
      - realise_le
      - constats
      - conclusion
      additionalProperties: false
    InvestigationResult:
      type: object
      properties:
        diagnostic_id: *id001
        survenu_le: *id018
        constats: *id010
        conclusion_complementaire:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - diagnostic_id
      - survenu_le
      - constats
      - conclusion_complementaire
      additionalProperties: false
    Ligne:
      type: object
      properties:
        type:
          $ref: '#/components/schemas/TypeLigneDevis'
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        prix_unitaire: *id011
        montant: *id011
      required:
      - type
      - libelle
      - quantite
      - prix_unitaire
      - montant
      additionalProperties: false
    Version:
      type: object
      properties:
        id: *id001
        devis_id: *id001
        numero:
          type: integer
          minimum: 1
          maximum: 4294967295
        etat:
          $ref: '#/components/schemas/EtatVersionDevis'
        montant_diagnostic: *id011
        remise: *id011
        total: *id011
        lignes:
          type: array
          items:
            $ref: '#/components/schemas/Ligne'
        soumise_le:
          anyOf:
          - *id018
          - type: 'null'
        expire_le:
          anyOf:
          - *id018
          - type: 'null'
        decision:
          anyOf:
          - $ref: '#/components/schemas/ChoixDevis'
          - type: 'null'
        decide_le:
          anyOf:
          - *id018
          - type: 'null'
      required:
      - id
      - devis_id
      - numero
      - etat
      - montant_diagnostic
      - remise
      - total
      - lignes
      - soumise_le
      - expire_le
      - decision
      - decide_le
      additionalProperties: false
    Devis:
      type: object
      properties:
        id: *id001
        reference:
          type: string
          minLength: 1
          maxLength: 64
        version_en_vigueur:
          $ref: '#/components/schemas/Version'
        derniere_acceptee_id:
          anyOf:
          - *id001
          - type: 'null'
      required:
      - id
      - reference
      - version_en_vigueur
      - derniere_acceptee_id
      additionalProperties: false
    DecisionResult:
      type: object
      properties:
        version_id: *id001
        choix:
          $ref: '#/components/schemas/ChoixDevis'
        decide_le: *id018
        avancement:
          $ref: '#/components/schemas/Avancement'
        reservation:
          type: string
          enum:
          - COMPLETE
          - INSUFFISANTE
          - NON_APPLICABLE
          description: Résultat API de la tentative, pas un nouvel état métier.
      required:
      - version_id
      - choix
      - decide_le
      - avancement
      - reservation
      additionalProperties: false
    Settings:
      type: object
      properties:
        duree_validite_devis_jours:
          type: integer
          minimum: 1
          maximum: 4294967295
        duree_reservation_secondes:
          anyOf:
          - type: integer
            minimum: 1
            maximum: 4294967295
          - type: 'null'
      required:
      - duree_validite_devis_jours
      - duree_reservation_secondes
      additionalProperties: false
    Piece:
      type: object
      properties:
        id: *id001
        reference:
          type: string
          minLength: 1
          maxLength: 64
        designation:
          type: string
          minLength: 1
          maxLength: 180
        seuil_minimal:
          type: integer
          minimum: 0
          maximum: 4294967295
        stock_physique:
          type: integer
          minimum: 0
          maximum: 4294967295
        stock_reserve:
          type: integer
          minimum: 0
          maximum: 4294967295
        stock_disponible:
          type: integer
          minimum: 0
          maximum: 4294967295
        cump: *id012
      required:
      - id
      - reference
      - designation
      - seuil_minimal
      - stock_physique
      - stock_reserve
      - stock_disponible
      - cump
      additionalProperties: false
    PieceLimitée:
      type: object
      properties:
        id: *id001
        reference:
          type: string
          minLength: 1
          maxLength: 64
        designation:
          type: string
          minLength: 1
          maxLength: 180
      required:
      - id
      - reference
      - designation
      additionalProperties: false
    Demande:
      type: object
      properties:
        id: *id001
        piece_id: *id001
        dossier_id: *id001
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        demandee_le: *id018
      required:
      - id
      - piece_id
      - dossier_id
      - quantite
      - demandee_le
      additionalProperties: false
    Reservation:
      type: object
      properties:
        id: *id001
        piece_id: *id001
        dossier_id: *id001
        version_id: *id001
        quantite_initiale:
          type: integer
          minimum: 1
          maximum: 4294967295
        quantite_restante:
          type: integer
          minimum: 0
          maximum: 4294967295
        expire_le:
          anyOf:
          - *id018
          - type: 'null'
      required:
      - id
      - piece_id
      - dossier_id
      - version_id
      - quantite_initiale
      - quantite_restante
      - expire_le
      additionalProperties: false
    ReservationResult:
      type: object
      properties:
        dossier_id: *id001
        avancement:
          $ref: '#/components/schemas/Avancement'
        resultat_reservation:
          type: string
          enum:
          - COMPLETE
          - INSUFFISANTE
        reservations:
          type: array
          items:
            $ref: '#/components/schemas/Reservation'
      required:
      - dossier_id
      - avancement
      - resultat_reservation
      - reservations
      additionalProperties: false
    Mouvement:
      type: object
      properties:
        id: *id001
        piece_id: *id001
        type:
          $ref: '#/components/schemas/TypeMouvementStock'
        quantite:
          type: integer
          minimum: 1
          maximum: 4294967295
        cout_unitaire_historique:
          anyOf:
          - *id012
          - type: 'null'
        date_mouvement: *id018
        sortie_origine_id:
          anyOf:
          - *id001
          - type: 'null'
        responsable_id: *id001
        motif:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - id
      - piece_id
      - type
      - quantite
      - cout_unitaire_historique
      - date_mouvement
      - sortie_origine_id
      - responsable_id
      - motif
      additionalProperties: false
    Intervention:
      type: object
      properties:
        id: *id001
        dossier_id: *id001
        version_id: *id001
        etat:
          $ref: '#/components/schemas/EtatIntervention'
        debut_le:
          anyOf:
          - *id018
          - type: 'null'
        fin_le:
          anyOf:
          - *id018
          - type: 'null'
        operations_realisees:
          anyOf:
          - *id010
          - type: 'null'
        observations:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - id
      - dossier_id
      - version_id
      - etat
      - debut_le
      - fin_le
      - operations_realisees
      - observations
      additionalProperties: false
    Test:
      type: object
      properties:
        intervention_id: *id001
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        resultat:
          $ref: '#/components/schemas/ResultatTest'
        realise_le: *id018
        observations:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - intervention_id
      - libelle
      - resultat
      - realise_le
      - observations
      additionalProperties: false
    Frais:
      type: object
      properties:
        id: *id001
        nature:
          $ref: '#/components/schemas/NatureFrais'
        libelle:
          type: string
          minLength: 1
          maxLength: 255
        montant: *id011
        dossier_id: *id001
        version_id: *id001
      required:
      - id
      - nature
      - libelle
      - montant
      - dossier_id
      - version_id
      additionalProperties: false
    Finance:
      type: object
      properties:
        id: *id001
        dossier_id: *id001
        montant_final: *id011
        solde_exigible: *id011
        encaissement_net: *id011
        dette_abandonnee: *id011
        etat:
          $ref: '#/components/schemas/EtatFinancier'
        finalise_le: *id018
        rectification_possible: *id004
      required:
      - id
      - dossier_id
      - montant_final
      - solde_exigible
      - encaissement_net
      - dette_abandonnee
      - etat
      - finalise_le
      - rectification_possible
      additionalProperties: false
      description: G/R ; rectification_possible spécifique acteur, pas un état métier.
    FinanceClient:
      type: object
      properties:
        etat:
          $ref: '#/components/schemas/EtatFinancier'
        montant_final:
          anyOf:
          - *id011
          - type: 'null'
        solde_exigible:
          anyOf:
          - *id011
          - type: 'null'
      required:
      - etat
      - montant_final
      - solde_exigible
      additionalProperties: false
    Paiement:
      type: object
      properties:
        id: *id001
        montant: *id011
        mode:
          $ref: '#/components/schemas/ModePaiement'
        encaisse_le: *id018
        reference_recu:
          type: string
          minLength: 1
          maxLength: 64
        invalide_le:
          anyOf:
          - *id018
          - type: 'null'
      required:
      - id
      - montant
      - mode
      - encaisse_le
      - reference_recu
      - invalide_le
      additionalProperties: false
    Correction:
      type: object
      properties:
        id: *id001
        paiement_id: *id001
        type:
          $ref: '#/components/schemas/TypeCorrection'
        montant: *id011
        decision_dette:
          anyOf:
          - $ref: '#/components/schemas/DecisionDette'
          - type: 'null'
        corrige_le: *id018
        motif: *id010
      required:
      - id
      - paiement_id
      - type
      - montant
      - decision_dette
      - corrige_le
      - motif
      additionalProperties: false
    Rectification:
      type: object
      properties:
        id: *id001
        ancien_montant: *id011
        nouveau_montant: *id011
        rectifie_le: *id018
        motif: *id010
      required:
      - id
      - ancien_montant
      - nouveau_montant
      - rectifie_le
      - motif
      additionalProperties: false
    FinanceHistorique:
      type: object
      properties:
        situation:
          anyOf:
          - $ref: '#/components/schemas/Finance'
          - type: 'null'
        paiements:
          type: array
          items:
            $ref: '#/components/schemas/Paiement'
        corrections:
          type: array
          items:
            $ref: '#/components/schemas/Correction'
        rectifications:
          type: array
          items:
            $ref: '#/components/schemas/Rectification'
      required:
      - situation
      - paiements
      - corrections
      - rectifications
      additionalProperties: false
    PortailDetail:
      type: object
      properties:
        dossier:
          $ref: '#/components/schemas/DossierClient'
        finance:
          $ref: '#/components/schemas/FinanceClient'
        devis_soumis:
          anyOf:
          - $ref: '#/components/schemas/Version'
          - type: 'null'
        paiements:
          type: array
          items:
            $ref: '#/components/schemas/PaiementClient'
      required:
      - dossier
      - finance
      - devis_soumis
      - paiements
      additionalProperties: false
      description: Version commerciale présentée au client, jamais brouillon non soumis ni coûts CUMP.
    HistoriqueStatut:
      type: object
      properties:
        avant:
          $ref: '#/components/schemas/Avancement'
        apres:
          $ref: '#/components/schemas/Avancement'
        resultat_avant:
          $ref: '#/components/schemas/ResultatTechnique'
        resultat_apres:
          $ref: '#/components/schemas/ResultatTechnique'
        survenu_le: *id018
        origine:
          $ref: '#/components/schemas/OrigineAction'
        auteur_id:
          anyOf:
          - *id001
          - type: 'null'
        motif:
          anyOf:
          - *id010
          - type: 'null'
      required:
      - avant
      - apres
      - resultat_avant
      - resultat_apres
      - survenu_le
      - origine
      - auteur_id
      - motif
      additionalProperties: false
    Abandon:
      type: object
      properties:
        dossier_id: *id001
        decision:
          $ref: '#/components/schemas/DecisionAbandon'
        signale_le: *id018
        decide_le:
          anyOf:
          - *id018
          - type: 'null'
      required:
      - dossier_id
      - decision
      - signale_le
      - decide_le
      additionalProperties: false
    Restitution:
      type: object
      properties:
        dossier_id: *id001
        restitue_le: *id018
        resultat_conserve:
          $ref: '#/components/schemas/ResultatTechnique'
        avancement:
          const: CLOTURE
      required:
      - dossier_id
      - restitue_le
      - resultat_conserve
      - avancement
      additionalProperties: false
    Annulation:
      type: object
      properties:
        dossier_id: *id001
        annule_le: *id018
        resultat_au_moment:
          $ref: '#/components/schemas/ResultatTechnique'
        avancement:
          const: ANNULE
      required:
      - dossier_id
      - annule_le
      - resultat_au_moment
      - avancement
      additionalProperties: false
    Dashboard:
      type: object
      properties:
        dossiers_ouverts:
          type: integer
          minimum: 0
          maximum: 4294967295
        succes_techniques:
          type: integer
          minimum: 0
          maximum: 4294967295
        encaissement_net: *id011
        dette_exigible: *id011
      required:
      - dossiers_ouverts
      - succes_techniques
      - encaissement_net
      - dette_exigible
      additionalProperties: false
      description: KPI candidats, population/périodes/traitement des corrections O12 à préciser ; pas de seuil métier
        fixé.
    PageMeta:
      type: object
      properties:
        page:
          type: integer
          minimum: 1
          maximum: 4294967295
        per_page:
          type: integer
          minimum: 1
          maximum: 100
        total:
          type: integer
          minimum: 0
          maximum: 4294967295
        last_page:
          type: integer
          minimum: 1
          maximum: 4294967295
      required:
      - page
      - per_page
      - total
      - last_page
      additionalProperties: false
    Problem:
      type: object
      properties:
        type:
          type: string
          format: uri-reference
        title:
          type: string
          minLength: 1
          maxLength: 200
        status:
          type: integer
          minimum: 400
          maximum: 599
        code:
          type: string
          minLength: 1
          maxLength: 64
        detail:
          type: string
          minLength: 1
          maxLength: 1000
        instance:
          type: string
          format: uri-reference
        request_id:
          type: string
          minLength: 1
          maxLength: 128
        errors:
          type: object
          additionalProperties:
            type: array
            items:
              type: string
              minLength: 1
              maxLength: 500
      required:
      - type
      - title
      - status
      - code
      - detail
      - request_id
      additionalProperties: false
    TechnicienRef:
      type: object
      properties:
        id: *id001
        nom:
          type: string
          minLength: 1
          maxLength: 120
        prenom:
          type: string
          minLength: 1
          maxLength: 120
      required:
      - id
      - nom
      - prenom
      additionalProperties: false
    AppareilClient:
      type: object
      properties:
        id: *id001
        designation:
          type: string
          minLength: 1
          maxLength: 180
        marque:
          anyOf:
          - type: string
            minLength: 1
            maxLength: 120
          - type: 'null'
        modele:
          anyOf:
          - type: string
            minLength: 1
            maxLength: 120
          - type: 'null'
        numero_serie:
          anyOf:
          - type: string
            minLength: 1
            maxLength: 120
          - type: 'null'
        categorie_id: *id001
      required:
      - id
      - designation
      - marque
      - modele
      - numero_serie
      - categorie_id
      additionalProperties: false
    ProfilClient:
      type: object
      properties:
        id: *id001
        nom:
          type: string
          minLength: 1
          maxLength: 120
        prenom:
          type: string
          minLength: 1
          maxLength: 120
        telephone:
          anyOf:
          - type: string
            minLength: 1
            maxLength: 40
          - type: 'null'
        email_contact:
          anyOf:
          - *id002
          - type: 'null'
      required:
      - id
      - nom
      - prenom
      - telephone
      - email_contact
      additionalProperties: false
    PaiementClient:
      type: object
      properties:
        id: *id001
        montant: *id011
        mode:
          $ref: '#/components/schemas/ModePaiement'
        encaisse_le: *id018
        reference_recu:
          type: string
          minLength: 1
          maxLength: 64
        invalide_le:
          anyOf:
          - *id018
          - type: 'null'
      required:
      - id
      - montant
      - mode
      - encaisse_le
      - reference_recu
      - invalide_le
      additionalProperties: false
  securitySchemes:
    sessionCookie:
      type: apiKey
      in: cookie
      name: laravel_session
      description: Nom de cookie candidat, configuration 4.7. Sanctum SPA, pas de Bearer JWT.
    csrfHeader:
      type: apiKey
      in: header
      name: X-XSRF-TOKEN
      description: Valeur XSRF-TOKEN décodée, fournie par Axios ; mécanisme Laravel.
  responses:
    Error400:
      description: JSON malformé ou requête syntaxiquement invalide
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error403:
      description: Droit, activité ou vérification insuffisants
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error404:
      description: Ressource inexistante ou hors périmètre confidentiel
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error429:
      description: Limitation de débit ; seuils à définir
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error500:
      description: Erreur technique non détaillée
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error503:
      description: Service indisponible
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error401:
      description: Session absente/expirée ou identifiants invalides
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error409:
      description: Conflit état, version, unicité ou garde métier
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error419:
      description: CSRF/session non valide (convention Laravel non standard)
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
    Error422:
      description: Données invalides (forme, domaine, champs interdits)
      content:
        application/problem+json:
          schema:
            $ref: '#/components/schemas/Problem'
```


---

## Original file: `docs/04-architecture/backend-design/01-modeles-eloquent.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/01-modeles-eloquent.md)

# Catalogue Eloquent — v0.15
Base : [d326ed0](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0) · [MLD](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/04-architecture/database-design/01-mld.md) · [AS](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/04-architecture/database-design/04-cles-index-contraintes.md).

31 modèles candidats : 30 métier et JournalTechnique. Les noms de table explicites évitent l'inflexion anglaise de Laravel. PK id incrémentale sauf ParametresAtelier ; public_id ULID uniquement sur les ressources ayant la colonne du MPD. Route binding explicite sur public_id pour ressources publiques, pas sur id interne ; autorisation obligatoire. Les clés composites de BD-05 sont des contraintes SQL, pas des PK Eloquent composites. Les relations Eloquent simples n'assurent pas seules la cohérence des FK composites.

Pas de created_at/updated_at implicites si absents du MPD : désactiver timestamps conventionnels et renseigner explicitement les instants métier UTC au serveur ; format de persistance microsecondes à tester. Modèles typés : enums PHP pour domaines persistés, immutable_datetime pour événements, bool/int pour booléens/quantités, Value Objects Money et UnitCost validés (BK-10/D38-A–B) ; pas de float. Projections EtatVersionDevis, EtatFinancier via services de lecture ; champs générés jamais dans assignation. Attributs sensibles exclus des Resources. Pas de SoftDeletes universel, ni de update/delete générique des historiques. Mass assignment par liste explicite et DTO ; aucun role, auteur, état, coût, timestamp de preuve ou total accepté du client comme source d'autorité. Modèle Utilisateur adapte provider, champ hash et email_verifie_le aux contrats Laravel ; détails en 4.7. Ne pas activer HasUlids sur PK id par inadvertance : génération de public_id seulement. Eager loading et projections sélectionnées ; éviter serialization d'objets Eloquent directement et N+1. Relations inverses listées comme contrat de conception, à implémenter seulement si utilisées.

| Module | Modèle | Table | ULID | Responsabilité | Casts particuliers |
| --- | --- | --- | --- | --- | --- |
| Identity | Utilisateur | utilisateurs | oui | Authenticatable, rôle, actif, vérification email ; hash masqué | role:Role, actif:bool, email_verifie_le:immutable_datetime |
| Reception | Client | clients | oui | Compte facultatif ; fiche historique non rattachable automatiquement | — |
| Reception | CategorieAppareil | categories_appareil | oui | Catégorie et tarif courant | — |
| Reception | Appareil | appareils | oui | Propriété historique | — |
| Dossiers | DossierReparation | dossiers_reparation | oui | État technique et avancement distincts ; garde active générée | avancement:Avancement, resultat:ResultatTechnique |
| Dossiers | AffectationTechnicien | affectations_technicien | non | Une affectation immuable par dossier | affecte_le:immutable_datetime |
| Dossiers | HistoriqueStatut | historiques_statut | non | Append-only ; transition et acteur | avant/apres:Avancement, resultat_avant/apres:ResultatTechnique, origine:OrigineAction |
| Dossiers | Annulation | annulations | non | Événement unique et motif ; pas de réouverture | role_auteur_au_moment:Role, resultat_au_moment:ResultatTechnique, travaux_commences:bool |
| Dossiers | Abandon | abandons | non | Signalement puis décision G ; pas de suppression physique | decision:DecisionAbandon |
| Dossiers | Restitution | restitutions | non | Événement unique, solde snapshot zéro | resultat_conserve:ResultatTechnique, solde_au_moment:Money |
| Diagnostic | TarifDiagnostic | tarifs_diagnostic | non | Tarif courant par catégorie ; pas de réécriture des accords | montant:Money |
| Diagnostic | AccordDiagnostic | accords_diagnostic | oui | Snapshot du tarif et preuve du propriétaire, append-only | montant_accepte:Money |
| Diagnostic | Diagnostic | diagnostics | oui | Diagnostic logique unique ; constats initiaux historiques | commence_le/realise_le:immutable_datetime |
| Quotes | Devis | devis | oui | Un devis logique par dossier | — |
| Quotes | VersionDevis | versions_devis | oui | Contenu figé dès soumission ; état dérivé et garde courante | montant_diagnostic/remise:Money |
| Quotes | LigneDevis | lignes_devis | non | Quantité entière et prix snapshot, figé après soumission | type:TypeLigneDevis, prix_unitaire:Money |
| Quotes | DecisionDevis | decisions_devis | non | Une décision propriétaire par version, append-only | choix:ChoixDevis |
| Stock | Piece | pieces | oui | Physique/réservé matérialisés ; disponible généré | cump:UnitCost, quantités:int |
| Stock | DemandePiece | demandes_piece | oui | Besoins exprimés, pas réservation | quantite:int |
| Stock | ReservationStock | reservations_stock | oui | Réserve initiale et validité ; restant dérivé | quantite_initiale:int |
| Stock | EvenementReservation | evenements_reservation | non | Journal des réserves/libérations | type:TypeEvenementReservation, origine:OrigineAction |
| Stock | MouvementStock | mouvements_stock | oui | Historique physique/valorisation, origine retour/perte | type:TypeMouvementStock, cout_unitaire_historique:UnitCost? |
| Interventions | Intervention | interventions | oui | Tentatives, état, début effectif ; jamais réouvrir terminal | etat:EtatIntervention |
| Interventions | TestTechnique | tests_techniques | non | Trace test ; ne réouvre pas intervention terminée | resultat:ResultatTest |
| Finance | FraisReel | frais_reels | oui | Dépense autorisée justifiée et lien version historique | nature:NatureFrais, montant:Money |
| Finance | SituationFinanciere | situations_financieres | oui | Créée à finalisation, dette/solde dérivés | montant_final:Money |
| Finance | Paiement | paiements | oui | Original immuable sauf projection technique invalide_le | montant:Money, mode:ModePaiement |
| Finance | CorrectionPaiement | corrections_paiement | oui | Correction intégrale unique, dette explicitée | type:TypeCorrection, decision_dette:DecisionDette, montant:Money |
| Finance | RectificationMontant | rectifications_montant | oui | Historique ancien/nouveau, preuves, auteur | ancien_montant/nouveau_montant:Money |
| Settings | ParametresAtelier | parametres_atelier | non | Singleton id=1 non incrémenté | durées:int |
| Shared / Audit | JournalTechnique | journal_technique | non | Support append-only ; discriminants contrôlés, aucune FK polymorphe | origine:OrigineAction, donnees:array/DTO validé |

## Relations : 64 AS + 4 FK support
| AS | Enfant | Méthode enfant | Colonne | Parent | Inverse | Nullabilité |
| --- | --- | --- | --- | --- | --- | --- |
| AS-01 | Client | utilisateur : belongsTo | utilisateur_id | Utilisateur | client : hasOne | NULL |
| AS-02 | Appareil | client : belongsTo | client_id | Client | appareils : hasMany | NOT NULL |
| AS-03 | Appareil | categorie : belongsTo | categorie_id | CategorieAppareil | appareils : hasMany | NOT NULL |
| AS-04 | DossierReparation | appareil : belongsTo | appareil_id | Appareil | dossiers : hasMany | NOT NULL |
| AS-05 | DossierReparation | receptionnePar : belongsTo | receptionne_par_id | Utilisateur | dossiersReceptionnes : hasMany | NOT NULL |
| AS-06 | AffectationTechnicien | dossier : belongsTo | dossier_id | DossierReparation | affectation : hasOne | NOT NULL |
| AS-07 | AffectationTechnicien | technicien : belongsTo | technicien_id | Utilisateur | affectationsTechniques : hasMany | NOT NULL |
| AS-08 | AffectationTechnicien | auteur : belongsTo | auteur_id | Utilisateur | affectationsCreees : hasMany | NOT NULL |
| AS-09 | HistoriqueStatut | dossier : belongsTo | dossier_id | DossierReparation | historiquesStatut : hasMany | NOT NULL |
| AS-10 | HistoriqueStatut | initiateur : belongsTo | initiateur_id | Utilisateur | transitionsInitiees : hasMany | NULL |
| AS-11 | Annulation | dossier : belongsTo | dossier_id | DossierReparation | annulation : hasOne | NOT NULL |
| AS-12 | Annulation | auteur : belongsTo | auteur_id | Utilisateur | annulations : hasMany | NOT NULL |
| AS-13 | Abandon | dossier : belongsTo | dossier_id | DossierReparation | abandons : hasMany | NOT NULL |
| AS-14 | Abandon | signalePar : belongsTo | signale_par_id | Utilisateur | abandonsSignales : hasMany | NOT NULL |
| AS-15 | Abandon | decidePar : belongsTo | decide_par_id | Utilisateur | abandonsDecides : hasMany | NULL |
| AS-16 | Restitution | dossier : belongsTo | dossier_id | DossierReparation | restitution : hasOne | NOT NULL |
| AS-17 | Restitution | remisPar : belongsTo | remis_par_id | Utilisateur | restitutions : hasMany | NOT NULL |
| AS-18 | TarifDiagnostic | categorie : belongsTo | categorie_id | CategorieAppareil | tarifDiagnostic : hasOne | NOT NULL |
| AS-19 | TarifDiagnostic | modifiePar : belongsTo | modifie_par_id | Utilisateur | tarifsModifies : hasMany | NOT NULL |
| AS-20 | AccordDiagnostic | dossier : belongsTo | dossier_id | DossierReparation | accordDiagnostic : hasOne | NOT NULL |
| AS-21 | AccordDiagnostic | clientSignataire : belongsTo | client_signataire_id | Utilisateur | accordsSignes : hasMany | NOT NULL |
| AS-22 | Diagnostic | dossier : belongsTo | dossier_id | DossierReparation | diagnostic : hasOne | NOT NULL |
| AS-23 | Diagnostic | accord : belongsTo | accord_id | AccordDiagnostic | diagnostic : hasOne | NOT NULL |
| AS-24 | Diagnostic | technicien : belongsTo | technicien_id | Utilisateur | diagnostics : hasMany | NOT NULL |
| AS-25 | Devis | dossier : belongsTo | dossier_id | DossierReparation | devis : hasOne | NOT NULL |
| AS-26 | VersionDevis | devis : belongsTo | devis_id | Devis | versions : hasMany | NOT NULL |
| AS-27 | VersionDevis | — | devis_en_vigueur_id (générée) | Devis | versionEnVigueur : hasOne filtrée | logique |
| AS-28 | VersionDevis | createur : belongsTo | createur_id | Utilisateur | versionsCreees : hasMany | NOT NULL |
| AS-29 | VersionDevis | gerantRemise : belongsTo | gerant_remise_id | Utilisateur | remisesAppliquees : hasMany | NULL |
| AS-30 | LigneDevis | version : belongsTo | version_id | VersionDevis | lignes : hasMany | NOT NULL |
| AS-31 | LigneDevis | piece : belongsTo | piece_id | Piece | lignesDevis : hasMany | NULL |
| AS-32 | DecisionDevis | version : belongsTo | version_id | VersionDevis | decision : hasOne | NOT NULL |
| AS-33 | DecisionDevis | clientDecideur : belongsTo | client_decideur_id | Utilisateur | decisionsDevis : hasMany | NOT NULL |
| AS-34 | Intervention | dossier : belongsTo | dossier_id | DossierReparation | interventions : hasMany | NOT NULL |
| AS-35 | Intervention | version : belongsTo | version_id | VersionDevis | interventions : hasMany | NOT NULL |
| AS-36 | Intervention | affectation : belongsTo | affectation_id | AffectationTechnicien | interventions : hasMany | NOT NULL |
| AS-37 | TestTechnique | intervention : belongsTo | intervention_id | Intervention | tests : hasMany | NOT NULL |
| AS-38 | TestTechnique | realisePar : belongsTo | realise_par_id | Utilisateur | testsRealises : hasMany | NOT NULL |
| AS-39 | DemandePiece | dossier : belongsTo | dossier_id | DossierReparation | demandesPieces : hasMany | NOT NULL |
| AS-40 | DemandePiece | piece : belongsTo | piece_id | Piece | demandes : hasMany | NOT NULL |
| AS-41 | DemandePiece | demandeur : belongsTo | demandeur_id | Utilisateur | demandesPieces : hasMany | NOT NULL |
| AS-42 | ReservationStock | version : belongsTo | version_id | VersionDevis | reservations : hasMany | NOT NULL |
| AS-43 | ReservationStock | dossier : belongsTo | dossier_id | DossierReparation | reservations : hasMany | NOT NULL |
| AS-44 | ReservationStock | piece : belongsTo | piece_id | Piece | reservations : hasMany | NOT NULL |
| AS-45 | EvenementReservation | reservation : belongsTo | reservation_id | ReservationStock | evenements : hasMany | NOT NULL |
| AS-46 | EvenementReservation | initiateur : belongsTo | initiateur_id | Utilisateur | evenementsReservation : hasMany | NULL |
| AS-47 | MouvementStock | piece : belongsTo | piece_id | Piece | mouvements : hasMany | NOT NULL |
| AS-48 | MouvementStock | responsable : belongsTo | responsable_id | Utilisateur | mouvementsEnregistres : hasMany | NOT NULL |
| AS-49 | MouvementStock | reservation : belongsTo | reservation_id | ReservationStock | mouvements : hasMany | NULL |
| AS-50 | MouvementStock | intervention : belongsTo | intervention_id | Intervention | mouvements : hasMany | NULL |
| AS-51 | MouvementStock | dossier : belongsTo | dossier_id | DossierReparation | mouvements : hasMany | NULL |
| AS-52 | MouvementStock | sortieOrigine : belongsTo | sortie_origine_id | MouvementStock | retoursEtPertes : hasMany | NULL |
| AS-53 | FraisReel | dossier : belongsTo | dossier_id | DossierReparation | fraisReels : hasMany | NOT NULL |
| AS-54 | FraisReel | version : belongsTo | version_id | VersionDevis | fraisReels : hasMany | NOT NULL |
| AS-55 | FraisReel | sortie : belongsTo | sortie_id | MouvementStock | fraisImputes : hasMany | NULL |
| AS-56 | FraisReel | saisiPar : belongsTo | saisi_par_id | Utilisateur | fraisSaisis : hasMany | NOT NULL |
| AS-57 | SituationFinanciere | dossier : belongsTo | dossier_id | DossierReparation | situationFinanciere : hasOne | NOT NULL |
| AS-58 | SituationFinanciere | versionBase : belongsTo | version_base_id | VersionDevis | situationBase : hasOne | NULL |
| AS-59 | Paiement | situation : belongsTo | situation_id | SituationFinanciere | paiements : hasMany | NOT NULL |
| AS-60 | Paiement | encaissePar : belongsTo | encaisse_par_id | Utilisateur | paiementsEncaisses : hasMany | NOT NULL |
| AS-61 | CorrectionPaiement | paiement : belongsTo | paiement_id | Paiement | correction : hasOne | NOT NULL |
| AS-62 | CorrectionPaiement | auteur : belongsTo | auteur_id | Utilisateur | correctionsPaiement : hasMany | NOT NULL |
| AS-63 | RectificationMontant | situation : belongsTo | situation_id | SituationFinanciere | rectifications : hasMany | NOT NULL |
| AS-64 | RectificationMontant | auteur : belongsTo | auteur_id | Utilisateur | rectificationsMontant : hasMany | NOT NULL |
| S1 | JournalTechnique | dossier : belongsTo | dossier_id | DossierReparation | journalTechnique : hasMany | NULL |
| S2 | JournalTechnique | auteur : belongsTo | auteur_id | Utilisateur | journalTechnique : hasMany | NULL |
| S3 | VersionDevis | dossier : belongsTo | dossier_id | DossierReparation | versionsDevis : hasMany | NOT NULL |
| S4 | SituationFinanciere | finalisePar : belongsTo | finalise_par_id | Utilisateur | situationsFinalisees : hasMany | NOT NULL |

AS-27 : hasOne filtrée par remplacee_le NULL, index généré assure au plus un courant ; workflow assure au moins un. Ne pas confondre dernière version acceptée et version courante. AS-09/26/45 : minimum un enfant par workflow. D32 : JournalTechnique cible DIAGNOSTIC par type_entite + entite_id ; pas de morphTo arbitraire depuis payload client, liste autorisée et vérification cible/dossier/acteur. Le journal n'est pas une classe métier ni une source d'état. AS-52 : vérifier origine SORTIE, même pièce et cohérence dossier ; pas de cumul retour+perte supérieur à sortie. D33 : aucun changement technicien. AS-58 unique nullable selon MPD ; base de calcul historique et rectification à confirmer en conception.

Références Laravel : https://laravel.com/docs/13.x/eloquent ; https://laravel.com/docs/13.x/eloquent-relationships ; https://laravel.com/docs/13.x/eloquent-mutators ; https://laravel.com/docs/13.x/routing. Aucune classe PHP écrite.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

Money (MAD) DECIMAL(15,2) et UnitCost DECIMAL(19,6) : casts/objets de valeur exacts Brick Math, HALF_UP explicite. La forme physique des preuves de temps/taux historique reste ouverte ; pas de colonne supplémentaire validée.



---

## Original file: `docs/04-architecture/backend-design/02-catalogue-actions-workflows.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/02-catalogue-actions-workflows.md)

# Catalogue Actions, Workflows et lectures — v0.15
Les 42 CU du [catalogue v0.14](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/03-uml/03-use-case-catalog.md) et les compléments normatifs v0.11 sont conservés. Un nom désigne une opération candidate, pas nécessairement un fichier : regrouper les CRUD simples, séparer commandes sensibles. Un workflow orchestre des actions modulaires via contrats publics ; une Action autonome peut posséder sa transaction ; une Action appelée par un workflow n'ouvre pas une transaction indépendante ni ne commit. Les lectures n'entraînent pas de mutations d'état (expiration calculée, pas de write à la consultation). G = gérant, R = réceptionniste, T = technicien, S = stock, C = client.

| CU | Modules / composant | Action / workflow / query | Garde principale (non exhaustive) | TX existante | DS | EF principales | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CU-01 | Identity | Authenticate / EndSession | Compte actif ; accès métier client vérifié | — | DS-01 | EF-01 | T09,T10 |
| CU-02 | Identity + Reception | RegisterClient | Visiteur ; fiche neuve jamais relier ancienne | TX01 | DS-01 | EF-31 | T60 |
| CU-03 | Identity | VerifyEmail | Client inscrit ; preuve serveur | TX02 | DS-01 | EF-31 | T46,T60 |
| CU-04 | Identity | CreateInternalAccount / SetAccountActivity | G seul ; D39, préserver preuve si email inchangé | TX02-A (activité) | DS-01 complément | EF-03 | T86 |
| CU-05 | Reception | ManageClient | G/R ; pas de rattachement historique | — | DS-02 contexte | EF-04 | T60 |
| CU-06 | Reception | ManageDevice | G/R ; conserver propriété historique | — | DS-02 contexte | EF-05 | T11,T60 |
| CU-07 | Dossiers + Identity + Reception | OpenRepairCase | G/R ; propriétaire actif vérifié, un actif/appareil | TX03 | DS-02 | EF-06 | T11,T60,T80 |
| CU-08 | Dossiers / ReadModels | ListRepairCases / GetRepairCase | G/R tous ; T affecté ; C par CU-34 | lecture | DS-15 | EF-06,EF-08 | T47 |
| CU-09 | Dossiers + Identity | AssignTechnician | G/R ; une seule affectation, T actif | TX04 | DS-02 | EF-07 | T75,T76,T85 |
| CU-10 | Diagnostic | SetDiagnosticTariff | G ; catégorie, montant positif | — | DS-03 contexte | EF-36 | T70 |
| CU-11 | Diagnostic + Dossiers + Identity | AcceptDiagnosticTerms / ReadDiagnosticTerms | C propriétaire vérifié signe ; G/R communiquent seulement | TX05 | DS-03 | EF-32,EF-37 | T61,T70 |
| CU-12 | Diagnostic + Dossiers | StartDiagnostic / CompleteDiagnostic / AppendInvestigation | T affecté actif ; accord préalable ; un diagnostic logique | TX06 | DS-03 | EF-09,EF-15,EF-32 | T74,T85 |
| CU-13 | Quotes + Diagnostic | CreateQuoteDraft | G/R ; diagnostic historique inclus une fois | TX07 | DS-04 | EF-10,EF-32 | T12,T77 |
| CU-14 | Quotes + Settings + Dossiers | SubmitQuote | G/R ; fige contenu et échéance | TX08 | DS-04 | EF-11,EF-15,EF-41 | T44,T89 |
| CU-15 | Quotes + Stock + Dossiers | AcceptQuote | C propriétaire vérifié ; version courante soumise, avant échéance | TX09 | DS-05 | EF-12,EF-15,EF-38,EF-41 | T50,T91 |
| CU-16 | Quotes + Dossiers | RejectQuote | C propriétaire ; décision unique avant échéance selon garde | TX09 | DS-05 | EF-12,EF-15 | T77,T91 |
| CU-17 | Quotes + Stock + Interventions + Dossiers | ReviseQuote | G/R ; nouvelle version et accord, suspendre concerné | TX10 | DS-06 | EF-13,EF-15,EF-39 | T49,T90 |
| CU-18 | Settings | SetQuoteValidity | G ; valeur positive, historique figé | — | DS-04 contexte | EF-41 | T44 |
| CU-19 | Quotes | ApplyQuoteDiscount | G ; brouillon seul, sinon nouvelle version | TX07/TX10 selon cas | DS-04/06 | EF-42 | T45,T89 |
| CU-20 | Stock + Dossiers | RequestParts | T affecté ; besoin, pas sortie | — | DS-07 | EF-19 | T27,T78 |
| CU-21 | Stock + Quotes + Dossiers | ReserveRemainingParts / RetryReservations | G/S ou système ; lot complet, accord valide | TX11 | DS-05/07 | EF-19,EF-38 | T29,T50,T98 |
| CU-22 | Stock + Dossiers | ReleaseReservations | G/S ou système ; restant non sorti, motif | TX12 ou transaction du workflow parent | DS-06/07/12/14 | EF-39 | T49,T57 |
| CU-23 | Stock | ManagePart / DeleteUnusedPart | G/S ; référence unique ; suppression uniquement sans historique ni dépendance et compteurs nuls (FE-11/API-E93) | — ; transaction atomique | DS-07 support | EF-17 | À spécifier (T41 concerne libération de réserve) |
| CU-24 | Stock + Interventions + Dossiers | ReceiveParts / IssueParts / ReturnParts / RecordLoss / AdjustStock | G/S ; gardes par mouvement, coût figé, pas double décrément | TX12 | DS-07 | EF-18,EF-40,EF-46 | T13,T32,T43,T51,T53,T66,T67 |
| CU-25 | Stock / Reporting | ListLowStock | G/S ; seuil, priorité S | lecture | DS-15 | EF-20 | T18 |
| CU-26 | Interventions + Quotes + Stock + Dossiers | PlanIntervention / StartIntervention / SuspendIntervention / ResumeIntervention / CompleteIntervention | T affecté ; pas de réouverture terminale, même T, autorisation | TX13,TX14 | DS-08 | EF-14,EF-15,EF-46 | T69,T78,T79,T92,T97 |
| CU-27 | Interventions + Dossiers | RecordTechnicalTest / DetermineTechnicalOutcome | T affecté ; tests requis validés avant succès | TX15 | DS-08 | EF-15,EF-16 | T08,T99 |
| CU-28 | Finance + Quotes + Stock + Diagnostic | RecordActualExpense | G/R ; dépense réelle justifiée, autorisée, non doublée | — | DS-09 | EF-33 | T55,T62,T63,T71 |
| CU-29 | Finance + Dossiers + Diagnostic + Quotes + Stock + Interventions | FinishWithoutRepair / FinalizeAmount / RectifyAmount | G/R fin avant travaux et finalisation ; G seul rectifie, jamais après paiement historique/restitution | TX16-F,TX16,TX16-R | DS-09 | EF-34,EF-15,EF-35,EF-43 | T72,T73,T80,T81,T87,T88,T93,T94,T95,T96 |
| CU-30 | Finance + Dossiers | RecordCashPayment | G/R ; montant exact positif, espèces réellement reçues | TX17 | DS-10 | EF-21 | T30,T54,T95 |
| CU-31 | Finance | CorrectPayment / RecordFullRefund | G seul ; intégral, motif, dette, invalide_le atomique | TX18 | DS-11 | EF-22,EF-43 | T54,T64,T65 |
| CU-32 | Finance / ReadModels | GetFinancialHistory | G/R lecture ; corrections ≠ rectifications | lecture | DS-11/15 | EF-43 | T64,T65 |
| CU-33 | Dossiers + Finance + Stock + Interventions | ReturnDevice | G/R ; issue connue, solde nul, tests si succès | TX22 | DS-14 | EF-15,EF-23,EF-35,EF-39 | T65,T81,T95,T99 |
| CU-34 | ReadModels | GetClientPortal | C vérifié propriétaire seulement | lecture | DS-15 | EF-24 | T47,T60 |
| CU-35 | Documents | GetPrintableQuote / GetReceipt | Personnel autorisé ou propriétaire ; historique valide/corrigé explicite | lecture | DS-10/15 | EF-28 | T48,T64 |
| CU-36 | Reporting | GetDashboard | G ; KPI cohérents, périodes ouvertes | lecture | DS-15 | EF-25 | T18 |
| CU-37 | Reporting | SearchRepairCases | Personnel autorisé selon périmètre | lecture | DS-15 | EF-26 | T14,T47 |
| CU-38 | Reporting | GetHistory | Personnel autorisé selon données ; S stock nécessaire, droits fins ouverts | lecture | DS-15 | EF-27 | T47 |
| CU-39 | Notifications | NotifyAuthorizedRecipient | Facultatif C ; canal/destinataire autorisés | après commit | support | EF-29 | — |
| CU-40 | Export | ExportAuthorizedData | G ; facultatif C, périmètre autorisé | lecture/job optionnel | support | EF-30 | — |
| CU-41 | Dossiers + Stock | SignalAbandon / DecideAbandon | R signale ; G signale/décide selon politique, pas de clôture | TX20,TX21 | DS-13 | EF-44,EF-39 | T52,T68 |
| CU-42 | Dossiers + Interventions + Stock | CancelRepairCase | G/R avant début, G après ; jamais après succès/clôture | TX19 | DS-12 | EF-15,EF-34,EF-35,EF-39,EF-45 | T57,T58,T59,T69,T82,T83 |

EF-02 transverse et CA du même numéro ; renvois de contribution, pas preuve de couverture exécutée. Les priorités du catalogue restent applicables (CU25/38/41 S, CU39/40 C ; autres M). Pour CU41, la politique autorise G/R à signaler et G seul à décider ; catalogue identifie R signalement seulement. Aucun nouvel acteur.

## Services métier proposés
| Service | Module | Entrées → résultat | Règle |
| --- | --- | --- | --- |
| AccountEligibility | Identity | acteur/compte → verdict | Actif, rôle, vérification client, pas de contournement |
| DeviceOwnership | Reception | appareil/propriétaire → verdict | D25 |
| DossierTransitions | Dossiers | état, fait, contexte → transition ou refus | DET-02 ; trace dans même TX |
| DiagnosticEligibility | Diagnostic | accord, tarif, affectation → verdict | D26/D32/D33 |
| QuoteCalculator | Quotes | snapshot lignes, diagnostic, remise → total | D38-A–D validés |
| QuoteAuthorization | Quotes | version + décision + instant → autorisation | D41, historique dernier accepté distinct |
| ReservationPlanner | Stock | besoins restant, réserve, disponibilité → lot ou insuffisance | D28/D44 |
| StockValuation | Stock | quantité et coût → CUMP et historique | D19/D30/D38 |
| ConsumptionProjection | Stock | sortie, retours, pertes → consommation | D30 |
| InterventionTransitions | Interventions | état, affectation, autorisation → verdict | D35/D42 |
| RequiredTestsEvaluator | Interventions | catalogue requis et résultats → verdict | D44, catalogue ouvert |
| ActualExpenseEligibility | Finance | preuves, coût historique, autorisation → admissibilité | D27/D30/D38 |
| FinalAmountCalculator | Finance | issue, accord historique, frais → dette ou refus | D27/D36/D38 |
| FinancialProjection | Finance | situation, paiements et corrections → solde/état | D29/D43 |
| WorkshopSettingsReader | Settings | singleton → paramètres snapshot | BD10, D44 durée ouverte |
| AuditAppender | Shared | fait validé, acteur, cible, payload → trace | BD03, append-only synchrone |


Services de calcul sans I/O si possible ; dépendances via valeurs/DTO. Services d'éligibilité ne remplacent pas Policies ni les relectures sous verrou. Aucune implémentation.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

StockValuation applique D38-C ; QuoteCalculator la remise fixe hors diagnostic ; ActualExpenseEligibility et FinalAmountCalculator appliquent les frais nets, l'arrondi par poste et le plafond historique, sans troncature automatique. RectifyAmount utilise les mêmes règles et conserve la base avant/après.

FE-11 : Action DeleteUnusedPart candidate, Policy G/S, vérification atomique et RESTRICT ; aucun nouveau TX numéroté. [Contrat](../api-design/01-endpoints.md). Aucun code.



---

## Original file: `docs/04-architecture/backend-design/03-frontieres-et-dependances.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/03-frontieres-et-dependances.md)

# Frontières et dépendances — v0.15
Source : [matrice DS v0.14](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/03-uml/sequence-diagrams/01-traceability-matrix.md) : TX01–22 et TX02-A/TX16-F/TX16-R (compléments). Aucun nouvel identifiant TX, ces frontières restent logiques et leur découpage technique 4.8.
| TX | Propriétaire (workflow/action candidat) | Modules participants | Écritures / gardes essentielles |
| --- | --- | --- | --- |
| TX01 | RegisterClient | Identity, Reception | compte + fiche neuve ; pas de lien historique |
| TX02 | VerifyEmail | Identity | preuve valide, mise à jour vérification |
| TX02-A | SetAccountActivity | Identity | G seul, changement + trace |
| TX03 | OpenRepairCase | Dossiers, Reception, Identity | dossier unique actif + statut initial |
| TX04 | AssignTechnician | Dossiers, Identity | unique, immuable ; acteur et T actifs |
| TX05 | AcceptDiagnosticTerms | Diagnostic, Dossiers, Identity | preuve numérique et snapshot tarif |
| TX06 | Start/CompleteDiagnostic, AppendInvestigation | Diagnostic, Dossiers, Audit | diagnostic unique ; journal D32 sans écraser |
| TX07 | CreateQuoteDraft / ApplyQuoteDiscount | Quotes, Diagnostic | devis logique + version initiale + lignes |
| TX08 | SubmitQuote | Quotes, Settings, Dossiers | figer contenu et échéance ; état et trace |
| TX09 | AcceptQuote / RejectQuote | Quotes, Stock, Dossiers | décision unique + résultat ; insuffisance normale conserve accord, aucune nouvelle réserve partielle |
| TX10 | ReviseQuote | Quotes, Stock, Interventions, Dossiers | ancienne version remplacée, nouvelle créée, suspendre concerné, libérer restant |
| TX11 | ReserveRemainingParts / RetryReservations | Stock, Quotes, Dossiers, Settings | toutes références ou aucune nouvelle réserve |
| TX12 | RecordStockMovement / ReleaseReservations | Stock, Interventions, Dossiers | mouvement + compteurs + historique ; libération peut faire partie TX parent |
| TX13 | PlanIntervention | Interventions, Quotes, Dossiers | plan avant sortie ; pas début effectif |
| TX14 | StartIntervention / ResumeIntervention | Interventions, Dossiers, Quotes, Stock | recontrôle accord, validité, affectation, début vs annulation |
| TX15 | RecordTechnicalTest / DetermineTechnicalOutcome | Interventions, Dossiers | résultats et issue ; catalogue requis non fixé |
| TX16-F | FinishWithoutRepair | Dossiers, Diagnostic, Quotes, Interventions, Stock | fin explicite avant début ; pas de paiement/fermeture implicite |
| TX16 | FinalizeAmount | Finance, Dossiers, Diagnostic, Quotes, Stock | situation unique même zéro ; issue connue, plafond, frais |
| TX16-R | RectifyAmount | Finance, Dossiers | G seul, aucun paiement historique ni restitution ; journal + même situation |
| TX17 | RecordCashPayment | Finance, Dossiers | solde exact >0 et unique paiement valide |
| TX18 | CorrectPayment / RecordFullRefund | Finance | correction intégrale + invalide_le ; dette dérivée |
| TX19 | CancelRepairCase | Dossiers, Interventions, Stock | relecture premier début et acteur ; préserver résultat ; libérer restant inutile |
| TX20 | SignalAbandon | Dossiers | signalement et trace |
| TX21 | DecideAbandon | Dossiers, Stock | G seul ; pas de clôture automatique |
| TX22 | ReturnDevice | Dossiers, Finance, Stock, Interventions | restitution + clôture atomiques, solde nul et issue connue |

Une seule unité de travail MySQL pour chaque mutation atomique. Pas de verrou pendant interaction humaine ; confirmation réelle des gestes avant enregistrement ; aucun retry aveugle d'espèces ou sortie réelle. Une insuffisance stock attendue est un résultat métier et non une erreur technique. TX09 : accord et résultat initial cohérents ; TX11 réessai de lot ; choix savepoint, ordre des verrous, isolation, reprises, outbox, idempotence, timeouts à valider 4.8. Le système peut confirmer uniquement après commit ; relecture gardes dans transaction (compte actif, rôle, appartenance, version, paiement historique, etc.). Aucun événement asynchrone ne réalise les écritures obligatoires de la transaction. Rejet/rollback laisse les données antérieures cohérentes. D43 : verrouiller le même parent stable pour rectification/encaissement/restitution (ordre exact ouvert).

## Contrats de modules
| Module | Contrats publics candidats (commandes et lectures) | Interdiction |
| --- | --- | --- |
| Identity | AccountStatusReader, ClientAccountRegistrar, AccountActivityWriter | Pas de rôle fourni par DTO public |
| Reception | DeviceOwnershipReader, ClientProfileWriter | Pas de changement de propriétaire implicite |
| Dossiers | CaseContextReader, CaseTransitionWriter, AssignmentReader | Pas de transition générique non gardée |
| Diagnostic | DiagnosticSnapshotReader, DiagnosticWriter | Pas de double tarif ni modification preuve |
| Quotes | QuoteAuthorizationReader, AcceptedQuoteReader, QuoteVersionWriter | Pas de modification contenu soumis |
| Stock | StockAvailabilityReader, ReservationWriter, StockMovementWriter, ConsumptionReader | Pas d’écriture directe des compteurs ailleurs |
| Interventions | InterventionContextReader, InterventionWriter, TestOutcomeReader | Pas de réouverture terminale |
| Finance | FinancialStatusReader, ExpenseWriter, FinancialWriter | Pas de rectification post-paiement, pas de dette arbitraire |
| Settings | WorkshopSettingsReader, SettingsWriter | Pas de modification historique |

Les contrats sont des frontières conceptuelles : interface PHP seulement lorsqu'un découplage réel le justifie. Les modèles et leurs relations peuvent référencer les modèles d'autres modules pour lecture, sans autoriser les mutations inter-modules ni dépendance des règles à des workflows. Les workflows injectent des contrats et ne sont jamais appelés par les modules. ReadModels/Reporting/Documents interrogent les projections autorisées ; Export facultatif ; notifications en aval. Shared contient types de valeur, horloge, erreurs, audit, sans dépendance vers les features métier ; l'implémentation de l'audit et son accès ORM peut être un adaptateur de composition, pas un contrat de domaine qui connaît les classes cibles. Les dépendances de données (FK) peuvent être bidirectionnelles ; le graphe des appels métier doit rester acyclique. Aucun appel HTTP interne.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.



---

## Original file: `docs/04-architecture/backend-design/04-dto-policies.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/04-dto-policies.md)

# DTO, validation et Policies — v0.15
Sources : [permissions](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/02-requirements/08-business-policies.md), [CU](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/03-uml/03-use-case-catalog.md). DTO de commande immuable, données normalisées ; Form Request valide la forme, Policy vérifie droit et périmètre, workflow relit les gardes sous transaction. Les DTO ne transportent pas des modèles complets et ne sont pas les contrats JSON publics définis en v0.16 (voir [API REST](../api-design/README.md)). L'acteur, la date serveur, le rôle et l'identifiant interne sont résolus côté serveur. Pas de mass assignment de rôle, propriétaire, état, coût, dette, montant final, date de preuve, champs générés. Les DTO internes distinguent les faits vérifiés des entrées déclarées.
| DTO candidat | Données métier (indicatives) | Résolution serveur / contrôle |
| --- | --- | --- |
| ActorContext | acteur interne, origine, opération | Actif et droits au moment de commande ; système explicite, pas usurpation G |
| OpenRepairCaseData | appareil public, motif | propriétaire vérifié, appareil, référence serveur |
| AssignTechnicianData | dossier public, technicien public | acteur G/R, affectation inexistante, T actif |
| DiagnosticConsentData | dossier public, référence conditions/tarif présenté | valeur présentée recontrôlée, signataire réel, UTC |
| InvestigationData | diagnostic public, constats, conclusion facultative | technicien unique, journal type/cible contrôlés |
| QuoteDraftData | dossier public, lignes et prix proposés | tarif snapshot, remise uniquement par G |
| QuoteDecisionData | version publique, choix | propriétaire, contenu figé, échéance serveur |
| DiscountData | version, montant fixe MAD hors diagnostic (D38-D) | G seul, calcul serveur, nouvelle version si soumise |
| PartRequestData | dossier, pièce, quantité | affectation et garde état |
| ReservationRequest | dossier/version | besoins restants calculés, pas quantités autoritaires du client |
| StockMovementData | type, pièce, quantité, références, coût entrée si applicable, motif | sortie coût CUMP serveur, origine retour/perte, acteur |
| InterventionCommandData | dossier, version/intervention, observations | technicien, état, accord et réserve recontrôlés |
| TechnicalTestData | intervention, libellé, résultat, observations | catalogue requis et acteur, pas succès client |
| ActualExpenseData | dossier, autorisation, nature, preuve, quantité nette ou minutes effectives et référence du taux autorisé | montant exact calculé/vérifié, coûts historiques |
| FinalizeAmountData | dossier | issue et montant calculés serveur ; pas de montant libre |
| RectifyAmountData | situation/dossier, motif, preuves, nouvelle base proposée | G, absence paiement historique, recalcul, même situation |
| CashPaymentData | situation, montant réellement reçu, confirmation geste | solde exact serveur, date/auteur/reçu serveur |
| PaymentCorrectionData | paiement, type, motif, décision dette, preuve du geste si réel | montant original intégral, G et unicité |
| FinishWithoutRepairData | dossier, motif | G/R avant début ; issue conservée |
| CancelRepairCaseData | dossier, motif | D24 ; début réel recontrôlé |
| ReturnDeviceData | dossier, confirmation remise | issue/solde/tests, auteur et date |
| FilterData | recherche, statut, technicien, pagination candidate | query autorisée avant filtres, limite à préciser |


## Catalogue des Policies (noms et méthodes candidats)
| Policy / Gate | Méthodes principales | Acteurs et périmètre |
| --- | --- | --- |
| UtilisateurPolicy | createInternal, setActivity | G uniquement ; pas de bypass global |
| ClientPolicy / AppareilPolicy | view, create, update | G/R dans périmètre ; C données propres via portail ; transfert non décidé |
| DossierPolicy | view, create, assign, finishWithoutRepair, cancel, signalAbandon, decideAbandon, returnDevice | G/R create/assign/fin avant début/restitution ; T lecture affectée ; G seul annulation après début/décision abandon |
| DiagnosticPolicy | communicateTerms, acceptTerms, record, appendInvestigation | G/R communiquent, C propriétaire vérifié accepte, T affecté réalise |
| TarifDiagnosticPolicy / ParametresAtelierPolicy | update | G seul ; durée réserve détails ouverts |
| VersionDevisPolicy | draft, submit, revise, decide, discount | G/R établissement ; C propriétaire décide ; G remise |
| PiecePolicy / StockPolicy | manage, reserve, release, recordMovement, viewLowStock | G/S ; système pour opérations automatiques explicitement prévues ; pas accès finance privé |
| DemandePiecePolicy | create | T affecté |
| InterventionPolicy | plan, start, suspend, resume, complete, recordTest | T affecté ; changements automatiques via workflow autorisé |
| FinancePolicy | recordExpense, finalize, rectify, recordCash, correctPayment, viewHistory | G/R frais, finaliser, encaisser, lecture ; G seul rectifier/corriger/rembourser |
| PortalPolicy / DocumentsPolicy | viewOwn, viewQuote, viewReceipt | C vérifié propriétaire ; personnel selon droits de lecture à préciser |
| ReportingGate / ExportGate | dashboard, search, history, export | G global/export ; personnel limité par périmètre ; C portail seulement |
| JournalTechniquePolicy | viewAuthorized | Droits fins ouverts ; aucune API générique d’écriture/suppression |

Une Policy n'est pas une transaction. Éviter Gate::before qui accorderait tous les droits au gérant (ne peut signer à la place du client). Vérification d'état active et ressources y compris requêtes asynchrones ; refus par défaut ; actor system non humain explicitement borné aux opérations prévues. Codes d'erreur métier stables et exceptions typées ; contrat HTTP validé en v0.16 ; preuves et sécurité résiduelles 4.7–4.8. Référence : https://laravel.com/docs/13.x/authorization.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

API-01–12 : [contrats OpenAPI](../api-design/openapi.yaml) et [matrice permissions](../api-design/04-traceabilite.md) ; aucune mutation des permissions métier.



---

## Original file: `docs/04-architecture/backend-design/05-evenements-jobs.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/05-evenements-jobs.md)

# Événements, Jobs et audit — v0.15
Les journaux de transition, mouvements, preuves, corrections, rectifications et investigations D32 sont écrits dans la transaction métier. Un event Laravel après commit n'est pas une preuve durable à lui seul. L'événement décrit un fait passé ; un Job effectue un traitement différé. Les commandes critiques restent synchrones. Aucune obligation de créer un événement pour chaque CRUD.
| Event candidat | Après commit de | Usage facultatif ou nécessaire |
| --- | --- | --- |
| ClientRegistered | TX01 | Déclencher envoi de vérification obligatoire ; stratégie de livraison/retry à définir |
| AccountActivityChanged | TX02-A | Audit obligatoire synchrone ; notification facultative ; révocation 4.7 |
| QuoteSubmitted | TX08 | Notification CU39 facultative |
| QuoteAccepted / QuoteRejected | TX09 | Notification facultative, pas de réservation obligatoire confiée à listener |
| ReservationsUpdated | TX11/TX12 | Lecture/notification éventuelle |
| TechnicalOutcomeDetermined | TX15 | Notification facultative ; pas de finalisation automatique |
| AmountFinalized / AmountRectified | TX16/TX16-R | Notification éventuelle |
| PaymentRecorded / PaymentCorrected | TX17/TX18 | Notification éventuelle, reçu depuis données persistées |
| DeviceReturned | TX22 | Notification facultative |

| Job candidat | Déclencheur | Garde et limite |
| --- | --- | --- |
| SendVerificationEmail | inscription commitée ou renvoi autorisé | recontrôle compte et adresse, token/expiration 4.7 ; aucun secret journalisé |
| ScanReservationsForRetry | Scheduler D44 | sélection des candidats ; fréquence, durée, libération et renouvellement ouverts |
| RetryReservations | candidat planifié | réexécute workflow TX11 ; vérifie version/accord, état, besoins et validité ; lot complet ou rien, jamais démarrer travaux |
| SendBusinessNotification | event commit et CU39 retenu | destinataire autorisé, canal et minimisation des données ; facultatif |
| GenerateAuthorizedExport | demande G si CU40 retenu | recontrôler droit et périmètre à exécution et téléchargement ; facultatif |

AT-13 Database Queue + Scheduler + Mailpit local. Dispatch après commit (Laravel after_commit / afterCommit) pour jobs dépendants de données mutées, mais fenêtre de crash entre commit et publication à traiter (outbox durable ou mécanisme de réconciliation à arbitrer en 4.8). Jobs pouvant être livrés plusieurs fois : identifiant métier stable et relecture gardes ; pas de promesse exactly-once ; retry technique, backoff, timeout et échecs à définir. Aucun job d'encaissement, remboursement, sortie physique, restitution ou démarrage automatique. Scheduler et worker même release ; paramètres D44 ouverts. https://laravel.com/docs/13.x/queues ; https://laravel.com/docs/13.x/scheduling.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

## Consolidation sécurité v0.18
[SEC-02/05/07/11/12](../security-design/README.md) : révocation toutes sessions en désactivation, preuve atomique et journal append-only. Le jeton opaque brut ne doit pas persister dans la queue/failed_jobs ; stratégie de génération/livraison, courses, outbox et idempotence à spécifier 4.8. Aucun job créé.



---

## Original file: `docs/04-architecture/backend-design/06-arbitrages-D38.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/06-arbitrages-D38.md)

# D38 — arbitrages validés v0.15

Validation explicite du 8 décembre 2026. D38 est résolu pour les six choix ci-dessous ; D19/D22/D27/D30/D32/D36/D41/D43 restent normatifs. [Référentiel métier](../../02-requirements/00-decisions-regles-metier.md). Les détails opérationnels non décidés restent ouverts (D45).

| ID | Décision validée |
| --- | --- |
| D38-A | DECIMAL(15,2) MAD et DECIMAL(19,6) coûts |
| D38-B | Brick Math, HALF_UP, arrondi par poste MAD et CUMP à l'échelle retenue |
| D38-C | CUMP zéro si stock nul ; ajustements positifs au coût justifié et négatifs au coût courant |
| D38-D | Remise fixe MAD hors diagnostic ; pas de seconde déduction automatique des frais réels |
| D38-E | Frais nets sans marge ; main-d'œuvre en minutes au taux historique ; pertes atelier non facturables |
| D38-F | Base de calcul détaillée et versionnée ; règles D27/D43 préservées |

## A–B : représentation et calcul
Money : DECIMAL(15,2), max positif 9 999 999 999 999,99 MAD. UnitCost : DECIMAL(19,6), max 9 999 999 999 999,999999. Brick Math (BigDecimal/BigRational) exact, division rationnelle avant arrondi HALF_UP. CUMP à six décimales après chaque entrée/retour/ajustement positif ; postes facturables à deux décimales une seule fois puis somme exacte des postes arrondis. Aucun FLOAT/DOUBLE, pas de troncature ou arrondi implicite SQL. Contrôler limites et produits/agrégats ; bornes commerciales, version Brick Math et format API à préciser. Exemple 3 postes exacts 0,335 → 0,34 chacun → 1,02, pas arrondi global 1,01. Coût unitaire historique à six décimales avant multiplication.

## C : valorisation
CUMP entrant = (Q physique avant × CUMP avant + q × coût entrée)/(Q+q). Retour utilisable comme entrée au coût historique de sortie. Sortie fige le coût courant ; réservations/libérations sans effet physique/coût. Perte en stock et ajustement négatif au coût courant, moyenne inchangée si stock restant positif ; physique ne descend jamais sous réservé. Perte après sortie : pas de deuxième décrément. Ajustement positif au coût justifié. Si physique nul CUMP=0 ; historiques conservés. Retour/entrée après zéro au coût réel. Aucun retour ne recrée une réserve automatiquement. Motifs/preuves d'ajustement et traitement des anomalies restent ouverts.
Exemple 10×100 + 10×120 → 20 à 110 ; sortie 4 → 16 à 110 ; entrée 4×130 → 20 à 114 ; retour 1 au coût 110 → 21 à 113,809524. Perte après sortie 1 : physique 21, consommation de la sortie 4−1−1=2.

## D : remise
Fixe en MAD, gérant seul, 0 ≤ remise ≤ sous-total hors diagnostic. Total = diagnostic + sous-total réparation − remise. Toute modification d'une version soumise impose nouvelle version, et nouvel accord avant travaux (D41/D09). En cas d'échec, plafond du dernier devis accepté déjà net de remise ; aucune seconde déduction automatique. Ne pas falsifier coûts ni réduire silencieusement au plafond. 100+300+200−50=550 ; succès 550 ; refus avant travaux après diagnostic 100 ; frais admissibles 580 > 550 bloqués.

## E : frais réels
Diagnostic réalisé accepté une seule fois. Pièces : quantité nette consommée (sorties − retours − pertes) × coût historique de chaque sortie ; cumul imputé ≤ consommation admissible, sans doublon. Main-d'œuvre : minutes effectives justifiées × taux horaire historique autorisé / 60 ; ne pas déduire temps actif de la durée calendaire. Externes et autres : coût réel, preuve et autorisation historique. Aucune marge supplémentaire, pertes atelier non facturables, pièces retournées exclues. Perte non atelier : pas de facturation automatique ; cas exceptionnel non tranché. Sans devis accepté, seul diagnostic réalisé accepté facturable. Plafond dernier effectivement accepté, même si révision refusée ; au-delà blocage et correction conforme, jamais min(total, plafond). 90 min à 120/h = 180 ; 2×110 + 100 diagnostic = 500 ; plafond 600, admissible sous gardes.
MPD : les champs techniques candidats duree_minutes (entier positif), taux_horaire_snapshot (DECIMAL(15,2)) et unite_tarification sur ligne commerciale (code) permettent les calculs ; leur représentation relationnelle ou preuve structurée versionnée reste à arbitrer. Le MPD conserve ses 256 colonnes actuelles, avec exigence de données explicite et annexe de conception ; ne pas déduire un taux d'un forfait sans accord. Les taux chiffrés, unités commerciales des lignes, seuils, preuve détaillée de temps et dépenses avant début (sorties planifiées) restent ouverts. Ne pas imposer un nouveau barème.

## F : finalisation et rectification
| Issue / historique | Montant / garde |
| --- | --- |
| SUCCES | Total accepté applicable, tests requis validés |
| ECHEC / INTERROMPU après début | Diagnostic + frais admissibles sous dernier plafond accepté ; dépassement bloque |
| NON_REALISE avant début | Diagnostic réalisé accepté si applicable ; autres dépenses avant début non résolues, pas d'imputation automatique |
| Aucun devis accepté | Diagnostic réalisé accepté seul, sinon zéro |
| NON_DETERMINE | Refus |
| Rectification D43 | Gérant seul avant tout paiement historique et restitution/clôture, motif/preuves, même situation et historique |

Base de calcul détaillée versionnée : politique appliquée, issue, références d'accords, postes avec sources et autorisations, quantités, temps/taux historiques, coûts, arrondis, remise, plafond et total. Rectification conserve ancienne et nouvelle base, auteur/date/motif ; aucune modification rétroactive d'un coût ni suppression de preuve. Format technique, validation du payload, protection et accès en 4.7. Situation créée uniquement à finalisation réussie (zéro inclus) ; paiement exact >0 et corrections D29 distinctes. Rapprochement gestes physiques 4.8.

## Validation
T43/T53, T45, T55/T62/T63/T71, T84/T100, T93–96 ; vecteurs complémentaires en [matrice](07-traceabilite-et-validation.md). Aucun test exécuté. Références techniques : https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html ; https://github.com/brick/math.



---

## Original file: `docs/04-architecture/backend-design/07-traceabilite-et-validation.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/07-traceabilite-et-validation.md)

# Registre backend et traçabilité — VALIDÉ v0.15
| ID | Décision validée | Source de décision | Couverture | Tests de référence |
| --- | --- | --- | --- | --- |
| BK-01 | Eloquent explicite, casts, PK interne / ULID public | BD01, BD04, BD09 | AS01–64, CI01–16 | T11,T74,T76,T77 |
| BK-02 | Actions ciblées, services calcul, workflows inter-modules | AG02–04 | CU01–42 | T32,T50,T90,T95 |
| BK-03 | Contrats publics pragmatiques, Eloquent lecture sans mutation croisée | AG03–04 | 9 modules | T50,T90 |
| BK-04 | DTO immuables explicites ; données serveur non assignables | D26,D41,D43 | CU11,15,29 | T61,T89,T94 |
| BK-05 | Policies par ressource et opération ; aucune super-permission G | D23,D24,D26,D39,D43 | EF02,CI16 | T58,T61,T86,T94 |
| BK-06 | Un propriétaire de transaction ; gardes recontrôlées | AG04,BD05–07,D28,D43 | TX01–22 + 3 compléments | T29,T32,T69,T90,T95 |
| BK-07 | Services de lecture autorisés, états/solde projetés, aucune mutation lecture | BD04,BD06,BD07 | CU08,25,32,34–38 | T47,T64 |
| BK-08 | Journal générique append-only synchrone et événements après commit | BD03,BD12,D32 | CU12,CI04 | T74,T70 |
| BK-09 | Scheduler/Database Queue : workflows réutilisés et jobs idempotents | D44,AT13 | CU21/22,TX11 | T97,T98 |
| BK-10 | Value Objects Money/UnitCost, exceptions métier, horloge UTC | BD08,BD09,D38 | CU13,24,28–31 | T43,T84,T100 |

La [matrice CU/EF/DS/TX/tests](02-catalogue-actions-workflows.md) couvre les 42 CU ; la [matrice AS/modèles](01-modeles-eloquent.md) couvre AS01–64 ; les [25 TX](03-frontieres-et-dependances.md) restent les frontières logiques. Les liens tests sont exemples de contribution, pas validation ni couverture d'exécution. Les CA ont les mêmes numéros que les EF. Identifiants et nombres D01–45, AT01–16, AG01–12, BD01–12, 87 RG, 46 EF, 34 ENF, 26 CT et T01–100 conservés ; RG79, EF/CA/ENF concernés et T84/T100 actualisés. D38-A–F validés (voir registre), tailles DECIMAL consolidées dans le MPD. D44, O10–O12, catalogue tests requis, accès lecture fins, preuve et audit, changement adresse/dernier G, délais abandon, rapprochement gestes physiques, formats API, pagination, isolation/verrous, idempotence/outbox, EXPLAIN, fournisseur et sauvegardes restent ouverts. Les décisions de détail non validées ne deviennent pas normatives par publication.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

## Vecteurs de validation D38 (compléments de T43/T45/T55/T84/T100, pas de nouvel ID T)

| Choix | Entrée | Attendu |
| --- | --- | --- |
| A | Valeur au-delà de DECIMAL(15,2) | Refus contrôlé |
| B | 3 postes de 0,335 | 1,02 MAD |
| C | Retour après physique nul à 110 | CUMP 110,000000 |
| C | Ajustement négatif physique < réservé | Refus |
| D | Diagnostic 100, réparation 500, remise 501 | Refus |
| E | 90 minutes × 120/h | 180 MAD |
| E | 4 sorties, 1 retour, 1 perte atelier | 2 imputables au maximum |
| E | 650 admissibles, dernier accepté 600, refusé 850 | Blocage |
| F | Rectification après paiement corrigé | Refus |

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](../api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.



---

## Original file: `docs/04-architecture/backend-design/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/README.md)

# Phase 4.4 — Architecture backend v0.15

BK-01–10 et D38-A–F validés le 8 décembre 2026. 31 modèles, 64 AS et 4 FK de support, 42 CU, 25 TX. 30 classes métier inchangées. Les noms de classes techniques sont indicatifs ; aucun code ou test. 

- [01-modeles-eloquent.md](01-modeles-eloquent.md)
- [02-catalogue-actions-workflows.md](02-catalogue-actions-workflows.md)
- [03-frontieres-et-dependances.md](03-frontieres-et-dependances.md)
- [04-dto-policies.md](04-dto-policies.md)
- [05-evenements-jobs.md](05-evenements-jobs.md)
- [06-arbitrages-D38.md](06-arbitrages-D38.md)
- [07-traceabilite-et-validation.md](07-traceabilite-et-validation.md)

## Diagrammes
- DBK-01 : [PlantUML](diagrams/DBK-01.puml) · [SVG](diagrams/DBK-01.svg)
- DBK-02 : [PlantUML](diagrams/DBK-02.puml) · [SVG](diagrams/DBK-02.svg)
- DBK-03 : [PlantUML](diagrams/DBK-03.puml) · [SVG](diagrams/DBK-03.svg)
- DBK-04 : [PlantUML](diagrams/DBK-04.puml) · [SVG](diagrams/DBK-04.svg)

SVG reconstruits à partir des mêmes nœuds/arcs des sources ; pas de compilation PlantUML ni contrôle visuel exhaustif. [MPD](../database-design/02-dictionnaire.md) et [arbitrages ouverts](../04-open-architecture-decisions.md).


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-01.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DBK-01 — Couches et flux de commandes (v0.15)
component "Controller / Form Request" as HTTP
component "Policy" as POL
component "Action / Workflow" as APP
component "Modules métier / Services" as DOM
component "Eloquent / MySQL" as ORM
component "Journal synchrone" as AUD
component "ReadModels / Resource" as READ
component "Events après commit" as EV
component "Job / Scheduler" as JOB
HTTP --> POL : autoriser
POL --> APP : commande / DTO
APP --> DOM : contrats publics
DOM --> ORM : écriture
DOM --> AUD : trace dans TX
HTTP --> READ : lecture autorisée
READ --> ORM : projection
APP --> EV : après commit
EV --> JOB : différé
JOB --> APP : workflow autorisé
@enduml
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-01.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 780" width="1260" height="780"><title>DBK-01 — Couches et flux de commandes</title><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#60788b"/></marker></defs><rect width="100%" height="100%" fill="#fff"/><g font-family="Arial,sans-serif"><text x="45" y="38" font-size="24" font-weight="bold" fill="#17314b">DBK-01 — Couches et flux de commandes</text><text x="45" y="65" font-size="14" fill="#536a82">v0.15 — architecture validée, noms techniques indicatifs</text><path d="M385 131 H400 V131 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H818 V131 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 131 H1236 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 251 H424 V251 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 251 H432 V251 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H400 V371 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 371 H408 V251 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 131 H1236 V371 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 371 H834 V371 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 371 H1252 V131 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><rect x="45" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="135" font-size="13" text-anchor="middle" fill="#17314b">Controller / Form Request</text><rect x="455" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="135" font-size="13" text-anchor="middle" fill="#17314b">Policy</text><rect x="865" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="135" font-size="13" text-anchor="middle" fill="#17314b">Action / Workflow</text><rect x="45" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="255" font-size="13" text-anchor="middle" fill="#17314b">Modules métier / Services</text><rect x="455" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="255" font-size="13" text-anchor="middle" fill="#17314b">Eloquent / MySQL</text><rect x="865" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="255" font-size="13" text-anchor="middle" fill="#17314b">Journal synchrone</text><rect x="45" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="375" font-size="13" text-anchor="middle" fill="#17314b">ReadModels / Resource</text><rect x="455" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="375" font-size="13" text-anchor="middle" fill="#17314b">Events après commit</text><rect x="865" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="375" font-size="13" text-anchor="middle" fill="#17314b">Job / Scheduler</text><text x="45" y="470" font-size="18" font-weight="bold" fill="#17314b">Registre des dépendances orientées</text><text x="45" y="498" font-size="13" fill="#253a4c">Controller / Form Request → Policy : autoriser</text><text x="45" y="521" font-size="13" fill="#253a4c">Policy → Action / Workflow : commande / DTO</text><text x="45" y="544" font-size="13" fill="#253a4c">Action / Workflow → Modules métier / Services : contrats publics</text><text x="45" y="567" font-size="13" fill="#253a4c">Modules métier / Services → Eloquent / MySQL : écriture</text><text x="45" y="590" font-size="13" fill="#253a4c">Modules métier / Services → Journal synchrone : trace dans TX</text><text x="45" y="613" font-size="13" fill="#253a4c">Controller / Form Request → ReadModels / Resource : lecture autorisée</text><text x="45" y="636" font-size="13" fill="#253a4c">ReadModels / Resource → Eloquent / MySQL : projection</text><text x="45" y="659" font-size="13" fill="#253a4c">Action / Workflow → Events après commit : après commit</text><text x="45" y="682" font-size="13" fill="#253a4c">Events après commit → Job / Scheduler : différé</text><text x="45" y="705" font-size="13" fill="#253a4c">Job / Scheduler → Action / Workflow : workflow autorisé</text></g></svg>
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-02.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-02.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DBK-02 — Dépendances de packages (v0.15)
component "Application / Workflows" as APP
component "ReadModels / Reporting / Documents" as READ
component "HTTP / Jobs / Console" as HTTP
component "Shared : types / erreurs / horloge / audit" as SH
component "Identity" as Identity
component "Reception" as Reception
component "Dossiers" as Dossiers
component "Diagnostic" as Diagnostic
component "Quotes" as Quotes
component "Stock" as Stock
component "Interventions" as Interventions
component "Finance" as Finance
component "Settings" as Settings
HTTP --> APP : commandes
HTTP --> READ : lectures
APP --> Identity : contrat
APP --> Reception : contrat
APP --> Dossiers : contrat
APP --> Diagnostic : contrat
APP --> Quotes : contrat
APP --> Stock : contrat
APP --> Interventions : contrat
APP --> Finance : contrat
APP --> Settings : contrat
READ --> Dossiers : projection
READ --> Quotes : projection
READ --> Stock : projection
READ --> Finance : projection
Identity --> SH : types
Reception --> SH : types
Dossiers --> SH : types
Diagnostic --> SH : types
Quotes --> SH : types
Stock --> SH : types
Interventions --> SH : types
Finance --> SH : types
Settings --> SH : types
@enduml
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-02.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-02.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 1342" width="1260" height="1342"><title>DBK-02 — Dépendances de packages</title><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#60788b"/></marker></defs><rect width="100%" height="100%" fill="#fff"/><g font-family="Arial,sans-serif"><text x="45" y="38" font-size="24" font-weight="bold" fill="#17314b">DBK-02 — Dépendances de packages</text><text x="45" y="65" font-size="14" fill="#536a82">v0.15 — architecture validée, noms techniques indicatifs</text><path d="M1205 131 H1220 V131 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 131 H1228 V131 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H416 V251 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H424 V251 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H432 V371 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H400 V371 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H408 V371 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H416 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H424 V491 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H432 V491 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 131 H400 V611 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H818 V371 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H826 V371 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H834 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H842 V491 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 251 H810 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 251 H1228 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 371 H416 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 371 H834 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 371 H1252 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 491 H400 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 491 H818 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 491 H1236 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 611 H424 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><rect x="45" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="135" font-size="13" text-anchor="middle" fill="#17314b">Application / Workflows</text><rect x="455" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="135" font-size="13" text-anchor="middle" fill="#17314b">ReadModels / Reporting / Documents</text><rect x="865" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="135" font-size="13" text-anchor="middle" fill="#17314b">HTTP / Jobs / Console</text><rect x="45" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="255" font-size="13" text-anchor="middle" fill="#17314b">Shared : types / erreurs / horloge / audit</text><rect x="455" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="255" font-size="13" text-anchor="middle" fill="#17314b">Identity</text><rect x="865" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="255" font-size="13" text-anchor="middle" fill="#17314b">Reception</text><rect x="45" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="375" font-size="13" text-anchor="middle" fill="#17314b">Dossiers</text><rect x="455" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="375" font-size="13" text-anchor="middle" fill="#17314b">Diagnostic</text><rect x="865" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="375" font-size="13" text-anchor="middle" fill="#17314b">Quotes</text><rect x="45" y="465" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="495" font-size="13" text-anchor="middle" fill="#17314b">Stock</text><rect x="455" y="465" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="495" font-size="13" text-anchor="middle" fill="#17314b">Interventions</text><rect x="865" y="465" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="495" font-size="13" text-anchor="middle" fill="#17314b">Finance</text><rect x="45" y="585" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="615" font-size="13" text-anchor="middle" fill="#17314b">Settings</text><text x="45" y="710" font-size="18" font-weight="bold" fill="#17314b">Registre des dépendances orientées</text><text x="45" y="738" font-size="13" fill="#253a4c">HTTP / Jobs / Console → Application / Workflows : commandes</text><text x="45" y="761" font-size="13" fill="#253a4c">HTTP / Jobs / Console → ReadModels / Reporting / Documents : lectures</text><text x="45" y="784" font-size="13" fill="#253a4c">Application / Workflows → Identity : contrat</text><text x="45" y="807" font-size="13" fill="#253a4c">Application / Workflows → Reception : contrat</text><text x="45" y="830" font-size="13" fill="#253a4c">Application / Workflows → Dossiers : contrat</text><text x="45" y="853" font-size="13" fill="#253a4c">Application / Workflows → Diagnostic : contrat</text><text x="45" y="876" font-size="13" fill="#253a4c">Application / Workflows → Quotes : contrat</text><text x="45" y="899" font-size="13" fill="#253a4c">Application / Workflows → Stock : contrat</text><text x="45" y="922" font-size="13" fill="#253a4c">Application / Workflows → Interventions : contrat</text><text x="45" y="945" font-size="13" fill="#253a4c">Application / Workflows → Finance : contrat</text><text x="45" y="968" font-size="13" fill="#253a4c">Application / Workflows → Settings : contrat</text><text x="45" y="991" font-size="13" fill="#253a4c">ReadModels / Reporting / Documents → Dossiers : projection</text><text x="45" y="1014" font-size="13" fill="#253a4c">ReadModels / Reporting / Documents → Quotes : projection</text><text x="45" y="1037" font-size="13" fill="#253a4c">ReadModels / Reporting / Documents → Stock : projection</text><text x="45" y="1060" font-size="13" fill="#253a4c">ReadModels / Reporting / Documents → Finance : projection</text><text x="45" y="1083" font-size="13" fill="#253a4c">Identity → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1106" font-size="13" fill="#253a4c">Reception → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1129" font-size="13" fill="#253a4c">Dossiers → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1152" font-size="13" fill="#253a4c">Diagnostic → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1175" font-size="13" fill="#253a4c">Quotes → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1198" font-size="13" fill="#253a4c">Stock → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1221" font-size="13" fill="#253a4c">Interventions → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1244" font-size="13" fill="#253a4c">Finance → Shared : types / erreurs / horloge / audit : types</text><text x="45" y="1267" font-size="13" fill="#253a4c">Settings → Shared : types / erreurs / horloge / audit : types</text></g></svg>
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-03.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-03.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DBK-03 — TX09 : accord et disponibilité (v0.15)
component "Client propriétaire / décision" as REQ
component "Gardes / version en vigueur" as G
component "Quotes : décision" as Q
component "Stock : vérifier lot complet" as S
component "Réserver lot entier" as YES
component "Aucune réserve partielle" as NO
component "Dossiers : PRET_TRAVAUX" as READY
component "Dossiers : ATTENTE_PIECES" as WAIT
component "Commit cohérent" as COM
component "Erreur technique : rollback" as ERR
REQ --> G
G --> Q : admissible
Q --> S
S --> YES : suffisant
S --> NO : insuffisant
YES --> READY
NO --> WAIT
READY --> COM
WAIT --> COM
Q --> ERR : panne
YES --> ERR : panne
@enduml
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-03.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-03.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 923" width="1260" height="923"><title>DBK-03 — TX09 : accord et disponibilité</title><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#60788b"/></marker></defs><rect width="100%" height="100%" fill="#fff"/><g font-family="Arial,sans-serif"><text x="45" y="38" font-size="24" font-weight="bold" fill="#17314b">DBK-03 — TX09 : accord et disponibilité</text><text x="45" y="65" font-size="14" fill="#536a82">v0.15 — architecture validée, noms techniques indicatifs</text><path d="M385 131 H400 V131 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H818 V131 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 131 H1236 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 251 H424 V251 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 251 H432 V251 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 251 H810 V371 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 251 H1228 V371 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 371 H416 V371 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 371 H834 V371 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 131 H1252 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 251 H810 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><rect x="45" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="135" font-size="13" text-anchor="middle" fill="#17314b">Client propriétaire / décision</text><rect x="455" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="135" font-size="13" text-anchor="middle" fill="#17314b">Gardes / version en vigueur</text><rect x="865" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="135" font-size="13" text-anchor="middle" fill="#17314b">Quotes : décision</text><rect x="45" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="255" font-size="13" text-anchor="middle" fill="#17314b">Stock : vérifier lot complet</text><rect x="455" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="255" font-size="13" text-anchor="middle" fill="#17314b">Réserver lot entier</text><rect x="865" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="255" font-size="13" text-anchor="middle" fill="#17314b">Aucune réserve partielle</text><rect x="45" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="375" font-size="13" text-anchor="middle" fill="#17314b">Dossiers : PRET_TRAVAUX</text><rect x="455" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="375" font-size="13" text-anchor="middle" fill="#17314b">Dossiers : ATTENTE_PIECES</text><rect x="865" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="375" font-size="13" text-anchor="middle" fill="#17314b">Commit cohérent</text><rect x="45" y="465" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="495" font-size="13" text-anchor="middle" fill="#17314b">Erreur technique : rollback</text><text x="45" y="590" font-size="18" font-weight="bold" fill="#17314b">Registre des dépendances orientées</text><text x="45" y="618" font-size="13" fill="#253a4c">Client propriétaire / décision → Gardes / version en vigueur</text><text x="45" y="641" font-size="13" fill="#253a4c">Gardes / version en vigueur → Quotes : décision : admissible</text><text x="45" y="664" font-size="13" fill="#253a4c">Quotes : décision → Stock : vérifier lot complet</text><text x="45" y="687" font-size="13" fill="#253a4c">Stock : vérifier lot complet → Réserver lot entier : suffisant</text><text x="45" y="710" font-size="13" fill="#253a4c">Stock : vérifier lot complet → Aucune réserve partielle : insuffisant</text><text x="45" y="733" font-size="13" fill="#253a4c">Réserver lot entier → Dossiers : PRET_TRAVAUX</text><text x="45" y="756" font-size="13" fill="#253a4c">Aucune réserve partielle → Dossiers : ATTENTE_PIECES</text><text x="45" y="779" font-size="13" fill="#253a4c">Dossiers : PRET_TRAVAUX → Commit cohérent</text><text x="45" y="802" font-size="13" fill="#253a4c">Dossiers : ATTENTE_PIECES → Commit cohérent</text><text x="45" y="825" font-size="13" fill="#253a4c">Quotes : décision → Erreur technique : rollback : panne</text><text x="45" y="848" font-size="13" fill="#253a4c">Réserver lot entier → Erreur technique : rollback : panne</text></g></svg>
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-04.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-04.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DBK-04 — Finance : calcul et gardes D38 (v0.15)
component "Issue connue" as ISS
component "Accord historique / diagnostic" as H
component "Frais nets / coûts historiques" as F
component "FinalAmountCalculator / Brick Math" as CAL
component "Plafond / preuves / HALF_UP" as CAP
component "TX16 : situation unique" as TX
component "TX16-R : rectifier si D43" as RECT
component "TX17 : encaissement intégral" as PAY
component "TX18 : correction / remboursement" as COR
component "TX22 : restitution si gardes" as RET
component "Refus / aucune finalisation" as BLOCK
ISS --> CAL
H --> CAL
F --> CAL
CAL --> CAP
CAP --> TX : admissible
CAP --> BLOCK : inadmissible
TX --> RECT : aucun paiement historique
TX --> PAY : solde positif
RECT --> PAY : solde positif
PAY --> COR : G / intégral
TX --> RET : zéro
PAY --> RET : solde nul
COR --> RET : si admissible
@enduml
```


---

## Original file: `docs/04-architecture/backend-design/diagrams/DBK-04.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/backend-design/diagrams/DBK-04.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1260 969" width="1260" height="969"><title>DBK-04 — Finance : calcul et gardes D38</title><defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#60788b"/></marker></defs><rect width="100%" height="100%" fill="#fff"/><g font-family="Arial,sans-serif"><text x="45" y="38" font-size="24" font-weight="bold" fill="#17314b">DBK-04 — Finance : calcul et gardes D38</text><text x="45" y="65" font-size="14" fill="#536a82">v0.15 — architecture validée, noms techniques indicatifs</text><path d="M385 131 H400 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 131 H818 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 131 H1236 V251 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 251 H424 V251 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 251 H842 V251 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 251 H810 V491 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 251 H1228 V371 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 251 H1236 V371 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M385 371 H424 V371 H455" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 371 H842 V371 H865" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 251 H1220 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M795 371 H818 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><path d="M1205 371 H1236 V491 H45" stroke="#60788b" opacity=".7" fill="none" marker-end="url(#arrow)"/><rect x="45" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="135" font-size="13" text-anchor="middle" fill="#17314b">Issue connue</text><rect x="455" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="135" font-size="13" text-anchor="middle" fill="#17314b">Accord historique / diagnostic</text><rect x="865" y="105" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="135" font-size="13" text-anchor="middle" fill="#17314b">Frais nets / coûts historiques</text><rect x="45" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="255" font-size="13" text-anchor="middle" fill="#17314b">FinalAmountCalculator / Brick Math</text><rect x="455" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="255" font-size="13" text-anchor="middle" fill="#17314b">Plafond / preuves / HALF_UP</text><rect x="865" y="225" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="255" font-size="13" text-anchor="middle" fill="#17314b">TX16 : situation unique</text><rect x="45" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="375" font-size="13" text-anchor="middle" fill="#17314b">TX16-R : rectifier si D43</text><rect x="455" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="375" font-size="13" text-anchor="middle" fill="#17314b">TX17 : encaissement intégral</text><rect x="865" y="345" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="1035" y="375" font-size="13" text-anchor="middle" fill="#17314b">TX18 : correction / remboursement</text><rect x="45" y="465" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="215" y="495" font-size="13" text-anchor="middle" fill="#17314b">TX22 : restitution si gardes</text><rect x="455" y="465" width="340" height="52" rx="6" fill="#edf3f7" stroke="#385c76"/><text x="625" y="495" font-size="13" text-anchor="middle" fill="#17314b">Refus / aucune finalisation</text><text x="45" y="590" font-size="18" font-weight="bold" fill="#17314b">Registre des dépendances orientées</text><text x="45" y="618" font-size="13" fill="#253a4c">Issue connue → FinalAmountCalculator / Brick Math</text><text x="45" y="641" font-size="13" fill="#253a4c">Accord historique / diagnostic → FinalAmountCalculator / Brick Math</text><text x="45" y="664" font-size="13" fill="#253a4c">Frais nets / coûts historiques → FinalAmountCalculator / Brick Math</text><text x="45" y="687" font-size="13" fill="#253a4c">FinalAmountCalculator / Brick Math → Plafond / preuves / HALF_UP</text><text x="45" y="710" font-size="13" fill="#253a4c">Plafond / preuves / HALF_UP → TX16 : situation unique : admissible</text><text x="45" y="733" font-size="13" fill="#253a4c">Plafond / preuves / HALF_UP → Refus / aucune finalisation : inadmissible</text><text x="45" y="756" font-size="13" fill="#253a4c">TX16 : situation unique → TX16-R : rectifier si D43 : aucun paiement historique</text><text x="45" y="779" font-size="13" fill="#253a4c">TX16 : situation unique → TX17 : encaissement intégral : solde positif</text><text x="45" y="802" font-size="13" fill="#253a4c">TX16-R : rectifier si D43 → TX17 : encaissement intégral : solde positif</text><text x="45" y="825" font-size="13" fill="#253a4c">TX17 : encaissement intégral → TX18 : correction / remboursement : G / intégral</text><text x="45" y="848" font-size="13" fill="#253a4c">TX16 : situation unique → TX22 : restitution si gardes : zéro</text><text x="45" y="871" font-size="13" fill="#253a4c">TX17 : encaissement intégral → TX22 : restitution si gardes : solde nul</text><text x="45" y="894" font-size="13" fill="#253a4c">TX18 : correction / remboursement → TX22 : restitution si gardes : si admissible</text></g></svg>
```


---

## Original file: `docs/04-architecture/database-design/01-mld.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/01-mld.md)

# MLD — 30 tables métier + journal technique générique (v0.14)

PK id, FK suffixe _id ; U = unicité, ? = nullable, G = généré ; pas de table supplémentaire pour les cinq composants transversaux. Les cardinalités minimales 1..* du journal et des versions exigent création atomique, pas une FK seule.

| Module | Relation | Attributs (PK / FK / valeurs) |
| --- | --- | --- |
| Identity | utilisateurs | id [PK], public_id, email, mot_de_passe_hash, nom, prenom, actif, role, email_verifie_le? |
| Reception | clients | id [PK], public_id, nom, prenom, telephone?, email_contact?, utilisateur_id [FK]? |
| Reception | categories_appareil | id [PK], public_id, libelle |
| Reception | appareils | id [PK], public_id, designation, marque?, modele?, numero_serie?, client_id [FK], categorie_id [FK] |
| Dossiers | dossiers_reparation | id [PK], public_id, reference, recu_le, motif_depot, avancement, resultat, fin_sans_travaux_le?, appareil_actif_id [G]?, appareil_id [FK], receptionne_par_id [FK] |
| Dossiers | affectations_technicien | id [PK], affecte_le, dossier_id [FK], technicien_id [FK], auteur_id [FK] |
| Dossiers | historiques_statut | id [PK], avant?, apres, resultat_avant?, resultat_apres, survenu_le, origine, motif?, code_action, dossier_id [FK], initiateur_id [FK]? |
| Dossiers | annulations | id [PK], annule_le, motif, travaux_commences, role_auteur_au_moment, resultat_au_moment, dossier_id [FK], auteur_id [FK] |
| Dossiers | abandons | id [PK], signale_le, motif_signalement, decide_le?, motif_decision?, decision, dossier_id [FK], signale_par_id [FK], decide_par_id [FK]? |
| Dossiers | restitutions | id [PK], restitue_le, resultat_conserve, solde_au_moment, dossier_id [FK], remis_par_id [FK] |
| Diagnostic | tarifs_diagnostic | id [PK], montant, modifie_le, categorie_id [FK], modifie_par_id [FK] |
| Diagnostic | accords_diagnostic | id [PK], public_id, montant_accepte, accepte_le, version_conditions?, preuve_accord, dossier_id [FK], client_signataire_id [FK] |
| Diagnostic | diagnostics | id [PK], public_id, commence_le?, realise_le?, constats, conclusion?, dossier_id [FK], accord_id [FK], technicien_id [FK] |
| Support transversal | journal_technique | id [PK], type_entite, entite_id [lien logique], type_evenement, survenu_le, origine, auteur_id [FK]?, dossier_id [FK]?, donnees |
| Settings | parametres_atelier | id [PK], duree_validite_devis_jours, duree_reservation_secondes? |
| Quotes | devis | id [PK], public_id, reference, dossier_id [FK] |
| Quotes | versions_devis | id [PK], public_id, numero, creee_le, soumise_le?, expire_le?, remplacee_le?, montant_diagnostic, remise, devis_en_vigueur_id [G]?, devis_id [FK], dossier_id [FK], createur_id [FK], gerant_remise_id [FK]? |
| Quotes | lignes_devis | id [PK], type, libelle, quantite, prix_unitaire, version_id [FK], piece_id [FK]? |
| Quotes | decisions_devis | id [PK], choix, decide_le, version_id [FK], client_decideur_id [FK] |
| Interventions | interventions | id [PK], public_id, debut_le?, fin_le?, etat, operations_realisees, observations?, dossier_id [FK], version_id [FK], affectation_id [FK] |
| Interventions | tests_techniques | id [PK], libelle, realise_le, resultat, observations?, intervention_id [FK], realise_par_id [FK] |
| Stock | pieces | id [PK], public_id, reference, designation, seuil_minimal, stock_physique, cump, stock_reserve, stock_disponible [G] |
| Stock | demandes_piece | id [PK], public_id, quantite, demandee_le, motif?, dossier_id [FK], piece_id [FK], demandeur_id [FK] |
| Stock | reservations_stock | id [PK], public_id, quantite_initiale, creee_le, reference_operation, expire_le, version_id [FK], dossier_id [FK], piece_id [FK] |
| Stock | evenements_reservation | id [PK], type, quantite, survenu_le, origine, motif?, reservation_id [FK], initiateur_id [FK]? |
| Stock | mouvements_stock | id [PK], public_id, type, quantite, date_mouvement, cout_unitaire_historique?, motif?, piece_id [FK], responsable_id [FK], reservation_id [FK]?, intervention_id [FK]?, dossier_id [FK]?, sortie_origine_id [FK]? |
| Finance | frais_reels | id [PK], public_id, nature, libelle, montant, engage_le, justificatif, preuve_autorisation, quantite_imputee?, dossier_id [FK], version_id [FK], sortie_id [FK]?, saisi_par_id [FK] |
| Finance | situations_financieres | id [PK], public_id, montant_final, finalise_le, base_calcul, dossier_id [FK], version_base_id [FK]?, finalise_par_id [FK] |
| Finance | paiements | id [PK], public_id, montant, encaisse_le, mode, reference_recu, invalide_le?, situation_valide_id [G]?, situation_id [FK], encaisse_par_id [FK] |
| Finance | corrections_paiement | id [PK], public_id, type, montant, motif, decision_dette, corrige_le, paiement_id [FK], auteur_id [FK] |
| Finance | rectifications_montant | id [PK], public_id, ancien_montant, nouveau_montant, rectifie_le, motif, justificatifs, reference_base_calcul, base_calcul_avant, situation_id [FK], auteur_id [FK] |

## Journal technique générique — BD-03 / D32

La table journal_technique remplace la table dédiée aux investigations. Elle ne remplace ni HistoriqueStatut ni les journaux métier de stock et finance. Les 30 classes, 64 AS et 17 énumérations restent inchangées. Les neuf colonnes du journal sont une structure candidate, pas une nouvelle classe métier.

Pour D32 : type_entite=DIAGNOSTIC, entite_id=diagnostics.id, type_evenement=INVESTIGATION_DIAGNOSTIC, origine=MANUELLE, auteur_id et dossier_id obligatoires. Le workflow vérifie diagnostic du même dossier, affectation unique, technicien actif et autorisé, absence de fin incompatible, payload valide (constats non vides ; conclusion complémentaire facultative). Écriture append-only dans la même transaction ; auteur et instant serveur UTC. Constats initiaux et conclusion historique finalisée intacts, tarif unique. Aucun événement différé comme preuve de l'investigation.

La cible polymorphe n'a pas de FK SQL universelle : contrôler type, existence et appartenance sous verrou approprié ; interdire suppression laissant une trace orpheline. Les FK auteur/dossier RESTRICT sont réelles. Lecture filtrée selon droits. Aucun mot de passe, jeton ou secret dans le payload. Liste des événements, schéma/version payload, contrôle append-only, accès, rétention et protection de preuve à préciser 4.7–4.8 ; ne jamais purger une preuve métier requise. Le journal n'est pas une seconde source d'état.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).



---

## Original file: `docs/04-architecture/database-design/02-dictionnaire.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/02-dictionnaire.md)

# Dictionnaire de données — v0.14

Base v0.13 ; décisions BD validées en v0.14. N = NOT NULL, Y = NULL permis. Tous les identifiants internes sont BIGINT UNSIGNED sauf singleton parametres_atelier ; public_id est ULID sur les ressources principales identifiées. Texte libre utf8mb4 ; codes métier et ULID collation binaire ASCII validée. Aucun DEFAULT implicite hors indiqué. DATETIME(6) UTC, horloge serveur ; tailles DECIMAL validées par D38-A, autres longueurs candidates à vérifier. Les champs calculés ne sont pas éditables.

## utilisateurs — Utilisateur

Identity : Identité et rôle unique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| email | VARCHAR(254) | N | Adresse canonisée ; unique |
| mot_de_passe_hash | VARCHAR(255) | N | Hash uniquement ; colonne technique nécessaire à AT-12 |
| nom | VARCHAR(120) | N |  |
| prenom | VARCHAR(120) | N |  |
| actif | TINYINT UNSIGNED | N | Défaut proposé 1 ; 0/1 |
| role | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Role |
| email_verifie_le | DATETIME(6) | Y | Preuve de vérification |

**UNIQUE :** public_id; email. **Index candidats :** FK indexées ; PK.

## clients — Client

Reception : Fiche indépendante du compte ; anciennes fiches conservées

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| nom | VARCHAR(120) | N |  |
| prenom | VARCHAR(120) | N |  |
| telephone | VARCHAR(32) | Y | Pas numérique |
| email_contact | VARCHAR(254) | Y | Coordonnée non identifiante |
| utilisateur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ; Compte CLIENT uniquement, aucun rattachement historique |

**UNIQUE :** public_id; utilisateur_id. **Index candidats :** FK indexées ; PK.

## categories_appareil — CategorieAppareil

Reception : Catégorie de matériel

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| libelle | VARCHAR(150) | N |  |

**UNIQUE :** public_id. **Index candidats :** FK indexées ; PK.

## appareils — Appareil

Reception : Appareil et propriétaire

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| designation | VARCHAR(180) | N |  |
| marque | VARCHAR(120) | Y |  |
| modele | VARCHAR(120) | Y |  |
| numero_serie | VARCHAR(150) | Y | Non unique : absent ou non fiable |
| client_id | BIGINT UNSIGNED | N | FK → clients.id ;  |
| categorie_id | BIGINT UNSIGNED | N | FK → categories_appareil.id ;  |

**UNIQUE :** public_id. **Index candidats :** FK indexées ; PK.

## dossiers_reparation — DossierReparation

Dossiers : Avancement et résultat distincts

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| reference | VARCHAR(64) | N | Référence métier unique |
| recu_le | DATETIME(6) | N | Heure serveur UTC |
| motif_depot | TEXT | N |  |
| avancement | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Avancement |
| resultat | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| fin_sans_travaux_le | DATETIME(6) | Y | Marqueur technique D40 ; auteur/motif dans journal |
| appareil_actif_id | BIGINT UNSIGNED | Y | GENERATED VIRTUAL: CASE WHEN avancement <> CLOTURE THEN appareil_id ELSE NULL END ; UNIQUE |
| appareil_id | BIGINT UNSIGNED | N | FK → appareils.id ;  |
| receptionne_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; reference; appareil_actif_id. **Index candidats :** avancement, recu_le; appareil_id, recu_le.

## affectations_technicien — AffectationTechnicien

Dossiers : Affectation unique et non remplaçable

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| affecte_le | DATETIME(6) | N |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| technicien_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** dossier_id; id, dossier_id. **Index candidats :** technicien_id, dossier_id.

## historiques_statut — HistoriqueStatut

Dossiers : Journal immuable ; trace initiale et fin explicite

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| avant | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | Y | Domaine Avancement |
| apres | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Avancement |
| resultat_avant | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | Y | Domaine ResultatTechnique |
| resultat_apres | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| survenu_le | DATETIME(6) | N |  |
| origine | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine OrigineAction |
| motif | TEXT | Y | Motif si requis |
| code_action | VARCHAR(64) | N | Discriminant technique proposé (dont FIN_SANS_TRAVAUX) |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| initiateur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** dossier_id, survenu_le, id.

## annulations — Annulation

Dossiers : Annulation définitive, distincte de clôture

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| annule_le | DATETIME(6) | N |  |
| motif | TEXT | N |  |
| travaux_commences | TINYINT UNSIGNED | N |  |
| role_auteur_au_moment | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Role |
| resultat_au_moment | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** dossier_id. **Index candidats :** FK indexées ; PK.

## abandons — Abandon

Dossiers : Signalement puis décision officielle éventuelle

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| signale_le | DATETIME(6) | N |  |
| motif_signalement | TEXT | N |  |
| decide_le | DATETIME(6) | Y |  |
| motif_decision | TEXT | Y |  |
| decision | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine DecisionAbandon |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| signale_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| decide_par_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** dossier_id, signale_le.

## restitutions — Restitution

Dossiers : Une remise réelle et historique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| restitue_le | DATETIME(6) | N |  |
| resultat_conserve | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| solde_au_moment | DECIMAL(15,2) | N | Snapshot du solde à la remise |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| remis_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** dossier_id. **Index candidats :** FK indexées ; PK.

## tarifs_diagnostic — TarifDiagnostic

Diagnostic : Tarif courant par catégorie

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| montant | DECIMAL(15,2) | N |  |
| modifie_le | DATETIME(6) | N |  |
| categorie_id | BIGINT UNSIGNED | N | FK → categories_appareil.id ;  |
| modifie_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** categorie_id. **Index candidats :** FK indexées ; PK.

## accords_diagnostic — AccordDiagnostic

Diagnostic : Consentement immuable horodaté

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| montant_accepte | DECIMAL(15,2) | N |  |
| accepte_le | DATETIME(6) | N |  |
| version_conditions | VARCHAR(128) | Y | Nullable UML ; version conservée si applicable, sinon snapshot dans preuve |
| preuve_accord | TEXT | N | Preuve immuable : référence/snapshot des conditions et confirmation ; format 4.7 ouvert |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| client_signataire_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; dossier_id; id, dossier_id. **Index candidats :** FK indexées ; PK.

## diagnostics — Diagnostic

Diagnostic : Un diagnostic logique ; tarif issu de accord

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| commence_le | DATETIME(6) | Y |  |
| realise_le | DATETIME(6) | Y |  |
| constats | TEXT | N | Constats initiaux ; ajouts tracés |
| conclusion | TEXT | Y |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| accord_id | BIGINT UNSIGNED | N | FK → accords_diagnostic.id ;  |
| technicien_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; dossier_id; accord_id. **Index candidats :** FK indexées ; PK.

## journal_technique — Support transversal générique (BD-03)

Journal append-only ; structure candidate.

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| type_entite | VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin | N | Discriminant technique contrôlé ; liste finale 4.7 |
| entite_id | BIGINT UNSIGNED | N | Identifiant interne cible ; lien logique polymorphe, pas de FK générique |
| type_evenement | VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin | N | Code contrôlé ; INVESTIGATION_DIAGNOSTIC candidat pour D32 |
| survenu_le | DATETIME(6) | N | Instant serveur UTC explicite |
| origine | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | OrigineAction ; MANUELLE pour D32 |
| auteur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ; obligatoire pour D32 et action manuelle |
| dossier_id | BIGINT UNSIGNED | Y | FK → dossiers_reparation.id ; obligatoire pour D32 |
| donnees | JSON | N | Payload structuré/versionné ; D32 constats et conclusion complémentaire facultative ; aucun secret |

**UNIQUE :** —. **Index candidats :** type_entite, entite_id, survenu_le, id ; dossier_id, survenu_le, id.

## parametres_atelier — ParametresAtelier

Settings : Singleton atelier ; identifiant technique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | TINYINT UNSIGNED | N | PK fixe 1, sans AUTO_INCREMENT |
| duree_validite_devis_jours | INT UNSIGNED | N | DEFAULT 15 |
| duree_reservation_secondes | INT UNSIGNED | Y | Unité candidate, aucune valeur par défaut ; doit être configurée avant réservation |

**UNIQUE :** —. **Index candidats :** FK indexées ; PK.

## devis — Devis

Quotes : Un devis logique, plusieurs versions

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| reference | VARCHAR(64) | N | Référence métier unique |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |

**UNIQUE :** public_id; dossier_id; reference; id, dossier_id. **Index candidats :** FK indexées ; PK.

## versions_devis — VersionDevis

Quotes : Version historique ; courante si remplacee_le NULL

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| numero | INT UNSIGNED | N | Ordre positif par devis |
| creee_le | DATETIME(6) | N |  |
| soumise_le | DATETIME(6) | Y | Contenu figé dès soumission |
| expire_le | DATETIME(6) | Y | Échéance de décision figée |
| remplacee_le | DATETIME(6) | Y |  |
| montant_diagnostic | DECIMAL(15,2) | N | Snapshot |
| remise | DECIMAL(15,2) | N | Remise fixe MAD hors diagnostic (D38-D) |
| devis_en_vigueur_id | BIGINT UNSIGNED | Y | GENERATED VIRTUAL: CASE WHEN remplacee_le IS NULL THEN devis_id ELSE NULL END ; UNIQUE |
| devis_id | BIGINT UNSIGNED | N | FK → devis.id ;  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ; Redondance contrôlée pour FK composites, même dossier que devis |
| createur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| gerant_remise_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; devis_id, numero; devis_en_vigueur_id; id, dossier_id. **Index candidats :** FK indexées ; PK.

## lignes_devis — LigneDevis

Quotes : Prix et libellé commerciaux historiques

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeLigneDevis |
| libelle | VARCHAR(255) | N |  |
| quantite | INT UNSIGNED | N |  |
| prix_unitaire | DECIMAL(15,2) | N |  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| piece_id | BIGINT UNSIGNED | Y | FK → pieces.id ;  |

**UNIQUE :** —. **Index candidats :** FK indexées ; PK.

## decisions_devis — DecisionDevis

Quotes : Décision terminale, immuable

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| choix | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ChoixDevis |
| decide_le | DATETIME(6) | N |  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| client_decideur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** version_id. **Index candidats :** FK indexées ; PK.

## interventions — Intervention

Interventions : Tentative planifiable avant sortie

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| debut_le | DATETIME(6) | Y | Premier début de cette tentative ; jamais effacé |
| fin_le | DATETIME(6) | Y |  |
| etat | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine EtatIntervention |
| operations_realisees | TEXT | N | Texte éventuellement vide à planification |
| observations | TEXT | Y |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| affectation_id | BIGINT UNSIGNED | N | FK → affectations_technicien.id ;  |

**UNIQUE :** public_id; id, dossier_id. **Index candidats :** dossier_id, debut_le.

## tests_techniques — TestTechnique

Interventions : Résultats techniques, historique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| libelle | VARCHAR(255) | N |  |
| realise_le | DATETIME(6) | N |  |
| resultat | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTest |
| observations | TEXT | Y |  |
| intervention_id | BIGINT UNSIGNED | N | FK → interventions.id ;  |
| realise_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** intervention_id, realise_le.

## pieces — Piece

Stock : Référence et stock physique ; CUMP courant

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| reference | VARCHAR(64) | N | Unique |
| designation | VARCHAR(180) | N |  |
| seuil_minimal | INT UNSIGNED | N |  |
| stock_physique | INT UNSIGNED | N | Valeur matérialisée ; initial 0 proposé |
| cump | DECIMAL(19,6) | N | 6 décimales HALF_UP ; zéro si physique nul (D38-C) |
| stock_reserve | INT UNSIGNED | N | Projection matérialisée transactionnelle ; initial 0 proposé |
| stock_disponible | INT UNSIGNED | N | GENERATED VIRTUAL: stock_physique - stock_reserve |

**UNIQUE :** public_id; reference. **Index candidats :** FK indexées ; PK.

## demandes_piece — DemandePiece

Stock : Besoin technique sans effet physique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| quantite | INT UNSIGNED | N |  |
| demandee_le | DATETIME(6) | N |  |
| motif | TEXT | Y |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| piece_id | BIGINT UNSIGNED | N | FK → pieces.id ;  |
| demandeur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id. **Index candidats :** dossier_id, piece_id.

## reservations_stock — ReservationStock

Stock : Quantité réservée historiquement ; lot commun

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| quantite_initiale | INT UNSIGNED | N |  |
| creee_le | DATETIME(6) | N |  |
| reference_operation | VARCHAR(64) | N | Identifiant lot, non unique seul ; idempotence 4.8 |
| expire_le | DATETIME(6) | N | Échéance candidate D44, politique à confirmer |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| piece_id | BIGINT UNSIGNED | N | FK → pieces.id ;  |

**UNIQUE :** public_id; id, dossier_id, piece_id; reference_operation, piece_id. **Index candidats :** piece_id, expire_le; version_id, piece_id.

## evenements_reservation — EvenementReservation

Stock : Journal immuable réservation/libération

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeEvenementReservation |
| quantite | INT UNSIGNED | N |  |
| survenu_le | DATETIME(6) | N |  |
| origine | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine OrigineAction |
| motif | TEXT | Y |  |
| reservation_id | BIGINT UNSIGNED | N | FK → reservations_stock.id ;  |
| initiateur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** reservation_id, type, survenu_le.

## mouvements_stock — MouvementStock

Stock : Journal physique, retour et perte liés à sortie origine

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeMouvementStock |
| quantite | INT UNSIGNED | N |  |
| date_mouvement | DATETIME(6) | N |  |
| cout_unitaire_historique | DECIMAL(19,6) | Y | Coût historique à 6 décimales (D38-A/B) |
| motif | TEXT | Y |  |
| piece_id | BIGINT UNSIGNED | N | FK → pieces.id ;  |
| responsable_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| reservation_id | BIGINT UNSIGNED | Y | FK → reservations_stock.id ;  |
| intervention_id | BIGINT UNSIGNED | Y | FK → interventions.id ;  |
| dossier_id | BIGINT UNSIGNED | Y | FK → dossiers_reparation.id ;  |
| sortie_origine_id | BIGINT UNSIGNED | Y | FK → mouvements_stock.id ;  |

**UNIQUE :** public_id; id, piece_id. **Index candidats :** piece_id, date_mouvement, id; reservation_id, type; sortie_origine_id, type.

## frais_reels — FraisReel

Finance : Frais hors diagnostic, preuve autorisation et dépense

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| nature | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine NatureFrais |
| libelle | VARCHAR(255) | N |  |
| montant | DECIMAL(15,2) | N |  |
| engage_le | DATETIME(6) | N |  |
| justificatif | TEXT | N | Format et stockage privé à définir 4.7 |
| preuve_autorisation | TEXT | N |  |
| quantite_imputee | INT UNSIGNED | Y | Si pièce |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| sortie_id | BIGINT UNSIGNED | Y | FK → mouvements_stock.id ;  |
| saisi_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id. **Index candidats :** dossier_id, engage_le.

## situations_financieres — SituationFinanciere

Finance : Absente avant finalisation ; montant courant et base historique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| montant_final | DECIMAL(15,2) | N |  |
| finalise_le | DATETIME(6) | N |  |
| base_calcul | TEXT | N | Snapshot technique du calcul ; format à préciser ; mis à jour uniquement avec rectification tracée |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| version_base_id | BIGINT UNSIGNED | Y | FK → versions_devis.id ; Dernier accepté applicable, NULL sans devis accepté |
| finalise_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ; Auteur finalisation (support audit) |

**UNIQUE :** public_id; dossier_id; version_base_id. **Index candidats :** FK indexées ; PK.

## paiements — Paiement

Finance : Encaissements historiques, espèces uniquement

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| montant | DECIMAL(15,2) | N |  |
| encaisse_le | DATETIME(6) | N |  |
| mode | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ModePaiement (ESPECES) |
| reference_recu | VARCHAR(64) | N | Référence technique ; reçu réel seulement |
| invalide_le | DATETIME(6) | Y | Projection synchronisée à la correction, NULL tant que valide |
| situation_valide_id | BIGINT UNSIGNED | Y | GENERATED VIRTUAL: CASE WHEN invalide_le IS NULL THEN situation_id ELSE NULL END ; UNIQUE |
| situation_id | BIGINT UNSIGNED | N | FK → situations_financieres.id ;  |
| encaisse_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; reference_recu; situation_valide_id. **Index candidats :** situation_id, encaisse_le.

## corrections_paiement — CorrectionPaiement

Finance : Correction fictive ou remboursement réel intégral

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeCorrection |
| montant | DECIMAL(15,2) | N |  |
| motif | TEXT | N |  |
| decision_dette | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine DecisionDette |
| corrige_le | DATETIME(6) | N |  |
| paiement_id | BIGINT UNSIGNED | N | FK → paiements.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; paiement_id. **Index candidats :** FK indexées ; PK.

## rectifications_montant — RectificationMontant

Finance : Journal financier distinct, immuable

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| ancien_montant | DECIMAL(15,2) | N |  |
| nouveau_montant | DECIMAL(15,2) | N |  |
| rectifie_le | DATETIME(6) | N |  |
| motif | TEXT | N |  |
| justificatifs | TEXT | N |  |
| reference_base_calcul | TEXT | N | Preuve de recalcul ; format à déterminer |
| base_calcul_avant | TEXT | N | Snapshot technique de la base précédente |
| situation_id | BIGINT UNSIGNED | N | FK → situations_financieres.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id. **Index candidats :** situation_id, rectifie_le, id.

## Montants — BD-08 / D38

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.

## Dates — BD-09

DATETIME(6) UTC, horloge serveur de confiance. DATETIME ne convertit pas automatiquement les fuseaux : normaliser en UTC à l'écriture et interpréter comme UTC à la lecture ; préciser formats API, affichage et configuration de connexion en 4.5/4.7. Aucun DEFAULT/ON UPDATE implicite sur événements historiques. Les échéances sont comparées à l'instant serveur, pas à l'heure client ; décision strictement avant échéance. Pas de TIMESTAMP(6) retenu.

## Journal technique générique — BD-03 / D32

La table journal_technique remplace la table dédiée aux investigations. Elle ne remplace ni HistoriqueStatut ni les journaux métier de stock et finance. Les 30 classes, 64 AS et 17 énumérations restent inchangées. Les neuf colonnes du journal sont une structure candidate, pas une nouvelle classe métier.

Pour D32 : type_entite=DIAGNOSTIC, entite_id=diagnostics.id, type_evenement=INVESTIGATION_DIAGNOSTIC, origine=MANUELLE, auteur_id et dossier_id obligatoires. Le workflow vérifie diagnostic du même dossier, affectation unique, technicien actif et autorisé, absence de fin incompatible, payload valide (constats non vides ; conclusion complémentaire facultative). Écriture append-only dans la même transaction ; auteur et instant serveur UTC. Constats initiaux et conclusion historique finalisée intacts, tarif unique. Aucun événement différé comme preuve de l'investigation.

La cible polymorphe n'a pas de FK SQL universelle : contrôler type, existence et appartenance sous verrou approprié ; interdire suppression laissant une trace orpheline. Les FK auteur/dossier RESTRICT sont réelles. Lecture filtrée selon droits. Aucun mot de passe, jeton ou secret dans le payload. Liste des événements, schéma/version payload, contrôle append-only, accès, rétention et protection de preuve à préciser 4.7–4.8 ; ne jamais purger une preuve métier requise. Le journal n'est pas une seconde source d'état.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).



---

## Original file: `docs/04-architecture/database-design/03-domaines-enumerations.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/03-domaines-enumerations.md)

# Domaines — 17 énumérations UML (BD-04 validée)

VARCHAR(32) ASCII binaire + CHECK pour codes persistés ; PHP backed enums et unions TS. Pas de table de lookup ni de nouveaux états métier. Deux énumérations dérivées, jamais colonnes autonomes.

| Énumération | Valeurs | Stockage |
| --- | --- | --- |
| Role | GERANT, RECEPTIONNISTE, TECHNICIEN, GESTIONNAIRE_STOCK, CLIENT | VARCHAR + CHECK |
| Avancement | RECU, ATTENTE_ACCORD_DIAGNOSTIC, DIAGNOSTIC, ATTENTE_DEVIS, ATTENTE_DECISION, ATTENTE_PIECES, PRET_TRAVAUX, EN_REPARATION, SUSPENDU, EN_TEST, A_RESTITUER, ANNULE, CLOTURE | VARCHAR + CHECK |
| ResultatTechnique | NON_DETERMINE, SUCCES, ECHEC, NON_REALISE, INTERROMPU | VARCHAR + CHECK |
| OrigineAction | MANUELLE, AUTOMATIQUE | VARCHAR + CHECK |
| DecisionAbandon | EN_ATTENTE, ABANDON_CONFIRME, NON_CONFIRME | VARCHAR + CHECK |
| ChoixDevis | ACCEPTE, REFUSE | VARCHAR + CHECK |
| EtatVersionDevis | BROUILLON, SOUMIS, ACCEPTE, REFUSE, EXPIRE, REMPLACE | Projection |
| TypeLigneDevis | PIECE, MAIN_OEUVRE, AUTRE | VARCHAR + CHECK |
| EtatIntervention | PLANIFIEE, EN_COURS, SUSPENDUE, TERMINEE, ARRETEE | VARCHAR + CHECK |
| ResultatTest | REUSSI, ECHOUE | VARCHAR + CHECK |
| TypeEvenementReservation | RESERVATION, LIBERATION | VARCHAR + CHECK |
| TypeMouvementStock | ENTREE, SORTIE, RETOUR, PERTE_EN_STOCK, PERTE_APRES_SORTIE, AJUSTEMENT_PLUS, AJUSTEMENT_MOINS | VARCHAR + CHECK |
| NatureFrais | PIECE, MAIN_OEUVRE, EXTERNE, AUTRE | VARCHAR + CHECK |
| EtatFinancier | NON_FINALISE, NON_FACTURABLE, A_REGLER, REGLE, DETTE_ABANDONNEE | Projection |
| ModePaiement | ESPECES | VARCHAR + CHECK |
| TypeCorrection | ANNULATION_ERREUR, REMBOURSEMENT | VARCHAR + CHECK |
| DecisionDette | MAINTIEN, ABANDON_INTEGRAL | VARCHAR + CHECK |

Codes techniques du journal distincts des énumérations métier. OrigineAction réutilisée ; liste de codes et schéma payload ouverts.



---

## Original file: `docs/04-architecture/database-design/04-cles-index-contraintes.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/04-cles-index-contraintes.md)

# MPD — clés, index et contraintes (v0.14 ; expressions candidates)

Pas de script DDL exécutable. PK id sur 31 tables ; singleton parametres_atelier fixe, sans auto-incrément. Toutes les FK historiques RESTRICT/NO ACTION (pas de CASCADE, pas de SET NULL) ; nullable pour liens optionnels à la création, pas pour effacer historique. Les FK composites remplacent ou complètent les liens simples selon plan final : types, signe et collation identiques ; cibles UNIQUE explicites. InnoDB indexe FK ; ajouter index composites utiles et éviter doublons après EXPLAIN. CHECK MySQL ne lit pas d’autres lignes ; NULL admis seulement quand explicitement prévu. Vérifier restrictions MySQL concernant CHECK/FK/colonnes générées lors d’un prototype, avant migration.

## FK simples / traçabilité AS
| AS | Table enfant | FK | Parent | Null | Cardinalité parent → enfant |
| --- | --- | --- | --- | --- | --- |
| AS-01 | clients | utilisateur_id | utilisateurs | Oui | 0..1 |
| AS-02 | appareils | client_id | clients | Non | 0..N |
| AS-03 | appareils | categorie_id | categories_appareil | Non | 0..N |
| AS-04 | dossiers_reparation | appareil_id | appareils | Non | 0..N |
| AS-05 | dossiers_reparation | receptionne_par_id | utilisateurs | Non | 0..N |
| AS-06 | affectations_technicien | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-07 | affectations_technicien | technicien_id | utilisateurs | Non | 0..N |
| AS-08 | affectations_technicien | auteur_id | utilisateurs | Non | 0..N |
| AS-09 | historiques_statut | dossier_id | dossiers_reparation | Non | 1..N (minimum par workflow) |
| AS-10 | historiques_statut | initiateur_id | utilisateurs | Oui | 0..N |
| AS-11 | annulations | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-12 | annulations | auteur_id | utilisateurs | Non | 0..N |
| AS-13 | abandons | dossier_id | dossiers_reparation | Non | 0..N |
| AS-14 | abandons | signale_par_id | utilisateurs | Non | 0..N |
| AS-15 | abandons | decide_par_id | utilisateurs | Oui | 0..N |
| AS-16 | restitutions | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-17 | restitutions | remis_par_id | utilisateurs | Non | 0..N |
| AS-18 | tarifs_diagnostic | categorie_id | categories_appareil | Non | 0..1 |
| AS-19 | tarifs_diagnostic | modifie_par_id | utilisateurs | Non | 0..N |
| AS-20 | accords_diagnostic | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-21 | accords_diagnostic | client_signataire_id | utilisateurs | Non | 0..N |
| AS-22 | diagnostics | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-23 | diagnostics | accord_id | accords_diagnostic | Non | 0..1 |
| AS-24 | diagnostics | technicien_id | utilisateurs | Non | 0..N |
| Support | journal_technique | dossier_id | dossiers_reparation | Oui | 0..N |
| Support | journal_technique | auteur_id | utilisateurs | Oui | 0..N |
| AS-25 | devis | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-26 | versions_devis | devis_id | devis | Non | 1..N (minimum par workflow) |
| Support | versions_devis | dossier_id | dossiers_reparation | Non | 0..N |
| AS-28 | versions_devis | createur_id | utilisateurs | Non | 0..N |
| AS-29 | versions_devis | gerant_remise_id | utilisateurs | Oui | 0..N |
| AS-30 | lignes_devis | version_id | versions_devis | Non | 0..N |
| AS-31 | lignes_devis | piece_id | pieces | Oui | 0..N |
| AS-32 | decisions_devis | version_id | versions_devis | Non | 0..1 |
| AS-33 | decisions_devis | client_decideur_id | utilisateurs | Non | 0..N |
| AS-34 | interventions | dossier_id | dossiers_reparation | Non | 0..N |
| AS-35 | interventions | version_id | versions_devis | Non | 0..N |
| AS-36 | interventions | affectation_id | affectations_technicien | Non | 0..N |
| AS-37 | tests_techniques | intervention_id | interventions | Non | 0..N |
| AS-38 | tests_techniques | realise_par_id | utilisateurs | Non | 0..N |
| AS-39 | demandes_piece | dossier_id | dossiers_reparation | Non | 0..N |
| AS-40 | demandes_piece | piece_id | pieces | Non | 0..N |
| AS-41 | demandes_piece | demandeur_id | utilisateurs | Non | 0..N |
| AS-42 | reservations_stock | version_id | versions_devis | Non | 0..N |
| AS-43 | reservations_stock | dossier_id | dossiers_reparation | Non | 0..N |
| AS-44 | reservations_stock | piece_id | pieces | Non | 0..N |
| AS-45 | evenements_reservation | reservation_id | reservations_stock | Non | 1..N (minimum par workflow) |
| AS-46 | evenements_reservation | initiateur_id | utilisateurs | Oui | 0..N |
| AS-47 | mouvements_stock | piece_id | pieces | Non | 0..N |
| AS-48 | mouvements_stock | responsable_id | utilisateurs | Non | 0..N |
| AS-49 | mouvements_stock | reservation_id | reservations_stock | Oui | 0..N |
| AS-50 | mouvements_stock | intervention_id | interventions | Oui | 0..N |
| AS-51 | mouvements_stock | dossier_id | dossiers_reparation | Oui | 0..N |
| AS-52 | mouvements_stock | sortie_origine_id | mouvements_stock | Oui | 0..N |
| AS-53 | frais_reels | dossier_id | dossiers_reparation | Non | 0..N |
| AS-54 | frais_reels | version_id | versions_devis | Non | 0..N |
| AS-55 | frais_reels | sortie_id | mouvements_stock | Oui | 0..N |
| AS-56 | frais_reels | saisi_par_id | utilisateurs | Non | 0..N |
| AS-57 | situations_financieres | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-58 | situations_financieres | version_base_id | versions_devis | Oui | 0..1 |
| Support | situations_financieres | finalise_par_id | utilisateurs | Non | 0..N |
| AS-59 | paiements | situation_id | situations_financieres | Non | 0..N |
| AS-60 | paiements | encaisse_par_id | utilisateurs | Non | 0..N |
| AS-61 | corrections_paiement | paiement_id | paiements | Non | 0..1 |
| AS-62 | corrections_paiement | auteur_id | utilisateurs | Non | 0..N |
| AS-63 | rectifications_montant | situation_id | situations_financieres | Non | 0..N |
| AS-64 | rectifications_montant | auteur_id | utilisateurs | Non | 0..N |
| AS-27 | versions_devis | devis_en_vigueur_id (générée) | devis | Oui | Lien logique, PAS une FK ; exactement 1 par devis via workflow ; UNIQUE assure au plus 1 |

## FK composites (stratégie validée, expressions candidates)
| Enfant | Colonnes | Parent | Cible UNIQUE |
| --- | --- | --- | --- |
| versions_devis | devis_id, dossier_id | devis | id, dossier_id |
| diagnostics | accord_id, dossier_id | accords_diagnostic | id, dossier_id |
| interventions | version_id, dossier_id | versions_devis | id, dossier_id |
| interventions | affectation_id, dossier_id | affectations_technicien | id, dossier_id |
| reservations_stock | version_id, dossier_id | versions_devis | id, dossier_id |
| mouvements_stock | reservation_id, dossier_id, piece_id | reservations_stock | id, dossier_id, piece_id |
| mouvements_stock | intervention_id, dossier_id | interventions | id, dossier_id |
| mouvements_stock | sortie_origine_id, piece_id | mouvements_stock | id, piece_id |
| frais_reels | version_id, dossier_id | versions_devis | id, dossier_id |
| situations_financieres | version_base_id, dossier_id | versions_devis | id, dossier_id |

Pour mouvements dont clés composites optionnelles sont partiellement NULL, une FK composite est contournée par NULL : les gardes SORTIE exigent toutes les clés, et les services vérifient le dossier, la pièce et le type de mouvement ; retour/perte rattachés à la sortie originale.

## Contraintes UNIQUE
| Table | Colonnes |
| --- | --- |
| utilisateurs | public_id |
| utilisateurs | email |
| clients | public_id |
| clients | utilisateur_id |
| categories_appareil | public_id |
| appareils | public_id |
| dossiers_reparation | public_id |
| dossiers_reparation | reference |
| dossiers_reparation | appareil_actif_id |
| affectations_technicien | dossier_id |
| affectations_technicien | id, dossier_id |
| annulations | dossier_id |
| restitutions | dossier_id |
| tarifs_diagnostic | categorie_id |
| accords_diagnostic | public_id |
| accords_diagnostic | dossier_id |
| accords_diagnostic | id, dossier_id |
| diagnostics | public_id |
| diagnostics | dossier_id |
| diagnostics | accord_id |
| devis | public_id |
| devis | dossier_id |
| devis | reference |
| devis | id, dossier_id |
| versions_devis | public_id |
| versions_devis | devis_id, numero |
| versions_devis | devis_en_vigueur_id |
| versions_devis | id, dossier_id |
| decisions_devis | version_id |
| interventions | public_id |
| interventions | id, dossier_id |
| pieces | public_id |
| pieces | reference |
| demandes_piece | public_id |
| reservations_stock | public_id |
| reservations_stock | id, dossier_id, piece_id |
| reservations_stock | reference_operation, piece_id |
| mouvements_stock | public_id |
| mouvements_stock | id, piece_id |
| frais_reels | public_id |
| situations_financieres | public_id |
| situations_financieres | dossier_id |
| situations_financieres | version_base_id |
| paiements | public_id |
| paiements | reference_recu |
| paiements | situation_valide_id |
| corrections_paiement | public_id |
| corrections_paiement | paiement_id |
| rectifications_montant | public_id |

## Index secondaires candidats (en plus des PK, UNIQUE et FK)
| Table | Colonnes ordonnées |
| --- | --- |
| dossiers_reparation | avancement, recu_le |
| dossiers_reparation | appareil_id, recu_le |
| affectations_technicien | technicien_id, dossier_id |
| historiques_statut | dossier_id, survenu_le, id |
| abandons | dossier_id, signale_le |
| journal_technique | type_entite, entite_id, survenu_le, id |
| journal_technique | dossier_id, survenu_le, id |
| interventions | dossier_id, debut_le |
| tests_techniques | intervention_id, realise_le |
| demandes_piece | dossier_id, piece_id |
| reservations_stock | piece_id, expire_le |
| reservations_stock | version_id, piece_id |
| evenements_reservation | reservation_id, type, survenu_le |
| mouvements_stock | piece_id, date_mouvement, id |
| mouvements_stock | reservation_id, type |
| mouvements_stock | sortie_origine_id, type |
| frais_reels | dossier_id, engage_le |
| paiements | situation_id, encaisse_le |
| rectifications_montant | situation_id, rectifie_le, id |

## CHECK candidats
| Table | Expression (sans DDL) | Motif |
| --- | --- | --- |
| utilisateurs | actif IN (0,1) | RG03/80 |
| annulations | travaux_commences IN (0,1) | Snapshot D24 |
| restitutions | solde_au_moment = 0 AND resultat_conserve <> 'NON_DETERMINE' | D17, D37 |
| tarifs_diagnostic | montant > 0 | CI-04 |
| accords_diagnostic | montant_accepte > 0 | Tarif accepté positif |
| diagnostics | realise_le IS NULL OR (commence_le IS NOT NULL AND realise_le >= commence_le) | Chronologie |
| parametres_atelier | id = 1 AND duree_validite_devis_jours > 0 AND (duree_reservation_secondes IS NULL OR duree_reservation_secondes > 0) | Singleton et durées positives ; existence garantie initialisation |
| versions_devis | numero > 0 AND montant_diagnostic >= 0 AND remise >= 0 | Montants et numéro |
| versions_devis | (soumise_le IS NULL AND expire_le IS NULL) OR (soumise_le IS NOT NULL AND expire_le IS NOT NULL AND soumise_le >= creee_le AND expire_le > soumise_le) | Chronologie soumission/échéance |
| versions_devis | remplacee_le IS NULL OR remplacee_le >= creee_le | Chronologie |
| interventions | (etat <> 'PLANIFIEE' OR (debut_le IS NULL AND fin_le IS NULL)) AND (etat NOT IN ('EN_COURS','SUSPENDUE','TERMINEE') OR debut_le IS NOT NULL) AND (etat NOT IN ('TERMINEE','ARRETEE') OR fin_le IS NOT NULL) AND (fin_le IS NULL OR debut_le IS NULL OR fin_le >= debut_le) | ARRETEE peut survenir avant début ; phase 4.8 garde exacte |
| pieces | stock_reserve <= stock_physique AND cump >= 0 | RG21 ; UNSIGNED assure non négativité en mode strict |
| demandes_piece | quantite > 0 | Quantité positive |
| reservations_stock | quantite_initiale > 0 AND expire_le > creee_le | Durée positive ; renouvellement à arbitrer |
| evenements_reservation | quantite > 0 | Quantité positive |
| mouvements_stock | quantite > 0 AND (cout_unitaire_historique IS NULL OR cout_unitaire_historique >= 0) | RG16/24 |
| situations_financieres | montant_final >= 0 | Zéro admis |
| paiements | montant > 0 AND mode = 'ESPECES' AND (invalide_le IS NULL OR invalide_le >= encaisse_le) | D06/D18/D29 ; absence de partiel via transaction |
| corrections_paiement | montant > 0 AND (type <> 'ANNULATION_ERREUR' OR decision_dette = 'MAINTIEN') | D29 ; égalité montant original par service |
| rectifications_montant | ancien_montant >= 0 AND nouveau_montant >= 0 | D43 ; même situation, avant paiement/restitution |
| utilisateurs | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| utilisateurs | role IN ('GERANT', 'RECEPTIONNISTE', 'TECHNICIEN', 'GESTIONNAIRE_STOCK', 'CLIENT') | Domaine Role ; NULL selon dictionnaire |
| clients | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| categories_appareil | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| appareils | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| dossiers_reparation | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| dossiers_reparation | avancement IN ('RECU', 'ATTENTE_ACCORD_DIAGNOSTIC', 'DIAGNOSTIC', 'ATTENTE_DEVIS', 'ATTENTE_DECISION', 'ATTENTE_PIECES', 'PRET_TRAVAUX', 'EN_REPARATION', 'SUSPENDU', 'EN_TEST', 'A_RESTITUER', 'ANNULE', 'CLOTURE') | Domaine Avancement ; NULL selon dictionnaire |
| dossiers_reparation | resultat IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| historiques_statut | avant IN ('RECU', 'ATTENTE_ACCORD_DIAGNOSTIC', 'DIAGNOSTIC', 'ATTENTE_DEVIS', 'ATTENTE_DECISION', 'ATTENTE_PIECES', 'PRET_TRAVAUX', 'EN_REPARATION', 'SUSPENDU', 'EN_TEST', 'A_RESTITUER', 'ANNULE', 'CLOTURE') | Domaine Avancement ; NULL selon dictionnaire |
| historiques_statut | apres IN ('RECU', 'ATTENTE_ACCORD_DIAGNOSTIC', 'DIAGNOSTIC', 'ATTENTE_DEVIS', 'ATTENTE_DECISION', 'ATTENTE_PIECES', 'PRET_TRAVAUX', 'EN_REPARATION', 'SUSPENDU', 'EN_TEST', 'A_RESTITUER', 'ANNULE', 'CLOTURE') | Domaine Avancement ; NULL selon dictionnaire |
| historiques_statut | resultat_avant IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| historiques_statut | resultat_apres IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| historiques_statut | origine IN ('MANUELLE', 'AUTOMATIQUE') | Domaine OrigineAction ; NULL selon dictionnaire |
| annulations | role_auteur_au_moment IN ('GERANT', 'RECEPTIONNISTE', 'TECHNICIEN', 'GESTIONNAIRE_STOCK', 'CLIENT') | Domaine Role ; NULL selon dictionnaire |
| annulations | resultat_au_moment IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| abandons | decision IN ('EN_ATTENTE', 'ABANDON_CONFIRME', 'NON_CONFIRME') | Domaine DecisionAbandon ; NULL selon dictionnaire |
| restitutions | resultat_conserve IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| accords_diagnostic | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| diagnostics | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| devis | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| versions_devis | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| lignes_devis | type IN ('PIECE', 'MAIN_OEUVRE', 'AUTRE') | Domaine TypeLigneDevis ; NULL selon dictionnaire |
| decisions_devis | choix IN ('ACCEPTE', 'REFUSE') | Domaine ChoixDevis ; NULL selon dictionnaire |
| interventions | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| interventions | etat IN ('PLANIFIEE', 'EN_COURS', 'SUSPENDUE', 'TERMINEE', 'ARRETEE') | Domaine EtatIntervention ; NULL selon dictionnaire |
| tests_techniques | resultat IN ('REUSSI', 'ECHOUE') | Domaine ResultatTest ; NULL selon dictionnaire |
| pieces | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| demandes_piece | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| reservations_stock | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| evenements_reservation | type IN ('RESERVATION', 'LIBERATION') | Domaine TypeEvenementReservation ; NULL selon dictionnaire |
| evenements_reservation | origine IN ('MANUELLE', 'AUTOMATIQUE') | Domaine OrigineAction ; NULL selon dictionnaire |
| mouvements_stock | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| mouvements_stock | type IN ('ENTREE', 'SORTIE', 'RETOUR', 'PERTE_EN_STOCK', 'PERTE_APRES_SORTIE', 'AJUSTEMENT_PLUS', 'AJUSTEMENT_MOINS') | Domaine TypeMouvementStock ; NULL selon dictionnaire |
| frais_reels | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| frais_reels | nature IN ('PIECE', 'MAIN_OEUVRE', 'EXTERNE', 'AUTRE') | Domaine NatureFrais ; NULL selon dictionnaire |
| situations_financieres | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| paiements | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| paiements | mode IN ('ESPECES') | Domaine ModePaiement ; NULL selon dictionnaire |
| corrections_paiement | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| corrections_paiement | type IN ('ANNULATION_ERREUR', 'REMBOURSEMENT') | Domaine TypeCorrection ; NULL selon dictionnaire |
| corrections_paiement | decision_dette IN ('MAINTIEN', 'ABANDON_INTEGRAL') | Domaine DecisionDette ; NULL selon dictionnaire |
| rectifications_montant | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| lignes_devis | quantite > 0 AND prix_unitaire >= 0 | Contraintes locales indépendantes des FK |
| frais_reels | montant >= 0 | Montant non négatif ; forme pièce en service |


## Gardes de forme à appliquer en service transactionnel

Les expressions ci-dessous touchent des FK ; elles ne sont pas proposées comme CHECK SQL tant que les restrictions MySQL sur actions référentielles ne sont pas validées.

| Table | Expression logique | Motif |
| --- | --- | --- |
| abandons | (decision = 'EN_ATTENTE' AND decide_le IS NULL AND decide_par_id IS NULL AND motif_decision IS NULL) OR (decision <> 'EN_ATTENTE' AND decide_le IS NOT NULL AND decide_par_id IS NOT NULL AND motif_decision IS NOT NULL AND decide_le >= signale_le) | Cohérence de décision ; rôle dans service |
| versions_devis | remise = 0 OR gerant_remise_id IS NOT NULL | Remise tracée ; rôle au service |
| lignes_devis | quantite > 0 AND prix_unitaire >= 0 AND (type <> 'PIECE' OR piece_id IS NOT NULL) | CI-05 ; non-PIECE ne requiert pas de référence |
| mouvements_stock | (type <> 'SORTIE' OR (reservation_id IS NOT NULL AND intervention_id IS NOT NULL AND dossier_id IS NOT NULL AND cout_unitaire_historique IS NOT NULL)) AND ((type IN ('RETOUR','PERTE_APRES_SORTIE') AND sortie_origine_id IS NOT NULL) OR (type NOT IN ('RETOUR','PERTE_APRES_SORTIE') AND sortie_origine_id IS NULL)) AND (type NOT IN ('ENTREE','RETOUR') OR cout_unitaire_historique IS NOT NULL) | Forme du mouvement ; type de sortie origine et coûts identiques vérifiés transactionnellement |
| frais_reels | montant >= 0 AND (nature <> 'PIECE' OR (sortie_id IS NOT NULL AND quantite_imputee IS NOT NULL AND quantite_imputee > 0)) | Frais pièce contrôlés ; cumul inter-lignes via service |

## Journal générique

CHECK origine IN ('MANUELLE','AUTOMATIQUE') candidat. Lien logique D32 vers diagnostics (type_entite, entite_id) ; pas de FK polymorphe, pas d'AS supplémentaire. FK auteur/dossier réelles ; guards d'appartenance, type et payload dans le workflow. Voir dictionnaire. Tailles DECIMAL ouvertes, DATETIME(6) UTC. Aucun DDL testé.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).



---

## Original file: `docs/04-architecture/database-design/05-integrite-et-projections.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/05-integrite-et-projections.md)

# Intégrité métier, projections et transactions — v0.14

Source : DCL-COMPLET, AS-01–64, CI-01–16, DET-01–08, D01–45, RG01–87 du commit add303705e59da2583aba139d013879d2077055e. Les compléments v0.11 prévalent sur les anciens libellés du dossier CI. Le MPD décrit des candidats, pas des DDL compilés.

## Unicités conditionnelles

MySQL ne supporte pas `CREATE UNIQUE INDEX ... WHERE`. Une colonne générée VIRTUAL nullable avec UNIQUE peut fournir une clé de garde. Les expressions suivantes sont indicatives ; le nom de colonne, la collation et la compatibilité réelle sont à vérifier sur MySQL 8.4.

```sql
-- Extraits de définition de colonnes, PAS un script de migration.
appareil_actif_id BIGINT UNSIGNED GENERATED ALWAYS AS
  (CASE WHEN avancement <> 'CLOTURE' THEN appareil_id ELSE NULL END) VIRTUAL,
UNIQUE (appareil_actif_id)

-- versions_devis
 devis_en_vigueur_id BIGINT UNSIGNED GENERATED ALWAYS AS
  (CASE WHEN remplacee_le IS NULL THEN devis_id ELSE NULL END) VIRTUAL,
UNIQUE (devis_en_vigueur_id)

-- paiements
 situation_valide_id BIGINT UNSIGNED GENERATED ALWAYS AS
  (CASE WHEN invalide_le IS NULL THEN situation_id ELSE NULL END) VIRTUAL,
UNIQUE (situation_valide_id)
```

- RG08 : CLOTURE seul libère la clé ; ANNULE/non restitué et abandon confirmé restent actifs tant que non clôturés, suivant CI-02.
- RG19/75/82 : UNIQUE garantit au plus une version courante ; créer le devis et sa première version ensemble. Au remplacement, verrouiller le devis, marquer l'ancienne remplacée puis créer la nouvelle et effectuer les changements connexes dans la même transaction. Si erreur, rollback. Aucune restauration directe. Les index sont immédiats, pas différables. La version la plus récente acceptée est recherchée dans l'historique des décisions, non par la clé courante.
- RG31/69/84 : `invalide_le` est une projection matérialisée de l'existence de CorrectionPaiement ; seul le workflow de correction peut la renseigner, dans la même transaction que la correction. L'original montant/date/auteur/reçu n'est pas modifié. Aucun effacement ni retour à NULL. Une nouvelle collecte n'est possible que si la dette reste exigible. Vérifier cohérence `invalide_le = corrige_le`, unique correction et absence de divergence ; une colonne générée ne peut pas consulter la table de corrections. Table de garde alternative non retenue (BD-06). Aucun paiement n'est autorisé avant situation créée ; les paiements invalidés comptent toujours dans l'historique D43.

## Attributs dérivés

| Projection | Source / formule | Persistance candidate |
|---|---|---|
| premierDebutTravaux | MIN(interventions.debut_le), NULL si aucun | Calcul ; aucun début inféré de planification ou sortie |
| cloture / restitue | avancement CLOTURE / existence restitution | Calcul et contrôle cohérence à la clôture |
| total / sousTotal devis | montant_diagnostic + SUM(qté × prix) - remise ; ligne qté × prix | Calcul à partir de contenu figé dès soumission ; validation total >= 0 et limites de précision |
| etat VersionDevis | remplacée d'abord, sinon décision acceptée/refusée, sinon soumise et échéance, sinon brouillon | Calcul avec instant serveur ; acceptée jamais expirée rétroactivement |
| quantité sortie | SUM(mouvements type SORTIE de la réserve) | Calcul, sans soustraire retour de l'historique des sorties |
| quantité libérée | SUM(événements LIBERATION) | Calcul |
| restant | initiale - sortie - libérée | Calcul >= 0 |
| stock réservé | SUM(restant par pièce) | Compteur matérialisé sur pieces pour verrou et garde ; journal = référence de rapprochement |
| stock disponible | physique - réservé | Colonne générée, non éditable |
| variation physique | ENTREE/RETOUR/AJUSTEMENT_PLUS : +q ; SORTIE/PERTE_EN_STOCK/AJUSTEMENT_MOINS : -q ; PERTE_APRES_SORTIE : 0 | Calcul |
| consommé présumé | sortie - SUM(retours) - SUM(pertes après sortie) | Calcul, pas de classe/événement consommation (D30) |
| valide paiement | absence de correction historique | Projection `invalide_le` synchronisée (BD-06) |
| net encaissé | somme paiements hors ANNULATION_ERREUR - remboursements réels | Calcul exact |
| dette abandonnée | somme abandons intégraux motivés lors de remboursements | Calcul exact |
| solde exigible | montant final courant - net - dette abandonnée | Calcul uniquement si situation existe |
| état financier | absence = NON_FINALISE ; zéro = NON_FACTURABLE ; abandon intégral = DETTE_ABANDONNEE ; solde nul via paiement = REGLE ; positif = A_REGLER | Projection, pas colonne redondante |

Le stock réservé matérialisé inclut le restant des réservations non encore libérées : une réserve expirée est inutilisable mais n'est pas implicitement libérée par l'horloge. Le moment et les modalités de libération/renouvellement sont à valider en 4.8. Tant que le restant n'est pas régularisé, la disponibilité ne doit pas être surévaluée. Le compteur ne constitue pas une deuxième source de vérité indépendante. Le stock physique est matérialisé et réconciliable au journal depuis initialisation documentée (entrée initiale, pas de stock créé silencieusement).

## CI et tests de référence

| CI | Contrôle local SQL candidat | Règles à appliquer en workflow Laravel | Tests existants |
|---|---|---|---|
| CI-01/16 | unique email ; client.utilisateur_id nullable unique ; role contrôlé | Inscription fraîche sans relier anciennes fiches, rôle CLIENT, propriétaire vérifié/actif, gérant seul activation ; événements d'activité compte dans journal générique à concevoir 4.7 ; accès lecture par ressource | T60,T61,T86 |
| CI-02 | FK appareil/client/catégorie ; garde active unique ; affectation dossier UNIQUE | D33 technicien unique sans changement, actif ; auteur et propriétaire ; aucune modification qui change propriétaire historique ; politique de transfert ouverte, MVP ne l'autorise pas implicitement | T11,T60,T75,T76,T85 |
| CI-03 | valeurs état/résultat ; journal dossier FK | Journal initial et changements dans transaction ; D40 fin explicite avant début, marqueur et motif/auteur journal, blocage incompatibles ; clôture et restitution cohérentes | T82,T83,T87,T88 |
| CI-04 | tarif courant catégorie UNIQUE ; montant positif ; accord et diagnostic uniques ; FK composite | preuve propriétaire, tarif et heure serveur immuables ; accord avant début ; D32 observations append-only dans journal_technique, un seul tarif réalisé, technicien unique | T70,T74 |
| CI-05/06 | devis dossier UNIQUE, version (devis,numero) unique, garde courante, décision UNIQUE | montant diag une fois, lignes autorisées, total >=0, remise gérant ; contenu commercial figé dès soumission ; décision propriétaire strictement avant échéance, remplacement atomique, conserver plafond historique | T49,T62,T77,T89,T90,T91 |
| CI-07 | FK composite dossier/version ; quantités positives, référence lot/pièce unique | Verrouiller toutes références nécessaires, accord en vigueur ; besoins complets restants ; aucune réserve partielle ; libération du non-sorti ; expiration/relance D44 | T29,T49,T50,T97,T98 |
| CI-08 | FK origine même pièce, quantité >0, garde stock réserve <= physique | Vérifier type origine SORTIE, dossier/intervention, coûts, somme retours+pertes <= sortie ; retour au coût historique ; perte après sortie zéro variation, pas de réserve automatique | T13,T32,T42,T43,T51,T53,T66,T67 |
| CI-09 | FK composites intervention/affectation/version et dossier ; états autorisés | D33/D35/D42, pas de réouverture terminée/arrêtée ; même technicien ; réserve valide avant sortie/démarrage ; catalogue tests requis D44 à valider | T69,T78,T79,T85,T92,T97,T99 |
| CI-10 | frais FK et montants positifs ou nuls ; base version même dossier | frais pièce sortie compatible et quantité imputée, retour exclu, perte atelier non facturable ; autres pertes non automatiquement facturées, pas de double ; diagnostic unique ; dernier accepté plafond ; dépassement bloque, jamais min silencieux | T55,T62,T63,T71,T84 |
| CI-11 | situation dossier UNIQUE, paiement garde unique et montant >0 | création unique à finalisation même zéro, absence différente de zéro ; exact solde exigible et espèces réellement reçues | T30,T80,T81 |
| CI-12 | correction paiement UNIQUE ; type/dette contrôlés | intégral, gérant, motif ; fictif sans cash et maintien ; réel remboursement et maintien/abandon ; synchroniser projection invalidation ; dette/solde dérivés | T54,T94 |
| CI-13/14 | annulation dossier UNIQUE ; abandon acteur/date | D24 avant succès/clôture, gérant seul après début, préserver issue ; abandon décision gérant, pas de clôture automatique ; libération non-sorti inutile | T69,T82,T83,T88 |
| CI-15 | restitution dossier UNIQUE, solde snapshot zéro | situation finalisée et issue connue ; tests requis si succès ; garder restitution historique malgré correction ultérieure | T80,T81,T95,T99 |
| D43 | rectification FK situation/auteur ; montants >=0 | verrou commun dossier/situation et gardes absence de TOUT paiement historique + absence restitution/clôture ; motif preuve et base recalcul ; chaîner ancien/nouveau et historique des bases, même situation ; paiement recontrôle montant courant | T93,T94,T95,T96 |

Chaque FK vers utilisateur garantit existence, pas rôle ni activité au moment historique. Vérifier autorisations lors de l'écriture et préserver les preuves ; changement de rôle et d'e-mail, protection dernier gérant, conservation et audit technique restent ouverts. Ne pas ajouter de suppression logique universelle qui masquerait des preuves financières. Politique de suppression des fiches sans dépendance à préciser ; toutes FK interdisent suppression parent référencé. Si soft delete est choisi plus tard, projections et unicités doivent rester cohérentes.

## Frontières transactionnelles (principes, pas implémentation)

- Création dossier + journal initial ; affectation unique ; diagnostic accord et constats ; devis et première version ; remplacement avec libération/suspension ; réservation complète ; sortie/retour/perte et compteurs ; finalisation montant ; rectification ; encaissement ; correction et invalidation ; restitution et clôture. Conserver les 25 frontières logiques existantes, ne pas en créer de nouvelle à cette phase.
- Verrou parent stable puis lignes concernées ; ordre global, niveau d'isolation, gestion deadlock/timeout, idempotence, reprise et rapprochement geste physique à préciser 4.8. Vérifier à nouveau les gardes dans la transaction. Pas de transaction ouverte pendant accord/encaissement/remise humaine ; aucun geste physique répété aveuglément.
- Contraintes UNIQUE et FK sont dernières barrières concurrentes ; les gardes métier et CHECK locaux sont complémentaires. Un CHECK ne lit pas d'autres tables et NOW() n'est pas utilisable pour vérifier une échéance évolutive. Ne pas définir de CHECK sur AUTO_INCREMENT ; paramètres id fixe. Les gardes de forme avec FK sont volontairement classées en service tant que la compatibilité actions référentielles n'est pas testée. Utiliser SQL mode strict, vérifier pas d'arrondi silencieux, dépassement, NULL ou INSERT IGNORE masquant erreur.

## CUMP et argent (D38)

Le CUMP entrant = (stock physique avant × CUMP avant + quantité entrée × coût entrée)/(physique avant + quantité entrée). Retour au coût historique de sortie ; réservations sans effet coût/physique ; pertes après sortie sans second décrément. DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester. CUMP zéro si physique nul ; ajustement positif coût justifié, négatif courant. Frais nets et plafond D27 ; remise fixe hors diagnostic. Preuves et format base_calcul 4.7.


## Journal technique générique — BD-03 / D32

La table journal_technique remplace la table dédiée aux investigations. Elle ne remplace ni HistoriqueStatut ni les journaux métier de stock et finance. Les 30 classes, 64 AS et 17 énumérations restent inchangées. Les neuf colonnes du journal sont une structure candidate, pas une nouvelle classe métier.

Pour D32 : type_entite=DIAGNOSTIC, entite_id=diagnostics.id, type_evenement=INVESTIGATION_DIAGNOSTIC, origine=MANUELLE, auteur_id et dossier_id obligatoires. Le workflow vérifie diagnostic du même dossier, affectation unique, technicien actif et autorisé, absence de fin incompatible, payload valide (constats non vides ; conclusion complémentaire facultative). Écriture append-only dans la même transaction ; auteur et instant serveur UTC. Constats initiaux et conclusion historique finalisée intacts, tarif unique. Aucun événement différé comme preuve de l'investigation.

La cible polymorphe n'a pas de FK SQL universelle : contrôler type, existence et appartenance sous verrou approprié ; interdire suppression laissant une trace orpheline. Les FK auteur/dossier RESTRICT sont réelles. Lecture filtrée selon droits. Aucun mot de passe, jeton ou secret dans le payload. Liste des événements, schéma/version payload, contrôle append-only, accès, rétention et protection de preuve à préciser 4.7–4.8 ; ne jamais purger une preuve métier requise. Le journal n'est pas une seconde source d'état.

## Dates — BD-09

DATETIME(6) UTC, horloge serveur de confiance. DATETIME ne convertit pas automatiquement les fuseaux : normaliser en UTC à l'écriture et interpréter comme UTC à la lecture ; préciser formats API, affichage et configuration de connexion en 4.5/4.7. Aucun DEFAULT/ON UPDATE implicite sur événements historiques. Les échéances sont comparées à l'instant serveur, pas à l'heure client ; décision strictement avant échéance. Pas de TIMESTAMP(6) retenu.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).



---

## Original file: `docs/04-architecture/database-design/06-arbitrages.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/06-arbitrages.md)

# Registre BD — décisions validées v0.14

Validation explicite 8 décembre 2026. D01–D45, AT-01–AT-16, AG-01–AG-12 inchangées.

| ID | Décision validée | Conséquences et limites |
| --- | --- | --- |
| BD-01 | BIGINT interne + ULID public | BIGINT UNSIGNED AUTO_INCREMENT sauf singleton ; public_id CHAR(26) ASCII binaire ; liste API finale 4.5. |
| BD-02 | InnoDB, utf8mb4, mode strict, codes ASCII binaires | Collations texte/email/référence et normalisation à confirmer. |
| BD-03 | 30 tables métier + journal technique générique | journal_technique, pas de table dédiée ; structure/payload/audit à préciser. |
| BD-04 | VARCHAR + CHECK, enums PHP et types TS | 15 domaines persistés, 2 projections ; aucun état métier ajouté. |
| BD-05 | Colonnes générées uniques et FK composites | Garde active/courante, cibles UNIQUE ; compatibilité DDL à tester. |
| BD-06 | invalide_le synchronisé avec correction + UNIQUE générée | Garde paiement valide, correction atomique, historique préservé. |
| BD-07 | Physique et réservé matérialisés ; disponible généré | Compteurs réconciliables, gardes transactionnelles. |
| BD-08 | Reporter toutes les tailles DECIMAL définitives à la validation D38 | Report résolu par D38-A v0.15 : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts. |
| BD-09 | DATETIME(6) UTC, horloge serveur | UTC obligatoire ; formats API et affichage ouverts. |
| BD-10 | Singleton, devis 15 jours, durée réserve configurable sans défaut imposé | Unité secondes candidate ; expiration/renouvellement/relance 4.8. |
| BD-11 | PK/FK/UNIQUE et index composites candidats ; EXPLAIN ultérieur | Index à éprouver sur requêtes/données représentatives. |
| BD-12 | RESTRICT, aucun effacement en cascade des historiques, gardes transactionnelles et audit | Audit détaillé, rétention, archivage et sécurité à définir. |

## Points spécifiques à vérifier avant finalisation MPD


1. Les relations AS-09/26/45 exigent au moins une ligne fille ; le workflow impose ce minimum (pas une FK seule). AS-27 est une unicité conditionnelle et invariant exact un courant par devis après commit, pas une 65e association ni un FK vers colonne virtuelle.
2. Les FK composites impliquent des UNIQUE cibles redondants par rapport à PK, assumés pour garantir la cohérence. Pas de FK sur colonne virtuelle. Vérifier l'ordre des DDL et la compatibilité réelle MySQL 8.4 lors d'un prototype séparé autorisé.
3. AS-01 compte CLIENT facultatif ; aucune réattribution aux fiches historiques. Immuabilité d'affectation et de l'appartenance historique d'un dossier, politique de changement de propriété non validée.
4. Les colonnes techniques ajoutées ne modifient pas UML : preuve accord, base calcul, auteur finalisation, invalidation paiement, marqueur fin sans travaux, discriminant d'action, ULID, échéance et compteur de réserve. D38-A–F validés ; modalités résiduelles, D44/D45 ouvertes.
5. Infrastructure Laravel (sessions, jobs, failed_jobs, cache éventuel, compléments audit, notifications, documents privés) : tables et structures non définies ici, à spécifier en 4.7–4.9. Aucun service n'a été lancé.

## Montants — BD-08 / D38

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.

## Dates — BD-09

DATETIME(6) UTC, horloge serveur de confiance. DATETIME ne convertit pas automatiquement les fuseaux : normaliser en UTC à l'écriture et interpréter comme UTC à la lecture ; préciser formats API, affichage et configuration de connexion en 4.5/4.7. Aucun DEFAULT/ON UPDATE implicite sur événements historiques. Les échéances sont comparées à l'instant serveur, pas à l'heure client ; décision strictement avant échéance. Pas de TIMESTAMP(6) retenu.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).

## Consolidation sécurité v0.18
[SEC-01/05/11/12](../security-design/README.md) : Database Session Driver et jeton opaque haché 24 h usage unique ; structures infrastructure distinctes à spécifier, journal append-only et preuves versionnées dans les structures existantes. 31 tables et 256 colonnes du MPD métier inchangées, aucun DDL. Formats exacts, privilèges et rétention ouverts.



---

## Original file: `docs/04-architecture/database-design/07-database-traceability.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/07-database-traceability.md)

# Traçabilité des décisions BD — v0.14

Liaisons de contribution, aucune preuve de test exécuté.

| BD | Décisions métier | Invariants | RG principales | Tests existants |
| --- | --- | --- | --- | --- |
| BD-01 | D20,D25 | CI-01/02/16 | RG01,RG07,RG57 | T60,T86 |
| BD-02 | D19,D28,D43 | CI-07/08/11/12 | RG21,RG22,RG84 | T29,T32,T95 |
| BD-03 | D32,D45 | CI-04/16 | RG73,RG87 | T74,T100 |
| BD-04 | D37,D41,D42 | CI-03/06/09 | RG34,RG78,RG83 | T82,T89,T92 |
| BD-05 | D28,D33,D34,D41 | CI-02/05/06/07/09 | RG08,RG19,RG74,RG75,RG82 | T11,T76,T77,T90 |
| BD-06 | D06,D29,D43 | CI-11/12 | RG31,RG69,RG84 | T30,T54,T94,T95 |
| BD-07 | D11,D19,D28,D30,D44 | CI-07/08 | RG21,RG22,RG50,RG52,RG85 | T13,T29,T50,T51,T66,T67,T98 |
| BD-08 | D22,D38,D45 | CI-05/08/10/11 | RG53,RG56,RG79,RG87 | T43,T84,T100 |
| BD-09 | D21,D26,D41,D44 | CI-04/06/07 | RG54,RG66,RG82,RG85 | T70,T91,T97 |
| BD-10 | D21,D44 | CI-06/07 | RG54,RG85 | T44,T97,T98 |
| BD-11 | D45 | CI-01–16 | RG87 | T100 |
| BD-12 | D29,D32,D43,D45 | CI-01–16 | RG05,RG13,RG36,RG84,RG87 | T74,T93,T95,T100 |

[AS-01–64 et contraintes physiques](04-cles-index-contraintes.md) ; [CI-01–16 et tests](05-integrite-et-projections.md) ; [AT](../03-technology-traceability.md) ; [AG](../09-architecture-traceability.md). AT-08 et AG-04/10/12 structurent le modèle MySQL ; CT-02/03/04 et ENF-15/16/18/26/29/30/34 sont soutenues, preuves à produire. D32 journal technique générique : vérification de cible et payload en service (T74) ; aucune nouvelle association métier. Les 100 tests restent inchangés.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](../api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.



---

## Original file: `docs/04-architecture/database-design/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/README.md)

# Phase 4.3 — Modèle relationnel MySQL v0.14

BD-01–BD-12 validées le 8 décembre 2026. 30 tables métier + journal_technique générique, 256 colonnes candidates, 64 associations métier référencées, 17 énumérations. DATETIME(6) UTC ; DECIMAL(15,2) MAD / DECIMAL(19,6) coûts (D38-A). Pas de migration ni DDL exécutable.

- [MLD](01-mld.md)
- [Dictionnaire / MPD](02-dictionnaire.md)
- [Domaines](03-domaines-enumerations.md)
- [Clés, index et contraintes / AS](04-cles-index-contraintes.md)
- [Intégrité, projections, CI et tests](05-integrite-et-projections.md)
- [Registre BD et arbitrages](06-arbitrages.md)
- [Traçabilité BD](07-database-traceability.md)

| Diagramme | PlantUML | SVG |
| --- | --- | --- |
| DR-00 — Modèle relationnel intégral | [Source](diagrams/DR-00.puml) | [Vue](diagrams/DR-00.svg) |
| DR-01 — Identité, réception et dossiers | [Source](diagrams/DR-01.puml) | [Vue](diagrams/DR-01.svg) |
| DR-02 — Diagnostic, journal générique et devis | [Source](diagrams/DR-02.puml) | [Vue](diagrams/DR-02.svg) |
| DR-03 — Stock et interventions | [Source](diagrams/DR-03.puml) | [Vue](diagrams/DR-03.svg) |
| DR-04 — Finance | [Source](diagrams/DR-04.puml) | [Vue](diagrams/DR-04.svg) |

Les cinq SVG sont des vues vectorielles produites depuis les mêmes données structurées que les sources PlantUML ; DR-00 abrège les colonnes, les vues détaillées les présentent. Registre des liens sous chaque SVG ; pas de compilation PlantUML ni validation visuelle exhaustive. Les expressions de contraintes restent à prototyper sur MySQL. Le journal générique ne remplace aucun journal métier ; pas de nouvelle classe UML. Tables techniques Laravel complémentaires à spécifier. Phase 4.4 validée v0.15 ; prochaine étape 4.5.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).



---

## Original file: `docs/04-architecture/database-design/diagrams/DR-00.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-00.puml)

```plantuml
@startuml
hide methods
skinparam shadowing false
left to right direction
title DR-00 — Modèle relationnel intégral (v0.15)
entity "utilisateurs" as utilisateurs {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
}
entity "clients" as clients {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
   utilisateur_id : BIGINT UNSIGNED [FK]
}
entity "categories_appareil" as categories_appareil {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
}
entity "appareils" as appareils {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *client_id : BIGINT UNSIGNED [FK]
  *categorie_id : BIGINT UNSIGNED [FK]
}
entity "dossiers_reparation" as dossiers_reparation {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
   appareil_actif_id : BIGINT UNSIGNED [G]
  *appareil_id : BIGINT UNSIGNED [FK]
  *receptionne_par_id : BIGINT UNSIGNED [FK]
}
entity "affectations_technicien" as affectations_technicien {
  *id : BIGINT UNSIGNED [PK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *technicien_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "historiques_statut" as historiques_statut {
  *id : BIGINT UNSIGNED [PK]
  *dossier_id : BIGINT UNSIGNED [FK]
   initiateur_id : BIGINT UNSIGNED [FK]
}
entity "annulations" as annulations {
  *id : BIGINT UNSIGNED [PK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "abandons" as abandons {
  *id : BIGINT UNSIGNED [PK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *signale_par_id : BIGINT UNSIGNED [FK]
   decide_par_id : BIGINT UNSIGNED [FK]
}
entity "restitutions" as restitutions {
  *id : BIGINT UNSIGNED [PK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *remis_par_id : BIGINT UNSIGNED [FK]
}
entity "tarifs_diagnostic" as tarifs_diagnostic {
  *id : BIGINT UNSIGNED [PK]
  *categorie_id : BIGINT UNSIGNED [FK]
  *modifie_par_id : BIGINT UNSIGNED [FK]
}
entity "accords_diagnostic" as accords_diagnostic {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *client_signataire_id : BIGINT UNSIGNED [FK]
}
entity "diagnostics" as diagnostics {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *accord_id : BIGINT UNSIGNED [FK]
  *technicien_id : BIGINT UNSIGNED [FK]
}
entity "journal_technique" as journal_technique {
  *id : BIGINT UNSIGNED [PK]
  *type_entite : VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin
  *entite_id : BIGINT UNSIGNED
  *type_evenement : VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin
  *survenu_le : DATETIME(6)
  *origine : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   auteur_id : BIGINT UNSIGNED [FK]
   dossier_id : BIGINT UNSIGNED [FK]
  *donnees : JSON
}
entity "parametres_atelier" as parametres_atelier {
  *id : TINYINT UNSIGNED [PK]
}
entity "devis" as devis {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
}
entity "versions_devis" as versions_devis {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
   devis_en_vigueur_id : BIGINT UNSIGNED [G]
  *devis_id : BIGINT UNSIGNED [FK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *createur_id : BIGINT UNSIGNED [FK]
   gerant_remise_id : BIGINT UNSIGNED [FK]
}
entity "lignes_devis" as lignes_devis {
  *id : BIGINT UNSIGNED [PK]
  *version_id : BIGINT UNSIGNED [FK]
   piece_id : BIGINT UNSIGNED [FK]
}
entity "decisions_devis" as decisions_devis {
  *id : BIGINT UNSIGNED [PK]
  *version_id : BIGINT UNSIGNED [FK]
  *client_decideur_id : BIGINT UNSIGNED [FK]
}
entity "interventions" as interventions {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *version_id : BIGINT UNSIGNED [FK]
  *affectation_id : BIGINT UNSIGNED [FK]
}
entity "tests_techniques" as tests_techniques {
  *id : BIGINT UNSIGNED [PK]
  *intervention_id : BIGINT UNSIGNED [FK]
  *realise_par_id : BIGINT UNSIGNED [FK]
}
entity "pieces" as pieces {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *stock_disponible : INT UNSIGNED [G]
}
entity "demandes_piece" as demandes_piece {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *piece_id : BIGINT UNSIGNED [FK]
  *demandeur_id : BIGINT UNSIGNED [FK]
}
entity "reservations_stock" as reservations_stock {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *version_id : BIGINT UNSIGNED [FK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *piece_id : BIGINT UNSIGNED [FK]
}
entity "evenements_reservation" as evenements_reservation {
  *id : BIGINT UNSIGNED [PK]
  *reservation_id : BIGINT UNSIGNED [FK]
   initiateur_id : BIGINT UNSIGNED [FK]
}
entity "mouvements_stock" as mouvements_stock {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *piece_id : BIGINT UNSIGNED [FK]
  *responsable_id : BIGINT UNSIGNED [FK]
   reservation_id : BIGINT UNSIGNED [FK]
   intervention_id : BIGINT UNSIGNED [FK]
   dossier_id : BIGINT UNSIGNED [FK]
   sortie_origine_id : BIGINT UNSIGNED [FK]
}
entity "frais_reels" as frais_reels {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *version_id : BIGINT UNSIGNED [FK]
   sortie_id : BIGINT UNSIGNED [FK]
  *saisi_par_id : BIGINT UNSIGNED [FK]
}
entity "situations_financieres" as situations_financieres {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
   version_base_id : BIGINT UNSIGNED [FK]
  *finalise_par_id : BIGINT UNSIGNED [FK]
}
entity "paiements" as paiements {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
   situation_valide_id : BIGINT UNSIGNED [G]
  *situation_id : BIGINT UNSIGNED [FK]
  *encaisse_par_id : BIGINT UNSIGNED [FK]
}
entity "corrections_paiement" as corrections_paiement {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *paiement_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "rectifications_montant" as rectifications_montant {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *situation_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
utilisateurs |o--o| clients : AS-01 / utilisateur_id
clients ||--o{ appareils : AS-02 / client_id
categories_appareil ||--o{ appareils : AS-03 / categorie_id
appareils ||--o{ dossiers_reparation : AS-04 / appareil_id
utilisateurs ||--o{ dossiers_reparation : AS-05 / receptionne_par_id
dossiers_reparation ||--o| affectations_technicien : AS-06 / dossier_id
utilisateurs ||--o{ affectations_technicien : AS-07 / technicien_id
utilisateurs ||--o{ affectations_technicien : AS-08 / auteur_id
dossiers_reparation ||--|{ historiques_statut : AS-09 / dossier_id
utilisateurs |o--o{ historiques_statut : AS-10 / initiateur_id
dossiers_reparation ||--o| annulations : AS-11 / dossier_id
utilisateurs ||--o{ annulations : AS-12 / auteur_id
dossiers_reparation ||--o{ abandons : AS-13 / dossier_id
utilisateurs ||--o{ abandons : AS-14 / signale_par_id
utilisateurs |o--o{ abandons : AS-15 / decide_par_id
dossiers_reparation ||--o| restitutions : AS-16 / dossier_id
utilisateurs ||--o{ restitutions : AS-17 / remis_par_id
categories_appareil ||--o| tarifs_diagnostic : AS-18 / categorie_id
utilisateurs ||--o{ tarifs_diagnostic : AS-19 / modifie_par_id
dossiers_reparation ||--o| accords_diagnostic : AS-20 / dossier_id
utilisateurs ||--o{ accords_diagnostic : AS-21 / client_signataire_id
dossiers_reparation ||--o| diagnostics : AS-22 / dossier_id
accords_diagnostic ||--o| diagnostics : AS-23 / accord_id
utilisateurs ||--o{ diagnostics : AS-24 / technicien_id
dossiers_reparation |o--o{ journal_technique : technique / dossier_id
utilisateurs |o--o{ journal_technique : technique / auteur_id
dossiers_reparation ||--o| devis : AS-25 / dossier_id
devis ||--|{ versions_devis : AS-26 / devis_id
dossiers_reparation ||--o{ versions_devis : technique / dossier_id
utilisateurs ||--o{ versions_devis : AS-28 / createur_id
utilisateurs |o--o{ versions_devis : AS-29 / gerant_remise_id
versions_devis ||--o{ lignes_devis : AS-30 / version_id
pieces |o--o{ lignes_devis : AS-31 / piece_id
versions_devis ||--o| decisions_devis : AS-32 / version_id
utilisateurs ||--o{ decisions_devis : AS-33 / client_decideur_id
dossiers_reparation ||--o{ interventions : AS-34 / dossier_id
versions_devis ||--o{ interventions : AS-35 / version_id
affectations_technicien ||--o{ interventions : AS-36 / affectation_id
interventions ||--o{ tests_techniques : AS-37 / intervention_id
utilisateurs ||--o{ tests_techniques : AS-38 / realise_par_id
dossiers_reparation ||--o{ demandes_piece : AS-39 / dossier_id
pieces ||--o{ demandes_piece : AS-40 / piece_id
utilisateurs ||--o{ demandes_piece : AS-41 / demandeur_id
versions_devis ||--o{ reservations_stock : AS-42 / version_id
dossiers_reparation ||--o{ reservations_stock : AS-43 / dossier_id
pieces ||--o{ reservations_stock : AS-44 / piece_id
reservations_stock ||--|{ evenements_reservation : AS-45 / reservation_id
utilisateurs |o--o{ evenements_reservation : AS-46 / initiateur_id
pieces ||--o{ mouvements_stock : AS-47 / piece_id
utilisateurs ||--o{ mouvements_stock : AS-48 / responsable_id
reservations_stock |o--o{ mouvements_stock : AS-49 / reservation_id
interventions |o--o{ mouvements_stock : AS-50 / intervention_id
dossiers_reparation |o--o{ mouvements_stock : AS-51 / dossier_id
mouvements_stock |o--o{ mouvements_stock : AS-52 / sortie_origine_id
dossiers_reparation ||--o{ frais_reels : AS-53 / dossier_id
versions_devis ||--o{ frais_reels : AS-54 / version_id
mouvements_stock |o--o{ frais_reels : AS-55 / sortie_id
utilisateurs ||--o{ frais_reels : AS-56 / saisi_par_id
dossiers_reparation ||--o| situations_financieres : AS-57 / dossier_id
versions_devis |o--o| situations_financieres : AS-58 / version_base_id
utilisateurs ||--o{ situations_financieres : technique / finalise_par_id
situations_financieres ||--o{ paiements : AS-59 / situation_id
utilisateurs ||--o{ paiements : AS-60 / encaisse_par_id
paiements ||--o| corrections_paiement : AS-61 / paiement_id
utilisateurs ||--o{ corrections_paiement : AS-62 / auteur_id
situations_financieres ||--o{ rectifications_montant : AS-63 / situation_id
utilisateurs ||--o{ rectifications_montant : AS-64 / auteur_id
devis ..> versions_devis : AS-27 / devis_en_vigueur_id (générée) (logique)
diagnostics ..> journal_technique : D32 / type_entite, entite_id (logique)
legend bottom
  PK = primaire, FK = étrangère, G = générée ; * = NOT NULL
  DECIMAL(15,2) / DECIMAL(19,6) : tailles validées D38-A
  DATETIME(6) UTC, horloge serveur
  AS-27 et D32 : liens logiques, pas de FK
endlegend
@enduml
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-00.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-00.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="2435" height="2840" viewBox="0 0 2435 2840" role="img"><title>DR-00 — Modèle relationnel intégral</title><desc>Relations et colonnes issues du dictionnaire v0.15. Les liens logiques sont pointillés.</desc><rect width="100%" height="100%" fill="#ffffff"/><g font-family="Arial, sans-serif"><text x="35" y="38" font-size="26" font-weight="bold" fill="#17314b">DR-00 — Modèle relationnel intégral</text><text x="35" y="65" font-size="14" fill="#536a82">v0.15 · PK / FK / G · DATETIME(6) UTC · DECIMAL validés D38-A · traits pointillés : liens logiques</text><path d="M440 125 H460 V125 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 129 H957 V129 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1420 133 H1454 V133 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1910 137 H1951 V137 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V141 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 125 H2420 V369 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 129 H467 V373 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 133 H474 V377 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 137 H2441 V381 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V385 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 125 H2420 V369 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 129 H467 V373 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 133 H2434 V377 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 137 H481 V381 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V385 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 125 H2420 V369 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 129 H467 V373 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1420 133 H1454 V601 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 137 H481 V605 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 141 H2448 V609 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 125 H460 V593 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 129 H2427 V597 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 601 H964 V601 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 137 H481 V605 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 141 H2448 V609 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 125 H460 V593 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 129 H2427 V921 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 925 H474 V925 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 137 H2441 V929 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V933 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 125 H460 V917 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 921 H957 V921 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 1209 H964 V925 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 929 H971 V929 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V933 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 125 H2420 V917 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 921 H957 V921 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 377 H474 V925 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 929 H2441 V1213 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V1217 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 125 H2420 V1201 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 1205 H957 V1205 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 133 H474 V1209 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 929 H971 V1213 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 141 H2448 V1217 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 1201 H950 V1201 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1910 1205 H1937 V1205 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 133 H474 V1209 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 1213 H971 V1457 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V1461 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1910 1201 H1930 V1445 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 921 H2427 V1449 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 133 H2434 V1453 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 1442 h25 v40 h-25" fill="none" stroke="#8293a6" stroke-width="1.4"/><path d="M2400 141 H2448 V1461 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 917 H950 V1445 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 1449 H467 V1449 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 133 H474 V1453 H525" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M2400 137 H2441 V1457 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M930 933 H978 V1461 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 125 H460 V1445 H1015" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1420 1449 H1447 V1449 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 133 H474 V1453 H1505" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1910 1457 H1951 V1457 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 141 H488 V1461 H1995" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1420 1445 H1440 V1749 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 129 H467 V1753 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M440 925 H474 V925 H525" fill="none" stroke="#a65b16" stroke-width="1.15" stroke-dasharray="5 4" opacity=".67"/><path d="M1420 605 H1461 V605 H1505" fill="none" stroke="#a65b16" stroke-width="1.15" stroke-dasharray="5 4" opacity=".67"/><rect x="35" y="102" width="405" height="99" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="102" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="125" font-size="15" font-weight="bold" fill="#fff">utilisateurs</text><text x="47" y="158" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="178" font-size="12" fill="#20374c">public_id</text><text x="265.85" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><rect x="525" y="102" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="525" y="102" width="405" height="36" rx="5" fill="#254863"/><text x="537" y="125" font-size="15" font-weight="bold" fill="#fff">clients</text><text x="537" y="158" font-size="12" fill="#20374c">PK id</text><text x="755.85" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="178" font-size="12" fill="#20374c">public_id</text><text x="755.85" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="537" y="198" font-size="12" fill="#20374c">FK utilisateur_id ?</text><text x="755.85" y="198" font-size="11" fill="#536a82">BIGINT U</text><rect x="1015" y="102" width="405" height="99" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1015" y="102" width="405" height="36" rx="5" fill="#254863"/><text x="1027" y="125" font-size="15" font-weight="bold" fill="#fff">categories_appareil</text><text x="1027" y="158" font-size="12" fill="#20374c">PK id</text><text x="1245.85" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="178" font-size="12" fill="#20374c">public_id</text><text x="1245.85" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><rect x="1505" y="102" width="405" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1505" y="102" width="405" height="36" rx="5" fill="#254863"/><text x="1517" y="125" font-size="15" font-weight="bold" fill="#fff">appareils</text><text x="1517" y="158" font-size="12" fill="#20374c">PK id</text><text x="1735.85" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="178" font-size="12" fill="#20374c">public_id</text><text x="1735.85" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1517" y="198" font-size="12" fill="#20374c">FK client_id</text><text x="1735.85" y="198" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="218" font-size="12" fill="#20374c">FK categorie_id</text><text x="1735.85" y="218" font-size="11" fill="#536a82">BIGINT U</text><rect x="1995" y="102" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1995" y="102" width="405" height="36" rx="5" fill="#254863"/><text x="2007" y="125" font-size="15" font-weight="bold" fill="#fff">dossiers_reparation</text><text x="2007" y="158" font-size="12" fill="#20374c">PK id</text><text x="2225.85" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="178" font-size="12" fill="#20374c">public_id</text><text x="2225.85" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="2007" y="198" font-size="12" fill="#20374c">G appareil_actif_id ?</text><text x="2225.85" y="198" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="218" font-size="12" fill="#20374c">FK appareil_id</text><text x="2225.85" y="218" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="238" font-size="12" fill="#20374c">FK receptionne_par_id</text><text x="2225.85" y="238" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="346" width="405" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="346" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="369" font-size="15" font-weight="bold" fill="#fff">affectations_technicien</text><text x="47" y="402" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="402" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="422" font-size="12" fill="#20374c">FK dossier_id</text><text x="265.85" y="422" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="442" font-size="12" fill="#20374c">FK technicien_id</text><text x="265.85" y="442" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="462" font-size="12" fill="#20374c">FK auteur_id</text><text x="265.85" y="462" font-size="11" fill="#536a82">BIGINT U</text><rect x="525" y="346" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="525" y="346" width="405" height="36" rx="5" fill="#254863"/><text x="537" y="369" font-size="15" font-weight="bold" fill="#fff">historiques_statut</text><text x="537" y="402" font-size="12" fill="#20374c">PK id</text><text x="755.85" y="402" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="422" font-size="12" fill="#20374c">FK dossier_id</text><text x="755.85" y="422" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="442" font-size="12" fill="#20374c">FK initiateur_id ?</text><text x="755.85" y="442" font-size="11" fill="#536a82">BIGINT U</text><rect x="1015" y="346" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1015" y="346" width="405" height="36" rx="5" fill="#254863"/><text x="1027" y="369" font-size="15" font-weight="bold" fill="#fff">annulations</text><text x="1027" y="402" font-size="12" fill="#20374c">PK id</text><text x="1245.85" y="402" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="422" font-size="12" fill="#20374c">FK dossier_id</text><text x="1245.85" y="422" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="442" font-size="12" fill="#20374c">FK auteur_id</text><text x="1245.85" y="442" font-size="11" fill="#536a82">BIGINT U</text><rect x="1505" y="346" width="405" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1505" y="346" width="405" height="36" rx="5" fill="#254863"/><text x="1517" y="369" font-size="15" font-weight="bold" fill="#fff">abandons</text><text x="1517" y="402" font-size="12" fill="#20374c">PK id</text><text x="1735.85" y="402" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="422" font-size="12" fill="#20374c">FK dossier_id</text><text x="1735.85" y="422" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="442" font-size="12" fill="#20374c">FK signale_par_id</text><text x="1735.85" y="442" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="462" font-size="12" fill="#20374c">FK decide_par_id ?</text><text x="1735.85" y="462" font-size="11" fill="#536a82">BIGINT U</text><rect x="1995" y="346" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1995" y="346" width="405" height="36" rx="5" fill="#254863"/><text x="2007" y="369" font-size="15" font-weight="bold" fill="#fff">restitutions</text><text x="2007" y="402" font-size="12" fill="#20374c">PK id</text><text x="2225.85" y="402" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="422" font-size="12" fill="#20374c">FK dossier_id</text><text x="2225.85" y="422" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="442" font-size="12" fill="#20374c">FK remis_par_id</text><text x="2225.85" y="442" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="570" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="570" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="593" font-size="15" font-weight="bold" fill="#fff">tarifs_diagnostic</text><text x="47" y="626" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="626" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="646" font-size="12" fill="#20374c">FK categorie_id</text><text x="265.85" y="646" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="666" font-size="12" fill="#20374c">FK modifie_par_id</text><text x="265.85" y="666" font-size="11" fill="#536a82">BIGINT U</text><rect x="525" y="570" width="405" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="525" y="570" width="405" height="36" rx="5" fill="#254863"/><text x="537" y="593" font-size="15" font-weight="bold" fill="#fff">accords_diagnostic</text><text x="537" y="626" font-size="12" fill="#20374c">PK id</text><text x="755.85" y="626" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="646" font-size="12" fill="#20374c">public_id</text><text x="755.85" y="646" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="537" y="666" font-size="12" fill="#20374c">FK dossier_id</text><text x="755.85" y="666" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="686" font-size="12" fill="#20374c">FK client_signataire_id</text><text x="755.85" y="686" font-size="11" fill="#536a82">BIGINT U</text><rect x="1015" y="570" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1015" y="570" width="405" height="36" rx="5" fill="#254863"/><text x="1027" y="593" font-size="15" font-weight="bold" fill="#fff">diagnostics</text><text x="1027" y="626" font-size="12" fill="#20374c">PK id</text><text x="1245.85" y="626" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="646" font-size="12" fill="#20374c">public_id</text><text x="1245.85" y="646" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1027" y="666" font-size="12" fill="#20374c">FK dossier_id</text><text x="1245.85" y="666" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="686" font-size="12" fill="#20374c">FK accord_id</text><text x="1245.85" y="686" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="706" font-size="12" fill="#20374c">FK technicien_id</text><text x="1245.85" y="706" font-size="11" fill="#536a82">BIGINT U</text><rect x="1505" y="570" width="405" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1505" y="570" width="405" height="36" rx="5" fill="#785b37"/><text x="1517" y="593" font-size="15" font-weight="bold" fill="#fff">journal_technique</text><text x="1517" y="626" font-size="12" fill="#20374c">PK id</text><text x="1735.85" y="626" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="646" font-size="12" fill="#20374c">type_entite</text><text x="1735.85" y="646" font-size="11" fill="#536a82">VARCHAR(64) ascii_bin</text><text x="1517" y="666" font-size="12" fill="#20374c">entite_id</text><text x="1735.85" y="666" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="686" font-size="12" fill="#20374c">type_evenement</text><text x="1735.85" y="686" font-size="11" fill="#536a82">VARCHAR(64) ascii_bin</text><text x="1517" y="706" font-size="12" fill="#20374c">survenu_le</text><text x="1735.85" y="706" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1517" y="726" font-size="12" fill="#20374c">origine</text><text x="1735.85" y="726" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1517" y="746" font-size="12" fill="#20374c">FK auteur_id ?</text><text x="1735.85" y="746" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="766" font-size="12" fill="#20374c">FK dossier_id ?</text><text x="1735.85" y="766" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="786" font-size="12" fill="#20374c">donnees</text><text x="1735.85" y="786" font-size="11" fill="#536a82">JSON</text><rect x="1995" y="570" width="405" height="79" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1995" y="570" width="405" height="36" rx="5" fill="#254863"/><text x="2007" y="593" font-size="15" font-weight="bold" fill="#fff">parametres_atelier</text><text x="2007" y="626" font-size="12" fill="#20374c">PK id</text><text x="2225.85" y="626" font-size="11" fill="#536a82">TINYINT U</text><rect x="35" y="894" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="894" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="917" font-size="15" font-weight="bold" fill="#fff">devis</text><text x="47" y="950" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="950" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="970" font-size="12" fill="#20374c">public_id</text><text x="265.85" y="970" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="990" font-size="12" fill="#20374c">FK dossier_id</text><text x="265.85" y="990" font-size="11" fill="#536a82">BIGINT U</text><rect x="525" y="894" width="405" height="199" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="525" y="894" width="405" height="36" rx="5" fill="#254863"/><text x="537" y="917" font-size="15" font-weight="bold" fill="#fff">versions_devis</text><text x="537" y="950" font-size="12" fill="#20374c">PK id</text><text x="755.85" y="950" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="970" font-size="12" fill="#20374c">public_id</text><text x="755.85" y="970" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="537" y="990" font-size="12" fill="#20374c">G devis_en_vigueur_id ?</text><text x="755.85" y="990" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1010" font-size="12" fill="#20374c">FK devis_id</text><text x="755.85" y="1010" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1030" font-size="12" fill="#20374c">FK dossier_id</text><text x="755.85" y="1030" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1050" font-size="12" fill="#20374c">FK createur_id</text><text x="755.85" y="1050" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1070" font-size="12" fill="#20374c">FK gerant_remise_id ?</text><text x="755.85" y="1070" font-size="11" fill="#536a82">BIGINT U</text><rect x="1015" y="894" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1015" y="894" width="405" height="36" rx="5" fill="#254863"/><text x="1027" y="917" font-size="15" font-weight="bold" fill="#fff">lignes_devis</text><text x="1027" y="950" font-size="12" fill="#20374c">PK id</text><text x="1245.85" y="950" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="970" font-size="12" fill="#20374c">FK version_id</text><text x="1245.85" y="970" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="990" font-size="12" fill="#20374c">FK piece_id ?</text><text x="1245.85" y="990" font-size="11" fill="#536a82">BIGINT U</text><rect x="1505" y="894" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1505" y="894" width="405" height="36" rx="5" fill="#254863"/><text x="1517" y="917" font-size="15" font-weight="bold" fill="#fff">decisions_devis</text><text x="1517" y="950" font-size="12" fill="#20374c">PK id</text><text x="1735.85" y="950" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="970" font-size="12" fill="#20374c">FK version_id</text><text x="1735.85" y="970" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="990" font-size="12" fill="#20374c">FK client_decideur_id</text><text x="1735.85" y="990" font-size="11" fill="#536a82">BIGINT U</text><rect x="1995" y="894" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1995" y="894" width="405" height="36" rx="5" fill="#254863"/><text x="2007" y="917" font-size="15" font-weight="bold" fill="#fff">interventions</text><text x="2007" y="950" font-size="12" fill="#20374c">PK id</text><text x="2225.85" y="950" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="970" font-size="12" fill="#20374c">public_id</text><text x="2225.85" y="970" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="2007" y="990" font-size="12" fill="#20374c">FK dossier_id</text><text x="2225.85" y="990" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="1010" font-size="12" fill="#20374c">FK version_id</text><text x="2225.85" y="1010" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="1030" font-size="12" fill="#20374c">FK affectation_id</text><text x="2225.85" y="1030" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="1178" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1178" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="1201" font-size="15" font-weight="bold" fill="#fff">tests_techniques</text><text x="47" y="1234" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="1234" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1254" font-size="12" fill="#20374c">FK intervention_id</text><text x="265.85" y="1254" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1274" font-size="12" fill="#20374c">FK realise_par_id</text><text x="265.85" y="1274" font-size="11" fill="#536a82">BIGINT U</text><rect x="525" y="1178" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="525" y="1178" width="405" height="36" rx="5" fill="#254863"/><text x="537" y="1201" font-size="15" font-weight="bold" fill="#fff">pieces</text><text x="537" y="1234" font-size="12" fill="#20374c">PK id</text><text x="755.85" y="1234" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1254" font-size="12" fill="#20374c">public_id</text><text x="755.85" y="1254" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="537" y="1274" font-size="12" fill="#20374c">G stock_disponible</text><text x="755.85" y="1274" font-size="11" fill="#536a82">INT U</text><rect x="1015" y="1178" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1015" y="1178" width="405" height="36" rx="5" fill="#254863"/><text x="1027" y="1201" font-size="15" font-weight="bold" fill="#fff">demandes_piece</text><text x="1027" y="1234" font-size="12" fill="#20374c">PK id</text><text x="1245.85" y="1234" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="1254" font-size="12" fill="#20374c">public_id</text><text x="1245.85" y="1254" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1027" y="1274" font-size="12" fill="#20374c">FK dossier_id</text><text x="1245.85" y="1274" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="1294" font-size="12" fill="#20374c">FK piece_id</text><text x="1245.85" y="1294" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="1314" font-size="12" fill="#20374c">FK demandeur_id</text><text x="1245.85" y="1314" font-size="11" fill="#536a82">BIGINT U</text><rect x="1505" y="1178" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1505" y="1178" width="405" height="36" rx="5" fill="#254863"/><text x="1517" y="1201" font-size="15" font-weight="bold" fill="#fff">reservations_stock</text><text x="1517" y="1234" font-size="12" fill="#20374c">PK id</text><text x="1735.85" y="1234" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="1254" font-size="12" fill="#20374c">public_id</text><text x="1735.85" y="1254" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1517" y="1274" font-size="12" fill="#20374c">FK version_id</text><text x="1735.85" y="1274" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="1294" font-size="12" fill="#20374c">FK dossier_id</text><text x="1735.85" y="1294" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="1314" font-size="12" fill="#20374c">FK piece_id</text><text x="1735.85" y="1314" font-size="11" fill="#536a82">BIGINT U</text><rect x="1995" y="1178" width="405" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1995" y="1178" width="405" height="36" rx="5" fill="#254863"/><text x="2007" y="1201" font-size="15" font-weight="bold" fill="#fff">evenements_reservation</text><text x="2007" y="1234" font-size="12" fill="#20374c">PK id</text><text x="2225.85" y="1234" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="1254" font-size="12" fill="#20374c">FK reservation_id</text><text x="2225.85" y="1254" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="1274" font-size="12" fill="#20374c">FK initiateur_id ?</text><text x="2225.85" y="1274" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="1422" width="405" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1422" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="1445" font-size="15" font-weight="bold" fill="#fff">mouvements_stock</text><text x="47" y="1478" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="1478" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1498" font-size="12" fill="#20374c">public_id</text><text x="265.85" y="1498" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="1518" font-size="12" fill="#20374c">FK piece_id</text><text x="265.85" y="1518" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1538" font-size="12" fill="#20374c">FK responsable_id</text><text x="265.85" y="1538" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1558" font-size="12" fill="#20374c">FK reservation_id ?</text><text x="265.85" y="1558" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1578" font-size="12" fill="#20374c">FK intervention_id ?</text><text x="265.85" y="1578" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1598" font-size="12" fill="#20374c">FK dossier_id ?</text><text x="265.85" y="1598" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1618" font-size="12" fill="#20374c">FK sortie_origine_id ?</text><text x="265.85" y="1618" font-size="11" fill="#536a82">BIGINT U</text><rect x="525" y="1422" width="405" height="179" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="525" y="1422" width="405" height="36" rx="5" fill="#254863"/><text x="537" y="1445" font-size="15" font-weight="bold" fill="#fff">frais_reels</text><text x="537" y="1478" font-size="12" fill="#20374c">PK id</text><text x="755.85" y="1478" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1498" font-size="12" fill="#20374c">public_id</text><text x="755.85" y="1498" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="537" y="1518" font-size="12" fill="#20374c">FK dossier_id</text><text x="755.85" y="1518" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1538" font-size="12" fill="#20374c">FK version_id</text><text x="755.85" y="1538" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1558" font-size="12" fill="#20374c">FK sortie_id ?</text><text x="755.85" y="1558" font-size="11" fill="#536a82">BIGINT U</text><text x="537" y="1578" font-size="12" fill="#20374c">FK saisi_par_id</text><text x="755.85" y="1578" font-size="11" fill="#536a82">BIGINT U</text><rect x="1015" y="1422" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1015" y="1422" width="405" height="36" rx="5" fill="#254863"/><text x="1027" y="1445" font-size="15" font-weight="bold" fill="#fff">situations_financieres</text><text x="1027" y="1478" font-size="12" fill="#20374c">PK id</text><text x="1245.85" y="1478" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="1498" font-size="12" fill="#20374c">public_id</text><text x="1245.85" y="1498" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1027" y="1518" font-size="12" fill="#20374c">FK dossier_id</text><text x="1245.85" y="1518" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="1538" font-size="12" fill="#20374c">FK version_base_id ?</text><text x="1245.85" y="1538" font-size="11" fill="#536a82">BIGINT U</text><text x="1027" y="1558" font-size="12" fill="#20374c">FK finalise_par_id</text><text x="1245.85" y="1558" font-size="11" fill="#536a82">BIGINT U</text><rect x="1505" y="1422" width="405" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1505" y="1422" width="405" height="36" rx="5" fill="#254863"/><text x="1517" y="1445" font-size="15" font-weight="bold" fill="#fff">paiements</text><text x="1517" y="1478" font-size="12" fill="#20374c">PK id</text><text x="1735.85" y="1478" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="1498" font-size="12" fill="#20374c">public_id</text><text x="1735.85" y="1498" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1517" y="1518" font-size="12" fill="#20374c">G situation_valide_id ?</text><text x="1735.85" y="1518" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="1538" font-size="12" fill="#20374c">FK situation_id</text><text x="1735.85" y="1538" font-size="11" fill="#536a82">BIGINT U</text><text x="1517" y="1558" font-size="12" fill="#20374c">FK encaisse_par_id</text><text x="1735.85" y="1558" font-size="11" fill="#536a82">BIGINT U</text><rect x="1995" y="1422" width="405" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1995" y="1422" width="405" height="36" rx="5" fill="#254863"/><text x="2007" y="1445" font-size="15" font-weight="bold" fill="#fff">corrections_paiement</text><text x="2007" y="1478" font-size="12" fill="#20374c">PK id</text><text x="2225.85" y="1478" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="1498" font-size="12" fill="#20374c">public_id</text><text x="2225.85" y="1498" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="2007" y="1518" font-size="12" fill="#20374c">FK paiement_id</text><text x="2225.85" y="1518" font-size="11" fill="#536a82">BIGINT U</text><text x="2007" y="1538" font-size="12" fill="#20374c">FK auteur_id</text><text x="2225.85" y="1538" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="1726" width="405" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1726" width="405" height="36" rx="5" fill="#254863"/><text x="47" y="1749" font-size="15" font-weight="bold" fill="#fff">rectifications_montant</text><text x="47" y="1782" font-size="12" fill="#20374c">PK id</text><text x="265.85" y="1782" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1802" font-size="12" fill="#20374c">public_id</text><text x="265.85" y="1802" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="1822" font-size="12" fill="#20374c">FK situation_id</text><text x="265.85" y="1822" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1842" font-size="12" fill="#20374c">FK auteur_id</text><text x="265.85" y="1842" font-size="11" fill="#536a82">BIGINT U</text><text x="35" y="1958" font-size="20" font-weight="bold" fill="#17314b">Registre des relations — 69 liens représentés</text><text x="35" y="1982" font-size="13" fill="#536a82">Enfant → parent · cardinalité parent → enfant ; la liste explicite les traits et références.</text><text x="35" y="2008" font-size="12" fill="#20374c">AS-01  clients.utilisateur_id → utilisateurs  [0..1]</text><text x="35" y="2031" font-size="12" fill="#20374c">AS-02  appareils.client_id → clients  [0..N]</text><text x="35" y="2054" font-size="12" fill="#20374c">AS-03  appareils.categorie_id → categories_appareil  [0..N]</text><text x="35" y="2077" font-size="12" fill="#20374c">AS-04  dossiers_reparation.appareil_id → appareils  [0..N]</text><text x="35" y="2100" font-size="12" fill="#20374c">AS-05  dossiers_reparation.receptionne_par_id → utilisateurs  [0..N]</text><text x="35" y="2123" font-size="12" fill="#20374c">AS-06  affectations_technicien.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2146" font-size="12" fill="#20374c">AS-07  affectations_technicien.technicien_id → utilisateurs  [0..N]</text><text x="35" y="2169" font-size="12" fill="#20374c">AS-08  affectations_technicien.auteur_id → utilisateurs  [0..N]</text><text x="35" y="2192" font-size="12" fill="#20374c">AS-09  historiques_statut.dossier_id → dossiers_reparation  [1..N (minimum par workflow)]</text><text x="35" y="2215" font-size="12" fill="#20374c">AS-10  historiques_statut.initiateur_id → utilisateurs  [0..N]</text><text x="35" y="2238" font-size="12" fill="#20374c">AS-11  annulations.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2261" font-size="12" fill="#20374c">AS-12  annulations.auteur_id → utilisateurs  [0..N]</text><text x="35" y="2284" font-size="12" fill="#20374c">AS-13  abandons.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2307" font-size="12" fill="#20374c">AS-14  abandons.signale_par_id → utilisateurs  [0..N]</text><text x="35" y="2330" font-size="12" fill="#20374c">AS-15  abandons.decide_par_id → utilisateurs  [0..N]</text><text x="35" y="2353" font-size="12" fill="#20374c">AS-16  restitutions.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2376" font-size="12" fill="#20374c">AS-17  restitutions.remis_par_id → utilisateurs  [0..N]</text><text x="35" y="2399" font-size="12" fill="#20374c">AS-18  tarifs_diagnostic.categorie_id → categories_appareil  [0..1]</text><text x="35" y="2422" font-size="12" fill="#20374c">AS-19  tarifs_diagnostic.modifie_par_id → utilisateurs  [0..N]</text><text x="35" y="2445" font-size="12" fill="#20374c">AS-20  accords_diagnostic.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2468" font-size="12" fill="#20374c">AS-21  accords_diagnostic.client_signataire_id → utilisateurs  [0..N]</text><text x="35" y="2491" font-size="12" fill="#20374c">AS-22  diagnostics.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2514" font-size="12" fill="#20374c">AS-23  diagnostics.accord_id → accords_diagnostic  [0..1]</text><text x="35" y="2537" font-size="12" fill="#20374c">AS-24  diagnostics.technicien_id → utilisateurs  [0..N]</text><text x="35" y="2560" font-size="12" fill="#20374c">Support  journal_technique.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2583" font-size="12" fill="#20374c">Support  journal_technique.auteur_id → utilisateurs  [0..N]</text><text x="35" y="2606" font-size="12" fill="#20374c">AS-25  devis.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2629" font-size="12" fill="#20374c">AS-26  versions_devis.devis_id → devis  [1..N (minimum par workflow)]</text><text x="35" y="2652" font-size="12" fill="#20374c">Support  versions_devis.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2675" font-size="12" fill="#20374c">AS-28  versions_devis.createur_id → utilisateurs  [0..N]</text><text x="35" y="2698" font-size="12" fill="#20374c">AS-29  versions_devis.gerant_remise_id → utilisateurs  [0..N]</text><text x="35" y="2721" font-size="12" fill="#20374c">AS-30  lignes_devis.version_id → versions_devis  [0..N]</text><text x="35" y="2744" font-size="12" fill="#20374c">AS-31  lignes_devis.piece_id → pieces  [0..N]</text><text x="35" y="2767" font-size="12" fill="#20374c">AS-32  decisions_devis.version_id → versions_devis  [0..1]</text><text x="35" y="2790" font-size="12" fill="#20374c">AS-33  decisions_devis.client_decideur_id → utilisateurs  [0..N]</text><text x="1217.5" y="2008" font-size="12" fill="#20374c">AS-34  interventions.dossier_id → dossiers_reparation  [0..N]</text><text x="1217.5" y="2031" font-size="12" fill="#20374c">AS-35  interventions.version_id → versions_devis  [0..N]</text><text x="1217.5" y="2054" font-size="12" fill="#20374c">AS-36  interventions.affectation_id → affectations_technicien  [0..N]</text><text x="1217.5" y="2077" font-size="12" fill="#20374c">AS-37  tests_techniques.intervention_id → interventions  [0..N]</text><text x="1217.5" y="2100" font-size="12" fill="#20374c">AS-38  tests_techniques.realise_par_id → utilisateurs  [0..N]</text><text x="1217.5" y="2123" font-size="12" fill="#20374c">AS-39  demandes_piece.dossier_id → dossiers_reparation  [0..N]</text><text x="1217.5" y="2146" font-size="12" fill="#20374c">AS-40  demandes_piece.piece_id → pieces  [0..N]</text><text x="1217.5" y="2169" font-size="12" fill="#20374c">AS-41  demandes_piece.demandeur_id → utilisateurs  [0..N]</text><text x="1217.5" y="2192" font-size="12" fill="#20374c">AS-42  reservations_stock.version_id → versions_devis  [0..N]</text><text x="1217.5" y="2215" font-size="12" fill="#20374c">AS-43  reservations_stock.dossier_id → dossiers_reparation  [0..N]</text><text x="1217.5" y="2238" font-size="12" fill="#20374c">AS-44  reservations_stock.piece_id → pieces  [0..N]</text><text x="1217.5" y="2261" font-size="12" fill="#20374c">AS-45  evenements_reservation.reservation_id → reservations_stock  [1..N (minimum par workflow)]</text><text x="1217.5" y="2284" font-size="12" fill="#20374c">AS-46  evenements_reservation.initiateur_id → utilisateurs  [0..N]</text><text x="1217.5" y="2307" font-size="12" fill="#20374c">AS-47  mouvements_stock.piece_id → pieces  [0..N]</text><text x="1217.5" y="2330" font-size="12" fill="#20374c">AS-48  mouvements_stock.responsable_id → utilisateurs  [0..N]</text><text x="1217.5" y="2353" font-size="12" fill="#20374c">AS-49  mouvements_stock.reservation_id → reservations_stock  [0..N]</text><text x="1217.5" y="2376" font-size="12" fill="#20374c">AS-50  mouvements_stock.intervention_id → interventions  [0..N]</text><text x="1217.5" y="2399" font-size="12" fill="#20374c">AS-51  mouvements_stock.dossier_id → dossiers_reparation  [0..N]</text><text x="1217.5" y="2422" font-size="12" fill="#20374c">AS-52  mouvements_stock.sortie_origine_id → mouvements_stock  [0..N]</text><text x="1217.5" y="2445" font-size="12" fill="#20374c">AS-53  frais_reels.dossier_id → dossiers_reparation  [0..N]</text><text x="1217.5" y="2468" font-size="12" fill="#20374c">AS-54  frais_reels.version_id → versions_devis  [0..N]</text><text x="1217.5" y="2491" font-size="12" fill="#20374c">AS-55  frais_reels.sortie_id → mouvements_stock  [0..N]</text><text x="1217.5" y="2514" font-size="12" fill="#20374c">AS-56  frais_reels.saisi_par_id → utilisateurs  [0..N]</text><text x="1217.5" y="2537" font-size="12" fill="#20374c">AS-57  situations_financieres.dossier_id → dossiers_reparation  [0..1]</text><text x="1217.5" y="2560" font-size="12" fill="#20374c">AS-58  situations_financieres.version_base_id → versions_devis  [0..1]</text><text x="1217.5" y="2583" font-size="12" fill="#20374c">Support  situations_financieres.finalise_par_id → utilisateurs  [0..N]</text><text x="1217.5" y="2606" font-size="12" fill="#20374c">AS-59  paiements.situation_id → situations_financieres  [0..N]</text><text x="1217.5" y="2629" font-size="12" fill="#20374c">AS-60  paiements.encaisse_par_id → utilisateurs  [0..N]</text><text x="1217.5" y="2652" font-size="12" fill="#20374c">AS-61  corrections_paiement.paiement_id → paiements  [0..1]</text><text x="1217.5" y="2675" font-size="12" fill="#20374c">AS-62  corrections_paiement.auteur_id → utilisateurs  [0..N]</text><text x="1217.5" y="2698" font-size="12" fill="#20374c">AS-63  rectifications_montant.situation_id → situations_financieres  [0..N]</text><text x="1217.5" y="2721" font-size="12" fill="#20374c">AS-64  rectifications_montant.auteur_id → utilisateurs  [0..N]</text><text x="1217.5" y="2744" font-size="12" fill="#a65b16">AS-27  versions_devis.devis_en_vigueur_id (générée) → devis  [Lien logique, PAS une FK ; exactement 1 par devis via workflow ; UNIQUE assure au plus 1] logique</text><text x="1217.5" y="2767" font-size="12" fill="#a65b16">D32  journal_technique.type_entite, entite_id → diagnostics  [0..N] logique</text></g></svg>
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-01.puml)

```plantuml
@startuml
hide methods
skinparam shadowing false
left to right direction
title DR-01 — Identité, réception et dossiers (v0.15)
entity "utilisateurs" as utilisateurs {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *email : VARCHAR(254)
  *mot_de_passe_hash : VARCHAR(255)
  *nom : VARCHAR(120)
  *prenom : VARCHAR(120)
  *actif : TINYINT UNSIGNED
  *role : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   email_verifie_le : DATETIME(6)
}
entity "clients" as clients {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *nom : VARCHAR(120)
  *prenom : VARCHAR(120)
   telephone : VARCHAR(32)
   email_contact : VARCHAR(254)
   utilisateur_id : BIGINT UNSIGNED [FK]
}
entity "categories_appareil" as categories_appareil {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *libelle : VARCHAR(150)
}
entity "appareils" as appareils {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *designation : VARCHAR(180)
   marque : VARCHAR(120)
   modele : VARCHAR(120)
   numero_serie : VARCHAR(150)
  *client_id : BIGINT UNSIGNED [FK]
  *categorie_id : BIGINT UNSIGNED [FK]
}
entity "dossiers_reparation" as dossiers_reparation {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *recu_le : DATETIME(6)
  *motif_depot : TEXT
  *avancement : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *resultat : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   fin_sans_travaux_le : DATETIME(6)
   appareil_actif_id : BIGINT UNSIGNED [G]
  *appareil_id : BIGINT UNSIGNED [FK]
  *receptionne_par_id : BIGINT UNSIGNED [FK]
}
entity "affectations_technicien" as affectations_technicien {
  *id : BIGINT UNSIGNED [PK]
  *affecte_le : DATETIME(6)
  *dossier_id : BIGINT UNSIGNED [FK]
  *technicien_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "historiques_statut" as historiques_statut {
  *id : BIGINT UNSIGNED [PK]
   avant : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *apres : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   resultat_avant : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *resultat_apres : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *survenu_le : DATETIME(6)
  *origine : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   motif : TEXT
  *code_action : VARCHAR(64)
  *dossier_id : BIGINT UNSIGNED [FK]
   initiateur_id : BIGINT UNSIGNED [FK]
}
entity "annulations" as annulations {
  *id : BIGINT UNSIGNED [PK]
  *annule_le : DATETIME(6)
  *motif : TEXT
  *travaux_commences : TINYINT UNSIGNED
  *role_auteur_au_moment : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *resultat_au_moment : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "abandons" as abandons {
  *id : BIGINT UNSIGNED [PK]
  *signale_le : DATETIME(6)
  *motif_signalement : TEXT
   decide_le : DATETIME(6)
   motif_decision : TEXT
  *decision : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *dossier_id : BIGINT UNSIGNED [FK]
  *signale_par_id : BIGINT UNSIGNED [FK]
   decide_par_id : BIGINT UNSIGNED [FK]
}
entity "restitutions" as restitutions {
  *id : BIGINT UNSIGNED [PK]
  *restitue_le : DATETIME(6)
  *resultat_conserve : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *solde_au_moment : DECIMAL(15,2)
  *dossier_id : BIGINT UNSIGNED [FK]
  *remis_par_id : BIGINT UNSIGNED [FK]
}
utilisateurs |o--o| clients : AS-01 / utilisateur_id
clients ||--o{ appareils : AS-02 / client_id
categories_appareil ||--o{ appareils : AS-03 / categorie_id
appareils ||--o{ dossiers_reparation : AS-04 / appareil_id
utilisateurs ||--o{ dossiers_reparation : AS-05 / receptionne_par_id
dossiers_reparation ||--o| affectations_technicien : AS-06 / dossier_id
utilisateurs ||--o{ affectations_technicien : AS-07 / technicien_id
utilisateurs ||--o{ affectations_technicien : AS-08 / auteur_id
dossiers_reparation ||--|{ historiques_statut : AS-09 / dossier_id
utilisateurs |o--o{ historiques_statut : AS-10 / initiateur_id
dossiers_reparation ||--o| annulations : AS-11 / dossier_id
utilisateurs ||--o{ annulations : AS-12 / auteur_id
dossiers_reparation ||--o{ abandons : AS-13 / dossier_id
utilisateurs ||--o{ abandons : AS-14 / signale_par_id
utilisateurs |o--o{ abandons : AS-15 / decide_par_id
dossiers_reparation ||--o| restitutions : AS-16 / dossier_id
utilisateurs ||--o{ restitutions : AS-17 / remis_par_id
legend bottom
  PK = primaire, FK = étrangère, G = générée ; * = NOT NULL
  DECIMAL(15,2) / DECIMAL(19,6) : tailles validées D38-A
  DATETIME(6) UTC, horloge serveur
  AS-27 et D32 : liens logiques, pas de FK
endlegend
@enduml
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-01.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1890" height="1894" viewBox="0 0 1890 1894" role="img"><title>DR-01 — Identité, réception et dossiers</title><desc>Relations et colonnes issues du dictionnaire v0.15. Les liens logiques sont pointillés.</desc><rect width="100%" height="100%" fill="#ffffff"/><g font-family="Arial, sans-serif"><text x="35" y="38" font-size="26" font-weight="bold" fill="#17314b">DR-01 — Identité, réception et dossiers</text><text x="35" y="65" font-size="14" fill="#536a82">v0.15 · PK / FK / G · DATETIME(6) UTC · DECIMAL validés D38-A · traits pointillés : liens logiques</text><path d="M585 125 H605 V125 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 129 H1247 V453 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 133 H1889 V457 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 461 H626 V461 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 141 H633 V465 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 449 H1240 V449 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 129 H612 V453 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 133 H619 V457 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 461 H1261 V825 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 141 H633 V829 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 449 H1240 V813 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 129 H612 V817 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 457 H1254 V821 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 137 H626 V825 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 141 H633 V829 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 449 H1240 V1177 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 129 H612 V1181 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><rect x="35" y="102" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="125" font-size="15" font-weight="bold" fill="#fff">utilisateurs</text><text x="47" y="158" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="178" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="198" font-size="12" fill="#20374c">email</text><text x="348.5" y="198" font-size="11" fill="#536a82">VARCHAR(254)</text><text x="47" y="218" font-size="12" fill="#20374c">mot_de_passe_hash</text><text x="348.5" y="218" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="47" y="238" font-size="12" fill="#20374c">nom</text><text x="348.5" y="238" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="47" y="258" font-size="12" fill="#20374c">prenom</text><text x="348.5" y="258" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="47" y="278" font-size="12" fill="#20374c">actif</text><text x="348.5" y="278" font-size="11" fill="#536a82">TINYINT U</text><text x="47" y="298" font-size="12" fill="#20374c">role</text><text x="348.5" y="298" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="318" font-size="12" fill="#20374c">email_verifie_le ?</text><text x="348.5" y="318" font-size="11" fill="#536a82">DATETIME(6)</text><rect x="670" y="102" width="550" height="199" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="125" font-size="15" font-weight="bold" fill="#fff">clients</text><text x="682" y="158" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="178" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="198" font-size="12" fill="#20374c">nom</text><text x="983.5" y="198" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="682" y="218" font-size="12" fill="#20374c">prenom</text><text x="983.5" y="218" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="682" y="238" font-size="12" fill="#20374c">telephone ?</text><text x="983.5" y="238" font-size="11" fill="#536a82">VARCHAR(32)</text><text x="682" y="258" font-size="12" fill="#20374c">email_contact ?</text><text x="983.5" y="258" font-size="11" fill="#536a82">VARCHAR(254)</text><text x="682" y="278" font-size="12" fill="#20374c">FK utilisateur_id ?</text><text x="983.5" y="278" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="102" width="550" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="125" font-size="15" font-weight="bold" fill="#fff">categories_appareil</text><text x="1317" y="158" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="178" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="198" font-size="12" fill="#20374c">libelle</text><text x="1618.5" y="198" font-size="11" fill="#536a82">VARCHAR(150)</text><rect x="35" y="426" width="550" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="449" font-size="15" font-weight="bold" fill="#fff">appareils</text><text x="47" y="482" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="502" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="502" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="522" font-size="12" fill="#20374c">designation</text><text x="348.5" y="522" font-size="11" fill="#536a82">VARCHAR(180)</text><text x="47" y="542" font-size="12" fill="#20374c">marque ?</text><text x="348.5" y="542" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="47" y="562" font-size="12" fill="#20374c">modele ?</text><text x="348.5" y="562" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="47" y="582" font-size="12" fill="#20374c">numero_serie ?</text><text x="348.5" y="582" font-size="11" fill="#536a82">VARCHAR(150)</text><text x="47" y="602" font-size="12" fill="#20374c">FK client_id</text><text x="348.5" y="602" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="622" font-size="12" fill="#20374c">FK categorie_id</text><text x="348.5" y="622" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="426" width="550" height="279" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="449" font-size="15" font-weight="bold" fill="#fff">dossiers_reparation</text><text x="682" y="482" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="502" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="502" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="522" font-size="12" fill="#20374c">reference</text><text x="983.5" y="522" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="682" y="542" font-size="12" fill="#20374c">recu_le</text><text x="983.5" y="542" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="562" font-size="12" fill="#20374c">motif_depot</text><text x="983.5" y="562" font-size="11" fill="#536a82">TEXT</text><text x="682" y="582" font-size="12" fill="#20374c">avancement</text><text x="983.5" y="582" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="602" font-size="12" fill="#20374c">resultat</text><text x="983.5" y="602" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="622" font-size="12" fill="#20374c">fin_sans_travaux_le ?</text><text x="983.5" y="622" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="642" font-size="12" fill="#20374c">G appareil_actif_id ?</text><text x="983.5" y="642" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="662" font-size="12" fill="#20374c">FK appareil_id</text><text x="983.5" y="662" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="682" font-size="12" fill="#20374c">FK receptionne_par_id</text><text x="983.5" y="682" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="426" width="550" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="449" font-size="15" font-weight="bold" fill="#fff">affectations_technicien</text><text x="1317" y="482" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="502" font-size="12" fill="#20374c">affecte_le</text><text x="1618.5" y="502" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="522" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="522" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="542" font-size="12" fill="#20374c">FK technicien_id</text><text x="1618.5" y="542" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="562" font-size="12" fill="#20374c">FK auteur_id</text><text x="1618.5" y="562" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="790" width="550" height="279" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="790" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="813" font-size="15" font-weight="bold" fill="#fff">historiques_statut</text><text x="47" y="846" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="846" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="866" font-size="12" fill="#20374c">avant ?</text><text x="348.5" y="866" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="886" font-size="12" fill="#20374c">apres</text><text x="348.5" y="886" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="906" font-size="12" fill="#20374c">resultat_avant ?</text><text x="348.5" y="906" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="926" font-size="12" fill="#20374c">resultat_apres</text><text x="348.5" y="926" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="946" font-size="12" fill="#20374c">survenu_le</text><text x="348.5" y="946" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="966" font-size="12" fill="#20374c">origine</text><text x="348.5" y="966" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="986" font-size="12" fill="#20374c">motif ?</text><text x="348.5" y="986" font-size="11" fill="#536a82">TEXT</text><text x="47" y="1006" font-size="12" fill="#20374c">code_action</text><text x="348.5" y="1006" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="47" y="1026" font-size="12" fill="#20374c">FK dossier_id</text><text x="348.5" y="1026" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1046" font-size="12" fill="#20374c">FK initiateur_id ?</text><text x="348.5" y="1046" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="790" width="550" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="790" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="813" font-size="15" font-weight="bold" fill="#fff">annulations</text><text x="682" y="846" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="846" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="866" font-size="12" fill="#20374c">annule_le</text><text x="983.5" y="866" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="886" font-size="12" fill="#20374c">motif</text><text x="983.5" y="886" font-size="11" fill="#536a82">TEXT</text><text x="682" y="906" font-size="12" fill="#20374c">travaux_commences</text><text x="983.5" y="906" font-size="11" fill="#536a82">TINYINT U</text><text x="682" y="926" font-size="12" fill="#20374c">role_auteur_au_moment</text><text x="983.5" y="926" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="946" font-size="12" fill="#20374c">resultat_au_moment</text><text x="983.5" y="946" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="966" font-size="12" fill="#20374c">FK dossier_id</text><text x="983.5" y="966" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="986" font-size="12" fill="#20374c">FK auteur_id</text><text x="983.5" y="986" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="790" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="790" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="813" font-size="15" font-weight="bold" fill="#fff">abandons</text><text x="1317" y="846" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="846" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="866" font-size="12" fill="#20374c">signale_le</text><text x="1618.5" y="866" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="886" font-size="12" fill="#20374c">motif_signalement</text><text x="1618.5" y="886" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="906" font-size="12" fill="#20374c">decide_le ?</text><text x="1618.5" y="906" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="926" font-size="12" fill="#20374c">motif_decision ?</text><text x="1618.5" y="926" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="946" font-size="12" fill="#20374c">decision</text><text x="1618.5" y="946" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="966" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="966" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="986" font-size="12" fill="#20374c">FK signale_par_id</text><text x="1618.5" y="986" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="1006" font-size="12" fill="#20374c">FK decide_par_id ?</text><text x="1618.5" y="1006" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="1154" width="550" height="179" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1154" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="1177" font-size="15" font-weight="bold" fill="#fff">restitutions</text><text x="47" y="1210" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="1210" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1230" font-size="12" fill="#20374c">restitue_le</text><text x="348.5" y="1230" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1250" font-size="12" fill="#20374c">resultat_conserve</text><text x="348.5" y="1250" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="1270" font-size="12" fill="#20374c">solde_au_moment</text><text x="348.5" y="1270" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="1290" font-size="12" fill="#20374c">FK dossier_id</text><text x="348.5" y="1290" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1310" font-size="12" fill="#20374c">FK remis_par_id</text><text x="348.5" y="1310" font-size="11" fill="#536a82">BIGINT U</text><text x="35" y="1426" font-size="20" font-weight="bold" fill="#17314b">Registre des relations — 17 liens représentés</text><text x="35" y="1450" font-size="13" fill="#536a82">Enfant → parent · cardinalité parent → enfant ; la liste explicite les traits et références.</text><text x="35" y="1476" font-size="12" fill="#20374c">AS-01  clients.utilisateur_id → utilisateurs  [0..1]</text><text x="35" y="1499" font-size="12" fill="#20374c">AS-02  appareils.client_id → clients  [0..N]</text><text x="35" y="1522" font-size="12" fill="#20374c">AS-03  appareils.categorie_id → categories_appareil  [0..N]</text><text x="35" y="1545" font-size="12" fill="#20374c">AS-04  dossiers_reparation.appareil_id → appareils  [0..N]</text><text x="35" y="1568" font-size="12" fill="#20374c">AS-05  dossiers_reparation.receptionne_par_id → utilisateurs  [0..N]</text><text x="35" y="1591" font-size="12" fill="#20374c">AS-06  affectations_technicien.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="1614" font-size="12" fill="#20374c">AS-07  affectations_technicien.technicien_id → utilisateurs  [0..N]</text><text x="35" y="1637" font-size="12" fill="#20374c">AS-08  affectations_technicien.auteur_id → utilisateurs  [0..N]</text><text x="35" y="1660" font-size="12" fill="#20374c">AS-09  historiques_statut.dossier_id → dossiers_reparation  [1..N (minimum par workflow)]</text><text x="35" y="1683" font-size="12" fill="#20374c">AS-10  historiques_statut.initiateur_id → utilisateurs  [0..N]</text><text x="35" y="1706" font-size="12" fill="#20374c">AS-11  annulations.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="1729" font-size="12" fill="#20374c">AS-12  annulations.auteur_id → utilisateurs  [0..N]</text><text x="35" y="1752" font-size="12" fill="#20374c">AS-13  abandons.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1775" font-size="12" fill="#20374c">AS-14  abandons.signale_par_id → utilisateurs  [0..N]</text><text x="35" y="1798" font-size="12" fill="#20374c">AS-15  abandons.decide_par_id → utilisateurs  [0..N]</text><text x="35" y="1821" font-size="12" fill="#20374c">AS-16  restitutions.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="1844" font-size="12" fill="#20374c">AS-17  restitutions.remis_par_id → utilisateurs  [0..N]</text></g></svg>
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-02.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-02.puml)

```plantuml
@startuml
hide methods
skinparam shadowing false
left to right direction
title DR-02 — Diagnostic, journal générique et devis (v0.15)
entity "tarifs_diagnostic" as tarifs_diagnostic {
  *id : BIGINT UNSIGNED [PK]
  *montant : DECIMAL(15,2)
  *modifie_le : DATETIME(6)
  *categorie_id : BIGINT UNSIGNED [FK]
  *modifie_par_id : BIGINT UNSIGNED [FK]
}
entity "accords_diagnostic" as accords_diagnostic {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *montant_accepte : DECIMAL(15,2)
  *accepte_le : DATETIME(6)
   version_conditions : VARCHAR(128)
  *preuve_accord : TEXT
  *dossier_id : BIGINT UNSIGNED [FK]
  *client_signataire_id : BIGINT UNSIGNED [FK]
}
entity "diagnostics" as diagnostics {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
   commence_le : DATETIME(6)
   realise_le : DATETIME(6)
  *constats : TEXT
   conclusion : TEXT
  *dossier_id : BIGINT UNSIGNED [FK]
  *accord_id : BIGINT UNSIGNED [FK]
  *technicien_id : BIGINT UNSIGNED [FK]
}
entity "journal_technique" as journal_technique {
  *id : BIGINT UNSIGNED [PK]
  *type_entite : VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin
  *entite_id : BIGINT UNSIGNED
  *type_evenement : VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin
  *survenu_le : DATETIME(6)
  *origine : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   auteur_id : BIGINT UNSIGNED [FK]
   dossier_id : BIGINT UNSIGNED [FK]
  *donnees : JSON
}
entity "parametres_atelier" as parametres_atelier {
  *id : TINYINT UNSIGNED [PK]
  *duree_validite_devis_jours : INT UNSIGNED
   duree_reservation_secondes : INT UNSIGNED
}
entity "devis" as devis {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *dossier_id : BIGINT UNSIGNED [FK]
}
entity "versions_devis" as versions_devis {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *numero : INT UNSIGNED
  *creee_le : DATETIME(6)
   soumise_le : DATETIME(6)
   expire_le : DATETIME(6)
   remplacee_le : DATETIME(6)
  *montant_diagnostic : DECIMAL(15,2)
  *remise : DECIMAL(15,2)
   devis_en_vigueur_id : BIGINT UNSIGNED [G]
  *devis_id : BIGINT UNSIGNED [FK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *createur_id : BIGINT UNSIGNED [FK]
   gerant_remise_id : BIGINT UNSIGNED [FK]
}
entity "lignes_devis" as lignes_devis {
  *id : BIGINT UNSIGNED [PK]
  *type : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *libelle : VARCHAR(255)
  *quantite : INT UNSIGNED
  *prix_unitaire : DECIMAL(15,2)
  *version_id : BIGINT UNSIGNED [FK]
   piece_id : BIGINT UNSIGNED [FK]
}
entity "decisions_devis" as decisions_devis {
  *id : BIGINT UNSIGNED [PK]
  *choix : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *decide_le : DATETIME(6)
  *version_id : BIGINT UNSIGNED [FK]
  *client_decideur_id : BIGINT UNSIGNED [FK]
}
entity "dossiers_reparation" as dossiers_reparation {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *recu_le : DATETIME(6)
  *motif_depot : TEXT
  *avancement : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *resultat : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   fin_sans_travaux_le : DATETIME(6)
   appareil_actif_id : BIGINT UNSIGNED [G]
  *appareil_id : BIGINT UNSIGNED [FK]
  *receptionne_par_id : BIGINT UNSIGNED [FK]
}
entity "categories_appareil" as categories_appareil {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *libelle : VARCHAR(150)
}
entity "pieces" as pieces {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *designation : VARCHAR(180)
  *seuil_minimal : INT UNSIGNED
  *stock_physique : INT UNSIGNED
  *cump : DECIMAL(19,6)
  *stock_reserve : INT UNSIGNED
  *stock_disponible : INT UNSIGNED [G]
}
entity "utilisateurs" as utilisateurs {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *email : VARCHAR(254)
  *mot_de_passe_hash : VARCHAR(255)
  *nom : VARCHAR(120)
  *prenom : VARCHAR(120)
  *actif : TINYINT UNSIGNED
  *role : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   email_verifie_le : DATETIME(6)
}
utilisateurs ||--o{ dossiers_reparation : AS-05 / receptionne_par_id
categories_appareil ||--o| tarifs_diagnostic : AS-18 / categorie_id
utilisateurs ||--o{ tarifs_diagnostic : AS-19 / modifie_par_id
dossiers_reparation ||--o| accords_diagnostic : AS-20 / dossier_id
utilisateurs ||--o{ accords_diagnostic : AS-21 / client_signataire_id
dossiers_reparation ||--o| diagnostics : AS-22 / dossier_id
accords_diagnostic ||--o| diagnostics : AS-23 / accord_id
utilisateurs ||--o{ diagnostics : AS-24 / technicien_id
dossiers_reparation |o--o{ journal_technique : technique / dossier_id
utilisateurs |o--o{ journal_technique : technique / auteur_id
dossiers_reparation ||--o| devis : AS-25 / dossier_id
devis ||--|{ versions_devis : AS-26 / devis_id
dossiers_reparation ||--o{ versions_devis : technique / dossier_id
utilisateurs ||--o{ versions_devis : AS-28 / createur_id
utilisateurs |o--o{ versions_devis : AS-29 / gerant_remise_id
versions_devis ||--o{ lignes_devis : AS-30 / version_id
pieces |o--o{ lignes_devis : AS-31 / piece_id
versions_devis ||--o| decisions_devis : AS-32 / version_id
utilisateurs ||--o{ decisions_devis : AS-33 / client_decideur_id
devis ..> versions_devis : AS-27 / devis_en_vigueur_id (générée) (logique)
diagnostics ..> journal_technique : D32 / type_entite, entite_id (logique)
legend bottom
  PK = primaire, FK = étrangère, G = générée ; * = NOT NULL
  DECIMAL(15,2) / DECIMAL(19,6) : tailles validées D38-A
  DATETIME(6) UTC, horloge serveur
  AS-27 et D32 : liens logiques, pas de FK
endlegend
@enduml
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-02.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-02.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1890" height="2430" viewBox="0 0 1890 2430" role="img"><title>DR-02 — Diagnostic, journal générique et devis</title><desc>Relations et colonnes issues du dictionnaire v0.15. Les liens logiques sont pointillés.</desc><rect width="100%" height="100%" fill="#ffffff"/><g font-family="Arial, sans-serif"><text x="35" y="38" font-size="26" font-weight="bold" fill="#17314b">DR-02 — Diagnostic, journal générique et devis</text><text x="35" y="65" font-size="14" fill="#536a82">v0.15 · PK / FK / G · DATETIME(6) UTC · DECIMAL validés D38-A · traits pointillés : liens logiques</text><path d="M585 1561 H605 V1197 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1201 H1247 V129 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1569 H619 V133 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1209 H626 V137 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1577 H633 V141 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1197 H605 V125 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 129 H1247 V129 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1569 H619 V133 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1209 H626 V461 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1577 H633 V465 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1197 H605 V449 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 453 H1882 V777 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1205 H619 V781 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1573 H626 V785 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1577 H633 V789 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 773 H605 V773 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 1201 H1882 V777 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 781 H619 V781 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1573 H626 V785 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 465 H1903 V789 H35" fill="none" stroke="#a65b16" stroke-width="1.15" stroke-dasharray="5 4" opacity=".67"/><path d="M1855 125 H1875 V449 H35" fill="none" stroke="#a65b16" stroke-width="1.15" stroke-dasharray="5 4" opacity=".67"/><rect x="35" y="102" width="550" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="125" font-size="15" font-weight="bold" fill="#fff">tarifs_diagnostic</text><text x="47" y="158" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="178" font-size="12" fill="#20374c">montant</text><text x="348.5" y="178" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="198" font-size="12" fill="#20374c">modifie_le</text><text x="348.5" y="198" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="218" font-size="12" fill="#20374c">FK categorie_id</text><text x="348.5" y="218" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="238" font-size="12" fill="#20374c">FK modifie_par_id</text><text x="348.5" y="238" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="102" width="550" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="125" font-size="15" font-weight="bold" fill="#fff">accords_diagnostic</text><text x="682" y="158" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="178" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="198" font-size="12" fill="#20374c">montant_accepte</text><text x="983.5" y="198" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="682" y="218" font-size="12" fill="#20374c">accepte_le</text><text x="983.5" y="218" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="238" font-size="12" fill="#20374c">version_conditions ?</text><text x="983.5" y="238" font-size="11" fill="#536a82">VARCHAR(128)</text><text x="682" y="258" font-size="12" fill="#20374c">preuve_accord</text><text x="983.5" y="258" font-size="11" fill="#536a82">TEXT</text><text x="682" y="278" font-size="12" fill="#20374c">FK dossier_id</text><text x="983.5" y="278" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="298" font-size="12" fill="#20374c">FK client_signataire_id</text><text x="983.5" y="298" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="102" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="125" font-size="15" font-weight="bold" fill="#fff">diagnostics</text><text x="1317" y="158" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="178" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="198" font-size="12" fill="#20374c">commence_le ?</text><text x="1618.5" y="198" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="218" font-size="12" fill="#20374c">realise_le ?</text><text x="1618.5" y="218" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="238" font-size="12" fill="#20374c">constats</text><text x="1618.5" y="238" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="258" font-size="12" fill="#20374c">conclusion ?</text><text x="1618.5" y="258" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="278" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="278" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="298" font-size="12" fill="#20374c">FK accord_id</text><text x="1618.5" y="298" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="318" font-size="12" fill="#20374c">FK technicien_id</text><text x="1618.5" y="318" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="426" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="426" width="550" height="36" rx="5" fill="#785b37"/><text x="47" y="449" font-size="15" font-weight="bold" fill="#fff">journal_technique</text><text x="47" y="482" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="502" font-size="12" fill="#20374c">type_entite</text><text x="348.5" y="502" font-size="11" fill="#536a82">VARCHAR(64) ascii_bin</text><text x="47" y="522" font-size="12" fill="#20374c">entite_id</text><text x="348.5" y="522" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="542" font-size="12" fill="#20374c">type_evenement</text><text x="348.5" y="542" font-size="11" fill="#536a82">VARCHAR(64) ascii_bin</text><text x="47" y="562" font-size="12" fill="#20374c">survenu_le</text><text x="348.5" y="562" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="582" font-size="12" fill="#20374c">origine</text><text x="348.5" y="582" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="602" font-size="12" fill="#20374c">FK auteur_id ?</text><text x="348.5" y="602" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="622" font-size="12" fill="#20374c">FK dossier_id ?</text><text x="348.5" y="622" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="642" font-size="12" fill="#20374c">donnees</text><text x="348.5" y="642" font-size="11" fill="#536a82">JSON</text><rect x="670" y="426" width="550" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="449" font-size="15" font-weight="bold" fill="#fff">parametres_atelier</text><text x="682" y="482" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="482" font-size="11" fill="#536a82">TINYINT U</text><text x="682" y="502" font-size="12" fill="#20374c">duree_validite_devis_jours</text><text x="983.5" y="502" font-size="11" fill="#536a82">INT U</text><text x="682" y="522" font-size="12" fill="#20374c">duree_reservation_secondes ?</text><text x="983.5" y="522" font-size="11" fill="#536a82">INT U</text><rect x="1305" y="426" width="550" height="139" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="449" font-size="15" font-weight="bold" fill="#fff">devis</text><text x="1317" y="482" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="502" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="502" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="522" font-size="12" fill="#20374c">reference</text><text x="1618.5" y="522" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="1317" y="542" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="542" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="750" width="550" height="339" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="750" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="773" font-size="15" font-weight="bold" fill="#fff">versions_devis</text><text x="47" y="806" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="806" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="826" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="826" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="846" font-size="12" fill="#20374c">numero</text><text x="348.5" y="846" font-size="11" fill="#536a82">INT U</text><text x="47" y="866" font-size="12" fill="#20374c">creee_le</text><text x="348.5" y="866" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="886" font-size="12" fill="#20374c">soumise_le ?</text><text x="348.5" y="886" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="906" font-size="12" fill="#20374c">expire_le ?</text><text x="348.5" y="906" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="926" font-size="12" fill="#20374c">remplacee_le ?</text><text x="348.5" y="926" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="946" font-size="12" fill="#20374c">montant_diagnostic</text><text x="348.5" y="946" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="966" font-size="12" fill="#20374c">remise</text><text x="348.5" y="966" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="986" font-size="12" fill="#20374c">G devis_en_vigueur_id ?</text><text x="348.5" y="986" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1006" font-size="12" fill="#20374c">FK devis_id</text><text x="348.5" y="1006" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1026" font-size="12" fill="#20374c">FK dossier_id</text><text x="348.5" y="1026" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1046" font-size="12" fill="#20374c">FK createur_id</text><text x="348.5" y="1046" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1066" font-size="12" fill="#20374c">FK gerant_remise_id ?</text><text x="348.5" y="1066" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="750" width="550" height="199" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="750" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="773" font-size="15" font-weight="bold" fill="#fff">lignes_devis</text><text x="682" y="806" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="806" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="826" font-size="12" fill="#20374c">type</text><text x="983.5" y="826" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="846" font-size="12" fill="#20374c">libelle</text><text x="983.5" y="846" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="682" y="866" font-size="12" fill="#20374c">quantite</text><text x="983.5" y="866" font-size="11" fill="#536a82">INT U</text><text x="682" y="886" font-size="12" fill="#20374c">prix_unitaire</text><text x="983.5" y="886" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="682" y="906" font-size="12" fill="#20374c">FK version_id</text><text x="983.5" y="906" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="926" font-size="12" fill="#20374c">FK piece_id ?</text><text x="983.5" y="926" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="750" width="550" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="750" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="773" font-size="15" font-weight="bold" fill="#fff">decisions_devis</text><text x="1317" y="806" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="806" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="826" font-size="12" fill="#20374c">choix</text><text x="1618.5" y="826" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="846" font-size="12" fill="#20374c">decide_le</text><text x="1618.5" y="846" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="866" font-size="12" fill="#20374c">FK version_id</text><text x="1618.5" y="866" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="886" font-size="12" fill="#20374c">FK client_decideur_id</text><text x="1618.5" y="886" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="1174" width="550" height="279" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1174" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="1197" font-size="15" font-weight="bold" fill="#fff">dossiers_reparation</text><text x="47" y="1230" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="1230" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1250" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="1250" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="1270" font-size="12" fill="#20374c">reference</text><text x="348.5" y="1270" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="47" y="1290" font-size="12" fill="#20374c">recu_le</text><text x="348.5" y="1290" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1310" font-size="12" fill="#20374c">motif_depot</text><text x="348.5" y="1310" font-size="11" fill="#536a82">TEXT</text><text x="47" y="1330" font-size="12" fill="#20374c">avancement</text><text x="348.5" y="1330" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="1350" font-size="12" fill="#20374c">resultat</text><text x="348.5" y="1350" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="1370" font-size="12" fill="#20374c">fin_sans_travaux_le ?</text><text x="348.5" y="1370" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1390" font-size="12" fill="#20374c">G appareil_actif_id ?</text><text x="348.5" y="1390" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1410" font-size="12" fill="#20374c">FK appareil_id</text><text x="348.5" y="1410" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1430" font-size="12" fill="#20374c">FK receptionne_par_id</text><text x="348.5" y="1430" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="1174" width="550" height="119" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="1174" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="1197" font-size="15" font-weight="bold" fill="#fff">categories_appareil</text><text x="682" y="1230" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="1230" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1250" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="1250" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="1270" font-size="12" fill="#20374c">libelle</text><text x="983.5" y="1270" font-size="11" fill="#536a82">VARCHAR(150)</text><rect x="1305" y="1174" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="1174" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="1197" font-size="15" font-weight="bold" fill="#fff">pieces</text><text x="1317" y="1230" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="1230" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="1250" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="1250" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="1270" font-size="12" fill="#20374c">reference</text><text x="1618.5" y="1270" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="1317" y="1290" font-size="12" fill="#20374c">designation</text><text x="1618.5" y="1290" font-size="11" fill="#536a82">VARCHAR(180)</text><text x="1317" y="1310" font-size="12" fill="#20374c">seuil_minimal</text><text x="1618.5" y="1310" font-size="11" fill="#536a82">INT U</text><text x="1317" y="1330" font-size="12" fill="#20374c">stock_physique</text><text x="1618.5" y="1330" font-size="11" fill="#536a82">INT U</text><text x="1317" y="1350" font-size="12" fill="#20374c">cump</text><text x="1618.5" y="1350" font-size="11" fill="#536a82">DECIMAL(19,6)</text><text x="1317" y="1370" font-size="12" fill="#20374c">stock_reserve</text><text x="1618.5" y="1370" font-size="11" fill="#536a82">INT U</text><text x="1317" y="1390" font-size="12" fill="#20374c">G stock_disponible</text><text x="1618.5" y="1390" font-size="11" fill="#536a82">INT U</text><rect x="35" y="1538" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1538" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="1561" font-size="15" font-weight="bold" fill="#fff">utilisateurs</text><text x="47" y="1594" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="1594" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1614" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="1614" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="1634" font-size="12" fill="#20374c">email</text><text x="348.5" y="1634" font-size="11" fill="#536a82">VARCHAR(254)</text><text x="47" y="1654" font-size="12" fill="#20374c">mot_de_passe_hash</text><text x="348.5" y="1654" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="47" y="1674" font-size="12" fill="#20374c">nom</text><text x="348.5" y="1674" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="47" y="1694" font-size="12" fill="#20374c">prenom</text><text x="348.5" y="1694" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="47" y="1714" font-size="12" fill="#20374c">actif</text><text x="348.5" y="1714" font-size="11" fill="#536a82">TINYINT U</text><text x="47" y="1734" font-size="12" fill="#20374c">role</text><text x="348.5" y="1734" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="1754" font-size="12" fill="#20374c">email_verifie_le ?</text><text x="348.5" y="1754" font-size="11" fill="#536a82">DATETIME(6)</text><text x="35" y="1870" font-size="20" font-weight="bold" fill="#17314b">Registre des relations — 21 liens représentés</text><text x="35" y="1894" font-size="13" fill="#536a82">Enfant → parent · cardinalité parent → enfant ; la liste explicite les traits et références.</text><text x="35" y="1920" font-size="12" fill="#20374c">AS-05  dossiers_reparation.receptionne_par_id → utilisateurs  [0..N]</text><text x="35" y="1943" font-size="12" fill="#20374c">AS-18  tarifs_diagnostic.categorie_id → categories_appareil  [0..1]</text><text x="35" y="1966" font-size="12" fill="#20374c">AS-19  tarifs_diagnostic.modifie_par_id → utilisateurs  [0..N]</text><text x="35" y="1989" font-size="12" fill="#20374c">AS-20  accords_diagnostic.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2012" font-size="12" fill="#20374c">AS-21  accords_diagnostic.client_signataire_id → utilisateurs  [0..N]</text><text x="35" y="2035" font-size="12" fill="#20374c">AS-22  diagnostics.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2058" font-size="12" fill="#20374c">AS-23  diagnostics.accord_id → accords_diagnostic  [0..1]</text><text x="35" y="2081" font-size="12" fill="#20374c">AS-24  diagnostics.technicien_id → utilisateurs  [0..N]</text><text x="35" y="2104" font-size="12" fill="#20374c">Support  journal_technique.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2127" font-size="12" fill="#20374c">Support  journal_technique.auteur_id → utilisateurs  [0..N]</text><text x="35" y="2150" font-size="12" fill="#20374c">AS-25  devis.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="2173" font-size="12" fill="#20374c">AS-26  versions_devis.devis_id → devis  [1..N (minimum par workflow)]</text><text x="35" y="2196" font-size="12" fill="#20374c">Support  versions_devis.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2219" font-size="12" fill="#20374c">AS-28  versions_devis.createur_id → utilisateurs  [0..N]</text><text x="35" y="2242" font-size="12" fill="#20374c">AS-29  versions_devis.gerant_remise_id → utilisateurs  [0..N]</text><text x="35" y="2265" font-size="12" fill="#20374c">AS-30  lignes_devis.version_id → versions_devis  [0..N]</text><text x="35" y="2288" font-size="12" fill="#20374c">AS-31  lignes_devis.piece_id → pieces  [0..N]</text><text x="35" y="2311" font-size="12" fill="#20374c">AS-32  decisions_devis.version_id → versions_devis  [0..1]</text><text x="35" y="2334" font-size="12" fill="#20374c">AS-33  decisions_devis.client_decideur_id → utilisateurs  [0..N]</text><text x="35" y="2357" font-size="12" fill="#a65b16">AS-27  versions_devis.devis_en_vigueur_id (générée) → devis  [Lien logique, PAS une FK ; exactement 1 par devis via workflow ; UNIQUE assure au plus 1] logique</text><text x="35" y="2380" font-size="12" fill="#a65b16">D32  journal_technique.type_entite, entite_id → diagnostics  [0..N] logique</text></g></svg>
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-03.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-03.puml)

```plantuml
@startuml
hide methods
skinparam shadowing false
left to right direction
title DR-03 — Stock et interventions (v0.15)
entity "pieces" as pieces {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *designation : VARCHAR(180)
  *seuil_minimal : INT UNSIGNED
  *stock_physique : INT UNSIGNED
  *cump : DECIMAL(19,6)
  *stock_reserve : INT UNSIGNED
  *stock_disponible : INT UNSIGNED [G]
}
entity "demandes_piece" as demandes_piece {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *quantite : INT UNSIGNED
  *demandee_le : DATETIME(6)
   motif : TEXT
  *dossier_id : BIGINT UNSIGNED [FK]
  *piece_id : BIGINT UNSIGNED [FK]
  *demandeur_id : BIGINT UNSIGNED [FK]
}
entity "reservations_stock" as reservations_stock {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *quantite_initiale : INT UNSIGNED
  *creee_le : DATETIME(6)
  *reference_operation : VARCHAR(64)
  *expire_le : DATETIME(6)
  *version_id : BIGINT UNSIGNED [FK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *piece_id : BIGINT UNSIGNED [FK]
}
entity "evenements_reservation" as evenements_reservation {
  *id : BIGINT UNSIGNED [PK]
  *type : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *quantite : INT UNSIGNED
  *survenu_le : DATETIME(6)
  *origine : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   motif : TEXT
  *reservation_id : BIGINT UNSIGNED [FK]
   initiateur_id : BIGINT UNSIGNED [FK]
}
entity "mouvements_stock" as mouvements_stock {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *type : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *quantite : INT UNSIGNED
  *date_mouvement : DATETIME(6)
   cout_unitaire_historique : DECIMAL(19,6)
   motif : TEXT
  *piece_id : BIGINT UNSIGNED [FK]
  *responsable_id : BIGINT UNSIGNED [FK]
   reservation_id : BIGINT UNSIGNED [FK]
   intervention_id : BIGINT UNSIGNED [FK]
   dossier_id : BIGINT UNSIGNED [FK]
   sortie_origine_id : BIGINT UNSIGNED [FK]
}
entity "interventions" as interventions {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
   debut_le : DATETIME(6)
   fin_le : DATETIME(6)
  *etat : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *operations_realisees : TEXT
   observations : TEXT
  *dossier_id : BIGINT UNSIGNED [FK]
  *version_id : BIGINT UNSIGNED [FK]
  *affectation_id : BIGINT UNSIGNED [FK]
}
entity "tests_techniques" as tests_techniques {
  *id : BIGINT UNSIGNED [PK]
  *libelle : VARCHAR(255)
  *realise_le : DATETIME(6)
  *resultat : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   observations : TEXT
  *intervention_id : BIGINT UNSIGNED [FK]
  *realise_par_id : BIGINT UNSIGNED [FK]
}
entity "dossiers_reparation" as dossiers_reparation {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *recu_le : DATETIME(6)
  *motif_depot : TEXT
  *avancement : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *resultat : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   fin_sans_travaux_le : DATETIME(6)
   appareil_actif_id : BIGINT UNSIGNED [G]
  *appareil_id : BIGINT UNSIGNED [FK]
  *receptionne_par_id : BIGINT UNSIGNED [FK]
}
entity "versions_devis" as versions_devis {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *numero : INT UNSIGNED
  *creee_le : DATETIME(6)
   soumise_le : DATETIME(6)
   expire_le : DATETIME(6)
   remplacee_le : DATETIME(6)
  *montant_diagnostic : DECIMAL(15,2)
  *remise : DECIMAL(15,2)
   devis_en_vigueur_id : BIGINT UNSIGNED [G]
  *devis_id : BIGINT UNSIGNED [FK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *createur_id : BIGINT UNSIGNED [FK]
   gerant_remise_id : BIGINT UNSIGNED [FK]
}
entity "affectations_technicien" as affectations_technicien {
  *id : BIGINT UNSIGNED [PK]
  *affecte_le : DATETIME(6)
  *dossier_id : BIGINT UNSIGNED [FK]
  *technicien_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "utilisateurs" as utilisateurs {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *email : VARCHAR(254)
  *mot_de_passe_hash : VARCHAR(255)
  *nom : VARCHAR(120)
  *prenom : VARCHAR(120)
  *actif : TINYINT UNSIGNED
  *role : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   email_verifie_le : DATETIME(6)
}
utilisateurs ||--o{ dossiers_reparation : AS-05 / receptionne_par_id
dossiers_reparation ||--o| affectations_technicien : AS-06 / dossier_id
utilisateurs ||--o{ affectations_technicien : AS-07 / technicien_id
utilisateurs ||--o{ affectations_technicien : AS-08 / auteur_id
dossiers_reparation ||--o{ versions_devis : technique / dossier_id
utilisateurs ||--o{ versions_devis : AS-28 / createur_id
utilisateurs |o--o{ versions_devis : AS-29 / gerant_remise_id
dossiers_reparation ||--o{ interventions : AS-34 / dossier_id
versions_devis ||--o{ interventions : AS-35 / version_id
affectations_technicien ||--o{ interventions : AS-36 / affectation_id
interventions ||--o{ tests_techniques : AS-37 / intervention_id
utilisateurs ||--o{ tests_techniques : AS-38 / realise_par_id
dossiers_reparation ||--o{ demandes_piece : AS-39 / dossier_id
pieces ||--o{ demandes_piece : AS-40 / piece_id
utilisateurs ||--o{ demandes_piece : AS-41 / demandeur_id
versions_devis ||--o{ reservations_stock : AS-42 / version_id
dossiers_reparation ||--o{ reservations_stock : AS-43 / dossier_id
pieces ||--o{ reservations_stock : AS-44 / piece_id
reservations_stock ||--|{ evenements_reservation : AS-45 / reservation_id
utilisateurs |o--o{ evenements_reservation : AS-46 / initiateur_id
pieces ||--o{ mouvements_stock : AS-47 / piece_id
utilisateurs ||--o{ mouvements_stock : AS-48 / responsable_id
reservations_stock |o--o{ mouvements_stock : AS-49 / reservation_id
interventions |o--o{ mouvements_stock : AS-50 / intervention_id
dossiers_reparation |o--o{ mouvements_stock : AS-51 / dossier_id
mouvements_stock |o--o{ mouvements_stock : AS-52 / sortie_origine_id
legend bottom
  PK = primaire, FK = étrangère, G = générée ; * = NOT NULL
  DECIMAL(15,2) / DECIMAL(19,6) : tailles validées D38-A
  DATETIME(6) UTC, horloge serveur
  AS-27 et D32 : liens logiques, pas de FK
endlegend
@enduml
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-03.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-03.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1890" height="2261" viewBox="0 0 1890 2261" role="img"><title>DR-03 — Stock et interventions</title><desc>Relations et colonnes issues du dictionnaire v0.15. Les liens logiques sont pointillés.</desc><rect width="100%" height="100%" fill="#ffffff"/><g font-family="Arial, sans-serif"><text x="35" y="38" font-size="26" font-weight="bold" fill="#17314b">DR-03 — Stock et interventions</text><text x="35" y="65" font-size="14" fill="#536a82">v0.15 · PK / FK / G · DATETIME(6) UTC · DECIMAL validés D38-A · traits pointillés : liens logiques</text><path d="M1220 1277 H1240 V853 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 857 H1247 V1281 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1285 H1254 V1285 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1289 H1261 V1289 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 869 H1268 V869 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1277 H1240 V853 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1281 H1247 V857 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 861 H1254 V457 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 865 H1896 V461 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 1293 H633 V465 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 449 H1875 V853 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1281 H1247 V857 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 861 H1254 V133 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 137 H626 V137 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1293 H1268 V141 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 853 H1875 V125 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 857 H1247 V129 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 133 H619 V133 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 137 H1896 V461 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1293 H1268 V465 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 125 H605 V449 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 1281 H1247 V453 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 133 H1889 V457 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 461 H1896 V461 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 869 H1268 V465 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 446 h25 v40 h-25" fill="none" stroke="#8293a6" stroke-width="1.4"/><rect x="35" y="102" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="125" font-size="15" font-weight="bold" fill="#fff">pieces</text><text x="47" y="158" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="178" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="198" font-size="12" fill="#20374c">reference</text><text x="348.5" y="198" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="47" y="218" font-size="12" fill="#20374c">designation</text><text x="348.5" y="218" font-size="11" fill="#536a82">VARCHAR(180)</text><text x="47" y="238" font-size="12" fill="#20374c">seuil_minimal</text><text x="348.5" y="238" font-size="11" fill="#536a82">INT U</text><text x="47" y="258" font-size="12" fill="#20374c">stock_physique</text><text x="348.5" y="258" font-size="11" fill="#536a82">INT U</text><text x="47" y="278" font-size="12" fill="#20374c">cump</text><text x="348.5" y="278" font-size="11" fill="#536a82">DECIMAL(19,6)</text><text x="47" y="298" font-size="12" fill="#20374c">stock_reserve</text><text x="348.5" y="298" font-size="11" fill="#536a82">INT U</text><text x="47" y="318" font-size="12" fill="#20374c">G stock_disponible</text><text x="348.5" y="318" font-size="11" fill="#536a82">INT U</text><rect x="670" y="102" width="550" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="125" font-size="15" font-weight="bold" fill="#fff">demandes_piece</text><text x="682" y="158" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="178" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="198" font-size="12" fill="#20374c">quantite</text><text x="983.5" y="198" font-size="11" fill="#536a82">INT U</text><text x="682" y="218" font-size="12" fill="#20374c">demandee_le</text><text x="983.5" y="218" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="238" font-size="12" fill="#20374c">motif ?</text><text x="983.5" y="238" font-size="11" fill="#536a82">TEXT</text><text x="682" y="258" font-size="12" fill="#20374c">FK dossier_id</text><text x="983.5" y="258" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="278" font-size="12" fill="#20374c">FK piece_id</text><text x="983.5" y="278" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="298" font-size="12" fill="#20374c">FK demandeur_id</text><text x="983.5" y="298" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="102" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="125" font-size="15" font-weight="bold" fill="#fff">reservations_stock</text><text x="1317" y="158" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="178" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="198" font-size="12" fill="#20374c">quantite_initiale</text><text x="1618.5" y="198" font-size="11" fill="#536a82">INT U</text><text x="1317" y="218" font-size="12" fill="#20374c">creee_le</text><text x="1618.5" y="218" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="238" font-size="12" fill="#20374c">reference_operation</text><text x="1618.5" y="238" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="1317" y="258" font-size="12" fill="#20374c">expire_le</text><text x="1618.5" y="258" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="278" font-size="12" fill="#20374c">FK version_id</text><text x="1618.5" y="278" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="298" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="298" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="318" font-size="12" fill="#20374c">FK piece_id</text><text x="1618.5" y="318" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="426" width="550" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="449" font-size="15" font-weight="bold" fill="#fff">evenements_reservation</text><text x="47" y="482" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="502" font-size="12" fill="#20374c">type</text><text x="348.5" y="502" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="522" font-size="12" fill="#20374c">quantite</text><text x="348.5" y="522" font-size="11" fill="#536a82">INT U</text><text x="47" y="542" font-size="12" fill="#20374c">survenu_le</text><text x="348.5" y="542" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="562" font-size="12" fill="#20374c">origine</text><text x="348.5" y="562" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="582" font-size="12" fill="#20374c">motif ?</text><text x="348.5" y="582" font-size="11" fill="#536a82">TEXT</text><text x="47" y="602" font-size="12" fill="#20374c">FK reservation_id</text><text x="348.5" y="602" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="622" font-size="12" fill="#20374c">FK initiateur_id ?</text><text x="348.5" y="622" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="426" width="550" height="319" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="449" font-size="15" font-weight="bold" fill="#fff">mouvements_stock</text><text x="682" y="482" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="502" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="502" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="522" font-size="12" fill="#20374c">type</text><text x="983.5" y="522" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="542" font-size="12" fill="#20374c">quantite</text><text x="983.5" y="542" font-size="11" fill="#536a82">INT U</text><text x="682" y="562" font-size="12" fill="#20374c">date_mouvement</text><text x="983.5" y="562" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="582" font-size="12" fill="#20374c">cout_unitaire_historique ?</text><text x="983.5" y="582" font-size="11" fill="#536a82">DECIMAL(19,6)</text><text x="682" y="602" font-size="12" fill="#20374c">motif ?</text><text x="983.5" y="602" font-size="11" fill="#536a82">TEXT</text><text x="682" y="622" font-size="12" fill="#20374c">FK piece_id</text><text x="983.5" y="622" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="642" font-size="12" fill="#20374c">FK responsable_id</text><text x="983.5" y="642" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="662" font-size="12" fill="#20374c">FK reservation_id ?</text><text x="983.5" y="662" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="682" font-size="12" fill="#20374c">FK intervention_id ?</text><text x="983.5" y="682" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="702" font-size="12" fill="#20374c">FK dossier_id ?</text><text x="983.5" y="702" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="722" font-size="12" fill="#20374c">FK sortie_origine_id ?</text><text x="983.5" y="722" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="426" width="550" height="259" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="426" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="449" font-size="15" font-weight="bold" fill="#fff">interventions</text><text x="1317" y="482" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="482" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="502" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="502" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="522" font-size="12" fill="#20374c">debut_le ?</text><text x="1618.5" y="522" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="542" font-size="12" fill="#20374c">fin_le ?</text><text x="1618.5" y="542" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="562" font-size="12" fill="#20374c">etat</text><text x="1618.5" y="562" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="582" font-size="12" fill="#20374c">operations_realisees</text><text x="1618.5" y="582" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="602" font-size="12" fill="#20374c">observations ?</text><text x="1618.5" y="602" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="622" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="622" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="642" font-size="12" fill="#20374c">FK version_id</text><text x="1618.5" y="642" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="662" font-size="12" fill="#20374c">FK affectation_id</text><text x="1618.5" y="662" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="830" width="550" height="199" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="830" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="853" font-size="15" font-weight="bold" fill="#fff">tests_techniques</text><text x="47" y="886" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="886" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="906" font-size="12" fill="#20374c">libelle</text><text x="348.5" y="906" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="47" y="926" font-size="12" fill="#20374c">realise_le</text><text x="348.5" y="926" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="946" font-size="12" fill="#20374c">resultat</text><text x="348.5" y="946" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="966" font-size="12" fill="#20374c">observations ?</text><text x="348.5" y="966" font-size="11" fill="#536a82">TEXT</text><text x="47" y="986" font-size="12" fill="#20374c">FK intervention_id</text><text x="348.5" y="986" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1006" font-size="12" fill="#20374c">FK realise_par_id</text><text x="348.5" y="1006" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="830" width="550" height="279" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="830" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="853" font-size="15" font-weight="bold" fill="#fff">dossiers_reparation</text><text x="682" y="886" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="886" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="906" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="906" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="926" font-size="12" fill="#20374c">reference</text><text x="983.5" y="926" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="682" y="946" font-size="12" fill="#20374c">recu_le</text><text x="983.5" y="946" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="966" font-size="12" fill="#20374c">motif_depot</text><text x="983.5" y="966" font-size="11" fill="#536a82">TEXT</text><text x="682" y="986" font-size="12" fill="#20374c">avancement</text><text x="983.5" y="986" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="1006" font-size="12" fill="#20374c">resultat</text><text x="983.5" y="1006" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="1026" font-size="12" fill="#20374c">fin_sans_travaux_le ?</text><text x="983.5" y="1026" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="1046" font-size="12" fill="#20374c">G appareil_actif_id ?</text><text x="983.5" y="1046" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1066" font-size="12" fill="#20374c">FK appareil_id</text><text x="983.5" y="1066" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1086" font-size="12" fill="#20374c">FK receptionne_par_id</text><text x="983.5" y="1086" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="830" width="550" height="339" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="830" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="853" font-size="15" font-weight="bold" fill="#fff">versions_devis</text><text x="1317" y="886" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="886" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="906" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="906" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="926" font-size="12" fill="#20374c">numero</text><text x="1618.5" y="926" font-size="11" fill="#536a82">INT U</text><text x="1317" y="946" font-size="12" fill="#20374c">creee_le</text><text x="1618.5" y="946" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="966" font-size="12" fill="#20374c">soumise_le ?</text><text x="1618.5" y="966" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="986" font-size="12" fill="#20374c">expire_le ?</text><text x="1618.5" y="986" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="1006" font-size="12" fill="#20374c">remplacee_le ?</text><text x="1618.5" y="1006" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="1026" font-size="12" fill="#20374c">montant_diagnostic</text><text x="1618.5" y="1026" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="1317" y="1046" font-size="12" fill="#20374c">remise</text><text x="1618.5" y="1046" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="1317" y="1066" font-size="12" fill="#20374c">G devis_en_vigueur_id ?</text><text x="1618.5" y="1066" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="1086" font-size="12" fill="#20374c">FK devis_id</text><text x="1618.5" y="1086" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="1106" font-size="12" fill="#20374c">FK dossier_id</text><text x="1618.5" y="1106" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="1126" font-size="12" fill="#20374c">FK createur_id</text><text x="1618.5" y="1126" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="1146" font-size="12" fill="#20374c">FK gerant_remise_id ?</text><text x="1618.5" y="1146" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="1254" width="550" height="159" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="1254" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="1277" font-size="15" font-weight="bold" fill="#fff">affectations_technicien</text><text x="47" y="1310" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="1310" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1330" font-size="12" fill="#20374c">affecte_le</text><text x="348.5" y="1330" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1350" font-size="12" fill="#20374c">FK dossier_id</text><text x="348.5" y="1350" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1370" font-size="12" fill="#20374c">FK technicien_id</text><text x="348.5" y="1370" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1390" font-size="12" fill="#20374c">FK auteur_id</text><text x="348.5" y="1390" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="1254" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="1254" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="1277" font-size="15" font-weight="bold" fill="#fff">utilisateurs</text><text x="682" y="1310" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="1310" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1330" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="1330" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="1350" font-size="12" fill="#20374c">email</text><text x="983.5" y="1350" font-size="11" fill="#536a82">VARCHAR(254)</text><text x="682" y="1370" font-size="12" fill="#20374c">mot_de_passe_hash</text><text x="983.5" y="1370" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="682" y="1390" font-size="12" fill="#20374c">nom</text><text x="983.5" y="1390" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="682" y="1410" font-size="12" fill="#20374c">prenom</text><text x="983.5" y="1410" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="682" y="1430" font-size="12" fill="#20374c">actif</text><text x="983.5" y="1430" font-size="11" fill="#536a82">TINYINT U</text><text x="682" y="1450" font-size="12" fill="#20374c">role</text><text x="983.5" y="1450" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="1470" font-size="12" fill="#20374c">email_verifie_le ?</text><text x="983.5" y="1470" font-size="11" fill="#536a82">DATETIME(6)</text><text x="35" y="1586" font-size="20" font-weight="bold" fill="#17314b">Registre des relations — 26 liens représentés</text><text x="35" y="1610" font-size="13" fill="#536a82">Enfant → parent · cardinalité parent → enfant ; la liste explicite les traits et références.</text><text x="35" y="1636" font-size="12" fill="#20374c">AS-05  dossiers_reparation.receptionne_par_id → utilisateurs  [0..N]</text><text x="35" y="1659" font-size="12" fill="#20374c">AS-06  affectations_technicien.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="1682" font-size="12" fill="#20374c">AS-07  affectations_technicien.technicien_id → utilisateurs  [0..N]</text><text x="35" y="1705" font-size="12" fill="#20374c">AS-08  affectations_technicien.auteur_id → utilisateurs  [0..N]</text><text x="35" y="1728" font-size="12" fill="#20374c">Support  versions_devis.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1751" font-size="12" fill="#20374c">AS-28  versions_devis.createur_id → utilisateurs  [0..N]</text><text x="35" y="1774" font-size="12" fill="#20374c">AS-29  versions_devis.gerant_remise_id → utilisateurs  [0..N]</text><text x="35" y="1797" font-size="12" fill="#20374c">AS-34  interventions.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1820" font-size="12" fill="#20374c">AS-35  interventions.version_id → versions_devis  [0..N]</text><text x="35" y="1843" font-size="12" fill="#20374c">AS-36  interventions.affectation_id → affectations_technicien  [0..N]</text><text x="35" y="1866" font-size="12" fill="#20374c">AS-37  tests_techniques.intervention_id → interventions  [0..N]</text><text x="35" y="1889" font-size="12" fill="#20374c">AS-38  tests_techniques.realise_par_id → utilisateurs  [0..N]</text><text x="35" y="1912" font-size="12" fill="#20374c">AS-39  demandes_piece.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1935" font-size="12" fill="#20374c">AS-40  demandes_piece.piece_id → pieces  [0..N]</text><text x="35" y="1958" font-size="12" fill="#20374c">AS-41  demandes_piece.demandeur_id → utilisateurs  [0..N]</text><text x="35" y="1981" font-size="12" fill="#20374c">AS-42  reservations_stock.version_id → versions_devis  [0..N]</text><text x="35" y="2004" font-size="12" fill="#20374c">AS-43  reservations_stock.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2027" font-size="12" fill="#20374c">AS-44  reservations_stock.piece_id → pieces  [0..N]</text><text x="35" y="2050" font-size="12" fill="#20374c">AS-45  evenements_reservation.reservation_id → reservations_stock  [1..N (minimum par workflow)]</text><text x="35" y="2073" font-size="12" fill="#20374c">AS-46  evenements_reservation.initiateur_id → utilisateurs  [0..N]</text><text x="35" y="2096" font-size="12" fill="#20374c">AS-47  mouvements_stock.piece_id → pieces  [0..N]</text><text x="35" y="2119" font-size="12" fill="#20374c">AS-48  mouvements_stock.responsable_id → utilisateurs  [0..N]</text><text x="35" y="2142" font-size="12" fill="#20374c">AS-49  mouvements_stock.reservation_id → reservations_stock  [0..N]</text><text x="35" y="2165" font-size="12" fill="#20374c">AS-50  mouvements_stock.intervention_id → interventions  [0..N]</text><text x="35" y="2188" font-size="12" fill="#20374c">AS-51  mouvements_stock.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="2211" font-size="12" fill="#20374c">AS-52  mouvements_stock.sortie_origine_id → mouvements_stock  [0..N]</text></g></svg>
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-04.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-04.puml)

```plantuml
@startuml
hide methods
skinparam shadowing false
left to right direction
title DR-04 — Finance (v0.15)
entity "frais_reels" as frais_reels {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *nature : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *libelle : VARCHAR(255)
  *montant : DECIMAL(15,2)
  *engage_le : DATETIME(6)
  *justificatif : TEXT
  *preuve_autorisation : TEXT
   quantite_imputee : INT UNSIGNED
  *dossier_id : BIGINT UNSIGNED [FK]
  *version_id : BIGINT UNSIGNED [FK]
   sortie_id : BIGINT UNSIGNED [FK]
  *saisi_par_id : BIGINT UNSIGNED [FK]
}
entity "situations_financieres" as situations_financieres {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *montant_final : DECIMAL(15,2)
  *finalise_le : DATETIME(6)
  *base_calcul : TEXT
  *dossier_id : BIGINT UNSIGNED [FK]
   version_base_id : BIGINT UNSIGNED [FK]
  *finalise_par_id : BIGINT UNSIGNED [FK]
}
entity "paiements" as paiements {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *montant : DECIMAL(15,2)
  *encaisse_le : DATETIME(6)
  *mode : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *reference_recu : VARCHAR(64)
   invalide_le : DATETIME(6)
   situation_valide_id : BIGINT UNSIGNED [G]
  *situation_id : BIGINT UNSIGNED [FK]
  *encaisse_par_id : BIGINT UNSIGNED [FK]
}
entity "corrections_paiement" as corrections_paiement {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *type : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *montant : DECIMAL(15,2)
  *motif : TEXT
  *decision_dette : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *corrige_le : DATETIME(6)
  *paiement_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "rectifications_montant" as rectifications_montant {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *ancien_montant : DECIMAL(15,2)
  *nouveau_montant : DECIMAL(15,2)
  *rectifie_le : DATETIME(6)
  *motif : TEXT
  *justificatifs : TEXT
  *reference_base_calcul : TEXT
  *base_calcul_avant : TEXT
  *situation_id : BIGINT UNSIGNED [FK]
  *auteur_id : BIGINT UNSIGNED [FK]
}
entity "dossiers_reparation" as dossiers_reparation {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *reference : VARCHAR(64)
  *recu_le : DATETIME(6)
  *motif_depot : TEXT
  *avancement : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *resultat : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   fin_sans_travaux_le : DATETIME(6)
   appareil_actif_id : BIGINT UNSIGNED [G]
  *appareil_id : BIGINT UNSIGNED [FK]
  *receptionne_par_id : BIGINT UNSIGNED [FK]
}
entity "versions_devis" as versions_devis {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *numero : INT UNSIGNED
  *creee_le : DATETIME(6)
   soumise_le : DATETIME(6)
   expire_le : DATETIME(6)
   remplacee_le : DATETIME(6)
  *montant_diagnostic : DECIMAL(15,2)
  *remise : DECIMAL(15,2)
   devis_en_vigueur_id : BIGINT UNSIGNED [G]
  *devis_id : BIGINT UNSIGNED [FK]
  *dossier_id : BIGINT UNSIGNED [FK]
  *createur_id : BIGINT UNSIGNED [FK]
   gerant_remise_id : BIGINT UNSIGNED [FK]
}
entity "mouvements_stock" as mouvements_stock {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *type : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
  *quantite : INT UNSIGNED
  *date_mouvement : DATETIME(6)
   cout_unitaire_historique : DECIMAL(19,6)
   motif : TEXT
  *piece_id : BIGINT UNSIGNED [FK]
  *responsable_id : BIGINT UNSIGNED [FK]
   reservation_id : BIGINT UNSIGNED [FK]
   intervention_id : BIGINT UNSIGNED [FK]
   dossier_id : BIGINT UNSIGNED [FK]
   sortie_origine_id : BIGINT UNSIGNED [FK]
}
entity "utilisateurs" as utilisateurs {
  *id : BIGINT UNSIGNED [PK]
  *public_id : CHAR(26) CHARACTER SET ascii COLLATE ascii_bin
  *email : VARCHAR(254)
  *mot_de_passe_hash : VARCHAR(255)
  *nom : VARCHAR(120)
  *prenom : VARCHAR(120)
  *actif : TINYINT UNSIGNED
  *role : VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin
   email_verifie_le : DATETIME(6)
}
utilisateurs ||--o{ dossiers_reparation : AS-05 / receptionne_par_id
dossiers_reparation ||--o{ versions_devis : technique / dossier_id
utilisateurs ||--o{ versions_devis : AS-28 / createur_id
utilisateurs |o--o{ versions_devis : AS-29 / gerant_remise_id
utilisateurs ||--o{ mouvements_stock : AS-48 / responsable_id
dossiers_reparation |o--o{ mouvements_stock : AS-51 / dossier_id
mouvements_stock |o--o{ mouvements_stock : AS-52 / sortie_origine_id
dossiers_reparation ||--o{ frais_reels : AS-53 / dossier_id
versions_devis ||--o{ frais_reels : AS-54 / version_id
mouvements_stock |o--o{ frais_reels : AS-55 / sortie_id
utilisateurs ||--o{ frais_reels : AS-56 / saisi_par_id
dossiers_reparation ||--o| situations_financieres : AS-57 / dossier_id
versions_devis |o--o| situations_financieres : AS-58 / version_base_id
utilisateurs ||--o{ situations_financieres : technique / finalise_par_id
situations_financieres ||--o{ paiements : AS-59 / situation_id
utilisateurs ||--o{ paiements : AS-60 / encaisse_par_id
paiements ||--o| corrections_paiement : AS-61 / paiement_id
utilisateurs ||--o{ corrections_paiement : AS-62 / auteur_id
situations_financieres ||--o{ rectifications_montant : AS-63 / situation_id
utilisateurs ||--o{ rectifications_montant : AS-64 / auteur_id
legend bottom
  PK = primaire, FK = étrangère, G = générée ; * = NOT NULL
  DECIMAL(15,2) / DECIMAL(19,6) : tailles validées D38-A
  DATETIME(6) UTC, horloge serveur
  AS-27 et D32 : liens logiques, pas de FK
endlegend
@enduml
```


---

## Original file: `docs/04-architecture/database-design/diagrams/DR-04.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/database-design/diagrams/DR-04.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1890" height="1839" viewBox="0 0 1890 1839" role="img"><title>DR-04 — Finance</title><desc>Relations et colonnes issues du dictionnaire v0.15. Les liens logiques sont pointillés.</desc><rect width="100%" height="100%" fill="#ffffff"/><g font-family="Arial, sans-serif"><text x="35" y="38" font-size="26" font-weight="bold" fill="#17314b">DR-04 — Finance</text><text x="35" y="65" font-size="14" fill="#536a82">v0.15 · PK / FK / G · DATETIME(6) UTC · DECIMAL validés D38-A · traits pointillés : liens logiques</text><path d="M1855 893 H1875 V529 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 533 H1882 V897 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 901 H1889 V901 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 905 H1896 V905 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 909 H1903 V909 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 529 H1875 V893 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 890 h25 v40 h-25" fill="none" stroke="#8293a6" stroke-width="1.4"/><path d="M1855 537 H1889 V133 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 905 H626 V137 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 909 H1268 V141 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 893 H1875 V125 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 533 H1882 V129 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M585 901 H619 V133 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 905 H1896 V137 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 141 H1268 V141 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 893 H1875 V125 H1305" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 129 H1882 V533 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 901 H1889 V537 H35" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1220 137 H1261 V541 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><path d="M1855 909 H1903 V545 H670" fill="none" stroke="#9aabba" stroke-width="1.15"  opacity=".67"/><rect x="35" y="102" width="550" height="319" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="125" font-size="15" font-weight="bold" fill="#fff">frais_reels</text><text x="47" y="158" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="178" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="198" font-size="12" fill="#20374c">nature</text><text x="348.5" y="198" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="218" font-size="12" fill="#20374c">libelle</text><text x="348.5" y="218" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="47" y="238" font-size="12" fill="#20374c">montant</text><text x="348.5" y="238" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="258" font-size="12" fill="#20374c">engage_le</text><text x="348.5" y="258" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="278" font-size="12" fill="#20374c">justificatif</text><text x="348.5" y="278" font-size="11" fill="#536a82">TEXT</text><text x="47" y="298" font-size="12" fill="#20374c">preuve_autorisation</text><text x="348.5" y="298" font-size="11" fill="#536a82">TEXT</text><text x="47" y="318" font-size="12" fill="#20374c">quantite_imputee ?</text><text x="348.5" y="318" font-size="11" fill="#536a82">INT U</text><text x="47" y="338" font-size="12" fill="#20374c">FK dossier_id</text><text x="348.5" y="338" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="358" font-size="12" fill="#20374c">FK version_id</text><text x="348.5" y="358" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="378" font-size="12" fill="#20374c">FK sortie_id ?</text><text x="348.5" y="378" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="398" font-size="12" fill="#20374c">FK saisi_par_id</text><text x="348.5" y="398" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="102" width="550" height="219" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="125" font-size="15" font-weight="bold" fill="#fff">situations_financieres</text><text x="682" y="158" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="178" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="198" font-size="12" fill="#20374c">montant_final</text><text x="983.5" y="198" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="682" y="218" font-size="12" fill="#20374c">finalise_le</text><text x="983.5" y="218" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="238" font-size="12" fill="#20374c">base_calcul</text><text x="983.5" y="238" font-size="11" fill="#536a82">TEXT</text><text x="682" y="258" font-size="12" fill="#20374c">FK dossier_id</text><text x="983.5" y="258" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="278" font-size="12" fill="#20374c">FK version_base_id ?</text><text x="983.5" y="278" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="298" font-size="12" fill="#20374c">FK finalise_par_id</text><text x="983.5" y="298" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="102" width="550" height="259" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="102" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="125" font-size="15" font-weight="bold" fill="#fff">paiements</text><text x="1317" y="158" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="158" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="178" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="178" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="198" font-size="12" fill="#20374c">montant</text><text x="1618.5" y="198" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="1317" y="218" font-size="12" fill="#20374c">encaisse_le</text><text x="1618.5" y="218" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="238" font-size="12" fill="#20374c">mode</text><text x="1618.5" y="238" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="258" font-size="12" fill="#20374c">reference_recu</text><text x="1618.5" y="258" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="1317" y="278" font-size="12" fill="#20374c">invalide_le ?</text><text x="1618.5" y="278" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="298" font-size="12" fill="#20374c">G situation_valide_id ?</text><text x="1618.5" y="298" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="318" font-size="12" fill="#20374c">FK situation_id</text><text x="1618.5" y="318" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="338" font-size="12" fill="#20374c">FK encaisse_par_id</text><text x="1618.5" y="338" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="506" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="506" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="529" font-size="15" font-weight="bold" fill="#fff">corrections_paiement</text><text x="47" y="562" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="562" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="582" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="582" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="602" font-size="12" fill="#20374c">type</text><text x="348.5" y="602" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="622" font-size="12" fill="#20374c">montant</text><text x="348.5" y="622" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="642" font-size="12" fill="#20374c">motif</text><text x="348.5" y="642" font-size="11" fill="#536a82">TEXT</text><text x="47" y="662" font-size="12" fill="#20374c">decision_dette</text><text x="348.5" y="662" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="47" y="682" font-size="12" fill="#20374c">corrige_le</text><text x="348.5" y="682" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="702" font-size="12" fill="#20374c">FK paiement_id</text><text x="348.5" y="702" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="722" font-size="12" fill="#20374c">FK auteur_id</text><text x="348.5" y="722" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="506" width="550" height="279" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="506" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="529" font-size="15" font-weight="bold" fill="#fff">rectifications_montant</text><text x="682" y="562" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="562" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="582" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="582" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="602" font-size="12" fill="#20374c">ancien_montant</text><text x="983.5" y="602" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="682" y="622" font-size="12" fill="#20374c">nouveau_montant</text><text x="983.5" y="622" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="682" y="642" font-size="12" fill="#20374c">rectifie_le</text><text x="983.5" y="642" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="662" font-size="12" fill="#20374c">motif</text><text x="983.5" y="662" font-size="11" fill="#536a82">TEXT</text><text x="682" y="682" font-size="12" fill="#20374c">justificatifs</text><text x="983.5" y="682" font-size="11" fill="#536a82">TEXT</text><text x="682" y="702" font-size="12" fill="#20374c">reference_base_calcul</text><text x="983.5" y="702" font-size="11" fill="#536a82">TEXT</text><text x="682" y="722" font-size="12" fill="#20374c">base_calcul_avant</text><text x="983.5" y="722" font-size="11" fill="#536a82">TEXT</text><text x="682" y="742" font-size="12" fill="#20374c">FK situation_id</text><text x="983.5" y="742" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="762" font-size="12" fill="#20374c">FK auteur_id</text><text x="983.5" y="762" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="506" width="550" height="279" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="506" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="529" font-size="15" font-weight="bold" fill="#fff">dossiers_reparation</text><text x="1317" y="562" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="562" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="582" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="582" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="602" font-size="12" fill="#20374c">reference</text><text x="1618.5" y="602" font-size="11" fill="#536a82">VARCHAR(64)</text><text x="1317" y="622" font-size="12" fill="#20374c">recu_le</text><text x="1618.5" y="622" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="642" font-size="12" fill="#20374c">motif_depot</text><text x="1618.5" y="642" font-size="11" fill="#536a82">TEXT</text><text x="1317" y="662" font-size="12" fill="#20374c">avancement</text><text x="1618.5" y="662" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="682" font-size="12" fill="#20374c">resultat</text><text x="1618.5" y="682" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="702" font-size="12" fill="#20374c">fin_sans_travaux_le ?</text><text x="1618.5" y="702" font-size="11" fill="#536a82">DATETIME(6)</text><text x="1317" y="722" font-size="12" fill="#20374c">G appareil_actif_id ?</text><text x="1618.5" y="722" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="742" font-size="12" fill="#20374c">FK appareil_id</text><text x="1618.5" y="742" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="762" font-size="12" fill="#20374c">FK receptionne_par_id</text><text x="1618.5" y="762" font-size="11" fill="#536a82">BIGINT U</text><rect x="35" y="870" width="550" height="339" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="35" y="870" width="550" height="36" rx="5" fill="#254863"/><text x="47" y="893" font-size="15" font-weight="bold" fill="#fff">versions_devis</text><text x="47" y="926" font-size="12" fill="#20374c">PK id</text><text x="348.5" y="926" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="946" font-size="12" fill="#20374c">public_id</text><text x="348.5" y="946" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="47" y="966" font-size="12" fill="#20374c">numero</text><text x="348.5" y="966" font-size="11" fill="#536a82">INT U</text><text x="47" y="986" font-size="12" fill="#20374c">creee_le</text><text x="348.5" y="986" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1006" font-size="12" fill="#20374c">soumise_le ?</text><text x="348.5" y="1006" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1026" font-size="12" fill="#20374c">expire_le ?</text><text x="348.5" y="1026" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1046" font-size="12" fill="#20374c">remplacee_le ?</text><text x="348.5" y="1046" font-size="11" fill="#536a82">DATETIME(6)</text><text x="47" y="1066" font-size="12" fill="#20374c">montant_diagnostic</text><text x="348.5" y="1066" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="1086" font-size="12" fill="#20374c">remise</text><text x="348.5" y="1086" font-size="11" fill="#536a82">DECIMAL(15,2)</text><text x="47" y="1106" font-size="12" fill="#20374c">G devis_en_vigueur_id ?</text><text x="348.5" y="1106" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1126" font-size="12" fill="#20374c">FK devis_id</text><text x="348.5" y="1126" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1146" font-size="12" fill="#20374c">FK dossier_id</text><text x="348.5" y="1146" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1166" font-size="12" fill="#20374c">FK createur_id</text><text x="348.5" y="1166" font-size="11" fill="#536a82">BIGINT U</text><text x="47" y="1186" font-size="12" fill="#20374c">FK gerant_remise_id ?</text><text x="348.5" y="1186" font-size="11" fill="#536a82">BIGINT U</text><rect x="670" y="870" width="550" height="319" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="670" y="870" width="550" height="36" rx="5" fill="#254863"/><text x="682" y="893" font-size="15" font-weight="bold" fill="#fff">mouvements_stock</text><text x="682" y="926" font-size="12" fill="#20374c">PK id</text><text x="983.5" y="926" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="946" font-size="12" fill="#20374c">public_id</text><text x="983.5" y="946" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="682" y="966" font-size="12" fill="#20374c">type</text><text x="983.5" y="966" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="682" y="986" font-size="12" fill="#20374c">quantite</text><text x="983.5" y="986" font-size="11" fill="#536a82">INT U</text><text x="682" y="1006" font-size="12" fill="#20374c">date_mouvement</text><text x="983.5" y="1006" font-size="11" fill="#536a82">DATETIME(6)</text><text x="682" y="1026" font-size="12" fill="#20374c">cout_unitaire_historique ?</text><text x="983.5" y="1026" font-size="11" fill="#536a82">DECIMAL(19,6)</text><text x="682" y="1046" font-size="12" fill="#20374c">motif ?</text><text x="983.5" y="1046" font-size="11" fill="#536a82">TEXT</text><text x="682" y="1066" font-size="12" fill="#20374c">FK piece_id</text><text x="983.5" y="1066" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1086" font-size="12" fill="#20374c">FK responsable_id</text><text x="983.5" y="1086" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1106" font-size="12" fill="#20374c">FK reservation_id ?</text><text x="983.5" y="1106" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1126" font-size="12" fill="#20374c">FK intervention_id ?</text><text x="983.5" y="1126" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1146" font-size="12" fill="#20374c">FK dossier_id ?</text><text x="983.5" y="1146" font-size="11" fill="#536a82">BIGINT U</text><text x="682" y="1166" font-size="12" fill="#20374c">FK sortie_origine_id ?</text><text x="983.5" y="1166" font-size="11" fill="#536a82">BIGINT U</text><rect x="1305" y="870" width="550" height="239" rx="5" fill="#fff" stroke="#506d87" stroke-width="1.4"/><rect x="1305" y="870" width="550" height="36" rx="5" fill="#254863"/><text x="1317" y="893" font-size="15" font-weight="bold" fill="#fff">utilisateurs</text><text x="1317" y="926" font-size="12" fill="#20374c">PK id</text><text x="1618.5" y="926" font-size="11" fill="#536a82">BIGINT U</text><text x="1317" y="946" font-size="12" fill="#20374c">public_id</text><text x="1618.5" y="946" font-size="11" fill="#536a82">CHAR(26) ascii_bin</text><text x="1317" y="966" font-size="12" fill="#20374c">email</text><text x="1618.5" y="966" font-size="11" fill="#536a82">VARCHAR(254)</text><text x="1317" y="986" font-size="12" fill="#20374c">mot_de_passe_hash</text><text x="1618.5" y="986" font-size="11" fill="#536a82">VARCHAR(255)</text><text x="1317" y="1006" font-size="12" fill="#20374c">nom</text><text x="1618.5" y="1006" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="1317" y="1026" font-size="12" fill="#20374c">prenom</text><text x="1618.5" y="1026" font-size="11" fill="#536a82">VARCHAR(120)</text><text x="1317" y="1046" font-size="12" fill="#20374c">actif</text><text x="1618.5" y="1046" font-size="11" fill="#536a82">TINYINT U</text><text x="1317" y="1066" font-size="12" fill="#20374c">role</text><text x="1618.5" y="1066" font-size="11" fill="#536a82">VARCHAR(32) ascii_bin</text><text x="1317" y="1086" font-size="12" fill="#20374c">email_verifie_le ?</text><text x="1618.5" y="1086" font-size="11" fill="#536a82">DATETIME(6)</text><text x="35" y="1302" font-size="20" font-weight="bold" fill="#17314b">Registre des relations — 20 liens représentés</text><text x="35" y="1326" font-size="13" fill="#536a82">Enfant → parent · cardinalité parent → enfant ; la liste explicite les traits et références.</text><text x="35" y="1352" font-size="12" fill="#20374c">AS-05  dossiers_reparation.receptionne_par_id → utilisateurs  [0..N]</text><text x="35" y="1375" font-size="12" fill="#20374c">Support  versions_devis.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1398" font-size="12" fill="#20374c">AS-28  versions_devis.createur_id → utilisateurs  [0..N]</text><text x="35" y="1421" font-size="12" fill="#20374c">AS-29  versions_devis.gerant_remise_id → utilisateurs  [0..N]</text><text x="35" y="1444" font-size="12" fill="#20374c">AS-48  mouvements_stock.responsable_id → utilisateurs  [0..N]</text><text x="35" y="1467" font-size="12" fill="#20374c">AS-51  mouvements_stock.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1490" font-size="12" fill="#20374c">AS-52  mouvements_stock.sortie_origine_id → mouvements_stock  [0..N]</text><text x="35" y="1513" font-size="12" fill="#20374c">AS-53  frais_reels.dossier_id → dossiers_reparation  [0..N]</text><text x="35" y="1536" font-size="12" fill="#20374c">AS-54  frais_reels.version_id → versions_devis  [0..N]</text><text x="35" y="1559" font-size="12" fill="#20374c">AS-55  frais_reels.sortie_id → mouvements_stock  [0..N]</text><text x="35" y="1582" font-size="12" fill="#20374c">AS-56  frais_reels.saisi_par_id → utilisateurs  [0..N]</text><text x="35" y="1605" font-size="12" fill="#20374c">AS-57  situations_financieres.dossier_id → dossiers_reparation  [0..1]</text><text x="35" y="1628" font-size="12" fill="#20374c">AS-58  situations_financieres.version_base_id → versions_devis  [0..1]</text><text x="35" y="1651" font-size="12" fill="#20374c">Support  situations_financieres.finalise_par_id → utilisateurs  [0..N]</text><text x="35" y="1674" font-size="12" fill="#20374c">AS-59  paiements.situation_id → situations_financieres  [0..N]</text><text x="35" y="1697" font-size="12" fill="#20374c">AS-60  paiements.encaisse_par_id → utilisateurs  [0..N]</text><text x="35" y="1720" font-size="12" fill="#20374c">AS-61  corrections_paiement.paiement_id → paiements  [0..1]</text><text x="35" y="1743" font-size="12" fill="#20374c">AS-62  corrections_paiement.auteur_id → utilisateurs  [0..N]</text><text x="35" y="1766" font-size="12" fill="#20374c">AS-63  rectifications_montant.situation_id → situations_financieres  [0..N]</text><text x="35" y="1789" font-size="12" fill="#20374c">AS-64  rectifications_montant.auteur_id → utilisateurs  [0..N]</text></g></svg>
```


---

## Original file: `docs/04-architecture/diagrams/DCMP-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DCMP-01.puml)

```plantuml
@startuml
 title DCMP-01 — Composants logiques (v0.13)
skinparam componentStyle uml2
actor "Personnel / Client" as U
component "React SPA\nRouter, UI Bootstrap" as SPA
component "Redux Toolkit\nslices, thunks, selectors" as RED
component "Axios" as HTTP
component "Passerelle Apache\norigine commune" as GW
package "Monolithe Laravel 13" {
 component "Adaptateurs HTTP\nSanctum, Policies, validation" as API
 component "Cas d'utilisation\nOrchestrateurs transactionnels" as APP
 component "Modules métier\ncontrats internes" as MOD
 component "Infrastructure\nEloquent, mail, queue" as INF
 component "Projections de lecture\nKPI, documents, espace client" as READ
 component "Scheduler" as S
 component "Queue worker" as W
}
database "MySQL 8.4 LTS\nDonnées métier + queue" as DB
cloud "SMTP\nMailpit en dev uniquement" as MAIL
U --> SPA
SPA --> RED
RED --> HTTP
HTTP --> GW : HTTPS / JSON / cookies
GW --> API : API et routes Laravel
GW ..> SPA : distribution assets
API --> APP
API --> READ
APP --> MOD
APP --> INF : transaction partagée
MOD --> INF : persistance interne
READ --> INF : lecture autorisée
INF --> DB : SQL
S --> INF : planifier / déposer jobs
W --> INF : prendre jobs
W --> APP : mêmes cas d'utilisation
W --> MAIL : envoi après commit
INF --> MAIL : envoi direct si retenu
note bottom of MOD
Un déploiement Laravel, une base.
Pas de microservices ni HTTP inter-modules.
end note
@enduml
```


---

## Original file: `docs/04-architecture/diagrams/DCMP-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DCMP-01.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="532pt" height="675pt"
 viewBox="0.00 0.00 532.00 674.77" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 656.77)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-656.77 514,-656.77 514,18 -18,18"/>
<text text-anchor="middle" x="248" y="-623.57" font-family="DejaVu Sans" font-size="14.00">DCMP&#45;01 · Composants logiques</text>
<g id="clust1" class="cluster">
<title>cluster_be</title>
<polygon fill="white" stroke="#a3b4c9" points="8,-64 8,-355 426,-355 426,-64 8,-64"/>
<text text-anchor="middle" x="217" y="-339.8" font-family="DejaVu Sans" font-size="14.00">Monolithe Laravel</text>
</g>
<!-- U -->
<g id="node1" class="node">
<title>U</title>
<ellipse fill="#f2f6fb" stroke="#64748b" cx="173" cy="-597.38" rx="85.62" ry="18.27"/>
<text text-anchor="middle" x="173" y="-594.58" font-family="DejaVu Sans" font-size="11.00">Personnel / Client</text>
</g>
<!-- SPA -->
<g id="node2" class="node">
<title>SPA</title>
<path fill="#f2f6fb" stroke="#64748b" d="M257.5,-543C257.5,-543 88.5,-543 88.5,-543 82.5,-543 76.5,-537 76.5,-531 76.5,-531 76.5,-519 76.5,-519 76.5,-513 82.5,-507 88.5,-507 88.5,-507 257.5,-507 257.5,-507 263.5,-507 269.5,-513 269.5,-519 269.5,-519 269.5,-531 269.5,-531 269.5,-537 263.5,-543 257.5,-543"/>
<text text-anchor="middle" x="173" y="-522.2" font-family="DejaVu Sans" font-size="11.00">React SPA / Router / Bootstrap</text>
</g>
<!-- U&#45;&gt;SPA -->
<g id="edge10" class="edge">
<title>U&#45;&gt;SPA</title>
<path fill="none" stroke="#475569" d="M173,-578.99C173,-571.23 173,-561.91 173,-553.26"/>
<polygon fill="#475569" stroke="#475569" points="176.5,-553.2 173,-543.2 169.5,-553.2 176.5,-553.2"/>
</g>
<!-- RED -->
<g id="node3" class="node">
<title>RED</title>
<path fill="#f2f6fb" stroke="#64748b" d="M230.5,-471C230.5,-471 115.5,-471 115.5,-471 109.5,-471 103.5,-465 103.5,-459 103.5,-459 103.5,-447 103.5,-447 103.5,-441 109.5,-435 115.5,-435 115.5,-435 230.5,-435 230.5,-435 236.5,-435 242.5,-441 242.5,-447 242.5,-447 242.5,-459 242.5,-459 242.5,-465 236.5,-471 230.5,-471"/>
<text text-anchor="middle" x="173" y="-450.2" font-family="DejaVu Sans" font-size="11.00">Redux Toolkit / Axios</text>
</g>
<!-- SPA&#45;&gt;RED -->
<g id="edge11" class="edge">
<title>SPA&#45;&gt;RED</title>
<path fill="none" stroke="#475569" d="M173,-506.7C173,-498.98 173,-489.71 173,-481.11"/>
<polygon fill="#475569" stroke="#475569" points="176.5,-481.1 173,-471.1 169.5,-481.1 176.5,-481.1"/>
</g>
<!-- GW -->
<g id="node4" class="node">
<title>GW</title>
<path fill="#f2f6fb" stroke="#64748b" d="M274,-399C274,-399 72,-399 72,-399 66,-399 60,-393 60,-387 60,-387 60,-375 60,-375 60,-369 66,-363 72,-363 72,-363 274,-363 274,-363 280,-363 286,-369 286,-375 286,-375 286,-387 286,-387 286,-393 280,-399 274,-399"/>
<text text-anchor="middle" x="173" y="-378.2" font-family="DejaVu Sans" font-size="11.00">Passerelle Apache — origine commune</text>
</g>
<!-- RED&#45;&gt;GW -->
<g id="edge12" class="edge">
<title>RED&#45;&gt;GW</title>
<path fill="none" stroke="#475569" d="M173,-434.7C173,-426.98 173,-417.71 173,-409.11"/>
<polygon fill="#475569" stroke="#475569" points="176.5,-409.1 173,-399.1 169.5,-409.1 176.5,-409.1"/>
</g>
<!-- API -->
<g id="node5" class="node">
<title>API</title>
<path fill="#f2f6fb" stroke="#64748b" d="M243,-324C243,-324 103,-324 103,-324 97,-324 91,-318 91,-312 91,-312 91,-300 91,-300 91,-294 97,-288 103,-288 103,-288 243,-288 243,-288 249,-288 255,-294 255,-300 255,-300 255,-312 255,-312 255,-318 249,-324 243,-324"/>
<text text-anchor="middle" x="173" y="-303.2" font-family="DejaVu Sans" font-size="11.00">HTTP / Sanctum / Policies</text>
</g>
<!-- GW&#45;&gt;API -->
<g id="edge13" class="edge">
<title>GW&#45;&gt;API</title>
<path fill="none" stroke="#475569" d="M173,-362.7C173,-354.25 173,-343.87 173,-334.37"/>
<polygon fill="#475569" stroke="#475569" points="176.5,-334.18 173,-324.18 169.5,-334.18 176.5,-334.18"/>
</g>
<!-- APP -->
<g id="node6" class="node">
<title>APP</title>
<path fill="#f2f6fb" stroke="#64748b" d="M379,-252C379,-252 211,-252 211,-252 205,-252 199,-246 199,-240 199,-240 199,-228 199,-228 199,-222 205,-216 211,-216 211,-216 379,-216 379,-216 385,-216 391,-222 391,-228 391,-228 391,-240 391,-240 391,-246 385,-252 379,-252"/>
<text text-anchor="middle" x="295" y="-231.2" font-family="DejaVu Sans" font-size="11.00">Cas d&#39;utilisation / transactions</text>
</g>
<!-- API&#45;&gt;APP -->
<g id="edge1" class="edge">
<title>API&#45;&gt;APP</title>
<path fill="none" stroke="#475569" d="M202.84,-287.88C218.94,-278.64 239,-267.13 256.29,-257.21"/>
<polygon fill="#475569" stroke="#475569" points="258.11,-260.2 265.04,-252.19 254.63,-254.13 258.11,-260.2"/>
</g>
<!-- READ -->
<g id="node8" class="node">
<title>READ</title>
<path fill="#f2f6fb" stroke="#64748b" d="M161.5,-252C161.5,-252 28.5,-252 28.5,-252 22.5,-252 16.5,-246 16.5,-240 16.5,-240 16.5,-228 16.5,-228 16.5,-222 22.5,-216 28.5,-216 28.5,-216 161.5,-216 161.5,-216 167.5,-216 173.5,-222 173.5,-228 173.5,-228 173.5,-240 173.5,-240 173.5,-246 167.5,-252 161.5,-252"/>
<text text-anchor="middle" x="95" y="-231.2" font-family="DejaVu Sans" font-size="11.00">Projections / documents</text>
</g>
<!-- API&#45;&gt;READ -->
<g id="edge2" class="edge">
<title>API&#45;&gt;READ</title>
<path fill="none" stroke="#475569" d="M153.72,-287.7C144.08,-279.05 132.27,-268.45 121.77,-259.03"/>
<polygon fill="#475569" stroke="#475569" points="123.84,-256.18 114.06,-252.1 119.16,-261.39 123.84,-256.18"/>
</g>
<!-- MOD -->
<g id="node7" class="node">
<title>MOD</title>
<path fill="#f2f6fb" stroke="#64748b" d="M379.5,-180C379.5,-180 236.5,-180 236.5,-180 230.5,-180 224.5,-174 224.5,-168 224.5,-168 224.5,-156 224.5,-156 224.5,-150 230.5,-144 236.5,-144 236.5,-144 379.5,-144 379.5,-144 385.5,-144 391.5,-150 391.5,-156 391.5,-156 391.5,-168 391.5,-168 391.5,-174 385.5,-180 379.5,-180"/>
<text text-anchor="middle" x="308" y="-159.2" font-family="DejaVu Sans" font-size="11.00">Modules métier / contrats</text>
</g>
<!-- APP&#45;&gt;MOD -->
<g id="edge3" class="edge">
<title>APP&#45;&gt;MOD</title>
<path fill="none" stroke="#475569" d="M298.21,-215.7C299.65,-207.98 301.37,-198.71 302.96,-190.11"/>
<polygon fill="#475569" stroke="#475569" points="306.44,-190.58 304.82,-180.1 299.56,-189.3 306.44,-190.58"/>
</g>
<!-- INF -->
<g id="node9" class="node">
<title>INF</title>
<path fill="#f2f6fb" stroke="#64748b" d="M343,-108C343,-108 163,-108 163,-108 157,-108 151,-102 151,-96 151,-96 151,-84 151,-84 151,-78 157,-72 163,-72 163,-72 343,-72 343,-72 349,-72 355,-78 355,-84 355,-84 355,-96 355,-96 355,-102 349,-108 343,-108"/>
<text text-anchor="middle" x="253" y="-87.2" font-family="DejaVu Sans" font-size="11.00">Infrastructure / Eloquent / queue</text>
</g>
<!-- APP&#45;&gt;INF -->
<g id="edge4" class="edge">
<title>APP&#45;&gt;INF</title>
<path fill="none" stroke="#475569" d="M251.44,-215.87C236.14,-207.49 220.63,-195.74 212,-180 200.44,-158.91 214.15,-133.98 228.74,-115.87"/>
<polygon fill="#475569" stroke="#475569" points="231.58,-117.95 235.42,-108.07 226.26,-113.39 231.58,-117.95"/>
</g>
<!-- MOD&#45;&gt;INF -->
<g id="edge5" class="edge">
<title>MOD&#45;&gt;INF</title>
<path fill="none" stroke="#475569" d="M294.4,-143.7C287.88,-135.39 279.93,-125.28 272.75,-116.14"/>
<polygon fill="#475569" stroke="#475569" points="275.37,-113.81 266.44,-108.1 269.87,-118.13 275.37,-113.81"/>
</g>
<!-- READ&#45;&gt;INF -->
<g id="edge6" class="edge">
<title>READ&#45;&gt;INF</title>
<path fill="none" stroke="#475569" d="M115.95,-215.85C128.32,-205.6 144.21,-192.24 158,-180 182.21,-158.5 209.08,-133.19 228.04,-115.07"/>
<polygon fill="#475569" stroke="#475569" points="230.6,-117.46 235.4,-108.02 225.76,-112.41 230.6,-117.46"/>
</g>
<!-- DB -->
<g id="node12" class="node">
<title>DB</title>
<path fill="#f2f6fb" stroke="#64748b" d="M306,-32.73C306,-34.53 282.24,-36 253,-36 223.76,-36 200,-34.53 200,-32.73 200,-32.73 200,-3.27 200,-3.27 200,-1.47 223.76,0 253,0 282.24,0 306,-1.47 306,-3.27 306,-3.27 306,-32.73 306,-32.73"/>
<path fill="none" stroke="#64748b" d="M306,-32.73C306,-30.92 282.24,-29.45 253,-29.45 223.76,-29.45 200,-30.92 200,-32.73"/>
<text text-anchor="middle" x="253" y="-15.2" font-family="DejaVu Sans" font-size="11.00">MySQL 8.4 LTS</text>
</g>
<!-- INF&#45;&gt;DB -->
<g id="edge14" class="edge">
<title>INF&#45;&gt;DB</title>
<path fill="none" stroke="#475569" d="M253,-71.7C253,-63.98 253,-54.71 253,-46.11"/>
<polygon fill="#475569" stroke="#475569" points="256.5,-46.1 253,-36.1 249.5,-46.1 256.5,-46.1"/>
</g>
<!-- MAIL -->
<g id="node13" class="node">
<title>MAIL</title>
<path fill="#f2f6fb" stroke="#64748b" d="M484,-36C484,-36 372,-36 372,-36 366,-36 360,-30 360,-24 360,-24 360,-12 360,-12 360,-6 366,0 372,0 372,0 484,0 484,0 490,0 496,-6 496,-12 496,-12 496,-24 496,-24 496,-30 490,-36 484,-36"/>
<text text-anchor="middle" x="428" y="-15.2" font-family="DejaVu Sans" font-size="11.00">SMTP / Mailpit (dev)</text>
</g>
<!-- INF&#45;&gt;MAIL -->
<g id="edge16" class="edge">
<title>INF&#45;&gt;MAIL</title>
<path fill="none" stroke="#475569" d="M295.81,-71.88C319.95,-62.22 350.28,-50.09 375.81,-39.88"/>
<polygon fill="#475569" stroke="#475569" points="377.34,-43.03 385.33,-36.07 374.74,-36.53 377.34,-43.03"/>
</g>
<!-- S -->
<g id="node10" class="node">
<title>S</title>
<path fill="#f2f6fb" stroke="#64748b" d="M133.5,-180C133.5,-180 78.5,-180 78.5,-180 72.5,-180 66.5,-174 66.5,-168 66.5,-168 66.5,-156 66.5,-156 66.5,-150 72.5,-144 78.5,-144 78.5,-144 133.5,-144 133.5,-144 139.5,-144 145.5,-150 145.5,-156 145.5,-156 145.5,-168 145.5,-168 145.5,-174 139.5,-180 133.5,-180"/>
<text text-anchor="middle" x="106" y="-159.2" font-family="DejaVu Sans" font-size="11.00">Scheduler</text>
</g>
<!-- S&#45;&gt;INF -->
<g id="edge7" class="edge">
<title>S&#45;&gt;INF</title>
<path fill="none" stroke="#475569" d="M141.96,-143.88C161.88,-134.39 186.82,-122.51 208.02,-112.42"/>
<polygon fill="#475569" stroke="#475569" points="209.63,-115.53 217.16,-108.07 206.62,-109.21 209.63,-115.53"/>
</g>
<!-- W -->
<g id="node11" class="node">
<title>W</title>
<path fill="#f2f6fb" stroke="#64748b" d="M406,-324C406,-324 366,-324 366,-324 360,-324 354,-318 354,-312 354,-312 354,-300 354,-300 354,-294 360,-288 366,-288 366,-288 406,-288 406,-288 412,-288 418,-294 418,-300 418,-300 418,-312 418,-312 418,-318 412,-324 406,-324"/>
<text text-anchor="middle" x="386" y="-303.2" font-family="DejaVu Sans" font-size="11.00">Worker</text>
</g>
<!-- W&#45;&gt;APP -->
<g id="edge9" class="edge">
<title>W&#45;&gt;APP</title>
<path fill="none" stroke="#475569" d="M363.51,-287.7C352.04,-278.88 337.94,-268.03 325.52,-258.47"/>
<polygon fill="#475569" stroke="#475569" points="327.3,-255.43 317.24,-252.1 323.03,-260.98 327.3,-255.43"/>
</g>
<!-- W&#45;&gt;INF -->
<g id="edge8" class="edge">
<title>W&#45;&gt;INF</title>
<path fill="none" stroke="#475569" d="M394.78,-287.86C409.62,-256.23 435.15,-187.94 404,-144 393.99,-129.88 379.92,-119.5 364.35,-111.87"/>
<polygon fill="#475569" stroke="#475569" points="365.59,-108.58 355.03,-107.68 362.72,-114.97 365.59,-108.58"/>
</g>
<!-- W&#45;&gt;MAIL -->
<g id="edge15" class="edge">
<title>W&#45;&gt;MAIL</title>
<path fill="none" stroke="#475569" d="M400.58,-287.58C407.86,-277.78 415.96,-264.94 420,-252 442.32,-180.43 436.53,-90.45 431.62,-46.17"/>
<polygon fill="#475569" stroke="#475569" points="435.09,-45.7 430.44,-36.18 428.14,-46.52 435.09,-45.7"/>
</g>
</g>
</svg>
```


---

## Original file: `docs/04-architecture/diagrams/DDEP-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DDEP-01.puml)

```plantuml
@startuml
title DDEP-01 — Déploiement développement (v0.13, variante Compose)
node "Poste développeur" as HOST {
 node "Navigateur" as B
 node "Docker Engine / Compose" {
  node "gateway : Apache reverse proxy" as G
  node "frontend : Node 24 / Vite" as F
  node "backend : Apache / PHP 8.5" as A
  node "scheduler : même runtime backend" as S
  node "worker : même runtime backend" as W
  node "db : MySQL 8.4" as D
  node "mailpit : SMTP et UI locale" as M
  artifact "Volume MySQL" as V
  artifact "Stockage applicatif privé partagé" as P
 }
}
B --> G : HTTP 127.0.0.1:8080 (exemple)
G --> F : HTTP :5173 + WebSocket HMR
G --> A : HTTP :80 / routes Laravel
A --> D : SQL :3306
S --> D : queue / données
W --> D : queue / données
A --> M : SMTP :1025
W --> M : SMTP :1025
B --> M : UI 127.0.0.1:8025 seulement
D -- V
A -- P
W -- P
S -- P
note bottom of A
Même code et configuration applicative
pour backend, scheduler et worker.
edge : gateway, frontend, backend
application : backend, db, scheduler, worker, mailpit
Gateway sans accès direct MySQL.
Seuls gateway et UI Mailpit publiés sur loopback.
Version Apache/SAPI, images, ports exacts à confirmer.
end note
@enduml
```


---

## Original file: `docs/04-architecture/diagrams/DDEP-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DDEP-01.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="566pt" height="570.77pt"
 viewBox="0 0 566 570.77" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 433.77)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-433.77 548,-433.77 548,18 -18,18"/>
<text text-anchor="middle" x="265" y="-400.57" font-family="DejaVu Sans" font-size="14.00">DDEP&#45;01 · Développement Compose (v0.13)</text>
<g id="clust1" class="cluster">
<title>cluster_d</title>
<polygon fill="white" stroke="black" points="8,-8 8,-320 473,-320 473,-8 8,-8"/>
<text text-anchor="middle" x="240.5" y="-304.8" font-family="DejaVu Sans" font-size="14.00">Docker Compose</text>
</g>
<!-- B -->
<g id="node1" class="node">
<title>B</title>
<ellipse fill="#f2f6fb" stroke="#64748b" cx="408" cy="-374.38" rx="81.13" ry="18.27"/>
<text text-anchor="middle" x="408" y="-371.58" font-family="DejaVu Sans" font-size="11.00">Navigateur local</text>
</g>
<!-- G -->
<g id="node2" class="node">
<title>G</title>
<path fill="#f2f6fb" stroke="#64748b" d="M358.5,-289C358.5,-289 267.5,-289 267.5,-289 261.5,-289 255.5,-283 255.5,-277 255.5,-277 255.5,-265 255.5,-265 255.5,-259 261.5,-253 267.5,-253 267.5,-253 358.5,-253 358.5,-253 364.5,-253 370.5,-259 370.5,-265 370.5,-265 370.5,-277 370.5,-277 370.5,-283 364.5,-289 358.5,-289"/>
<text text-anchor="middle" x="313" y="-268.2" font-family="DejaVu Sans" font-size="11.00">gateway / Apache</text>
</g>
<!-- B&#45;&gt;G -->
<g id="edge12" class="edge">
<title>B&#45;&gt;G</title>
<path fill="none" stroke="#475569" d="M391.88,-356.19C376.6,-339.87 353.46,-315.18 336.2,-296.76"/>
<polygon fill="#475569" stroke="#475569" points="338.59,-294.19 329.19,-289.28 333.48,-298.97 338.59,-294.19"/>
<text text-anchor="middle" x="407.5" y="-330.8" font-family="DejaVu Sans" font-size="9.00">localhost:8080</text>
</g>
<!-- M -->
<g id="node8" class="node">
<title>M</title>
<path fill="#f2f6fb" stroke="#64748b" d="M452.5,-125C452.5,-125 415.5,-125 415.5,-125 409.5,-125 403.5,-119 403.5,-113 403.5,-113 403.5,-101 403.5,-101 403.5,-95 409.5,-89 415.5,-89 415.5,-89 452.5,-89 452.5,-89 458.5,-89 464.5,-95 464.5,-101 464.5,-101 464.5,-113 464.5,-113 464.5,-119 458.5,-125 452.5,-125"/>
<text text-anchor="middle" x="434" y="-104.2" font-family="DejaVu Sans" font-size="11.00">Mailpit</text>
</g>
<!-- B&#45;&gt;M -->
<g id="edge13" class="edge">
<title>B&#45;&gt;M</title>
<path fill="none" stroke="#475569" stroke-dasharray="5,2" d="M431.06,-356.62C437.02,-351.28 442.91,-344.93 447,-338 477.41,-286.47 471.06,-266.43 478,-207 481.36,-178.17 480.9,-167.28 465,-143 462.81,-139.66 460.32,-136.31 457.72,-133.07"/>
<polygon fill="#475569" stroke="#475569" points="460.3,-130.7 451.15,-125.35 454.97,-135.24 460.3,-130.7"/>
<text text-anchor="middle" x="503" y="-227.8" font-family="DejaVu Sans" font-size="9.00">UI loopback</text>
</g>
<!-- F -->
<g id="node3" class="node">
<title>F</title>
<path fill="#f2f6fb" stroke="#64748b" d="M211,-207C211,-207 131,-207 131,-207 125,-207 119,-201 119,-195 119,-195 119,-183 119,-183 119,-177 125,-171 131,-171 131,-171 211,-171 211,-171 217,-171 223,-177 223,-183 223,-183 223,-195 223,-195 223,-201 217,-207 211,-207"/>
<text text-anchor="middle" x="171" y="-186.2" font-family="DejaVu Sans" font-size="11.00">frontend / Vite</text>
</g>
<!-- G&#45;&gt;F -->
<g id="edge1" class="edge">
<title>G&#45;&gt;F</title>
<path fill="none" stroke="#475569" d="M282.54,-252.84C261.39,-240.92 233.02,-224.94 210.18,-212.07"/>
<polygon fill="#475569" stroke="#475569" points="211.84,-208.99 201.41,-207.13 208.41,-215.09 211.84,-208.99"/>
<text text-anchor="middle" x="276" y="-227.8" font-family="DejaVu Sans" font-size="9.00">HTTP + WS</text>
</g>
<!-- A -->
<g id="node4" class="node">
<title>A</title>
<path fill="#f2f6fb" stroke="#64748b" d="M366,-207C366,-207 260,-207 260,-207 254,-207 248,-201 248,-195 248,-195 248,-183 248,-183 248,-177 254,-171 260,-171 260,-171 366,-171 366,-171 372,-171 378,-177 378,-183 378,-183 378,-195 378,-195 378,-201 372,-207 366,-207"/>
<text text-anchor="middle" x="313" y="-186.2" font-family="DejaVu Sans" font-size="11.00">backend / Apache PHP</text>
</g>
<!-- G&#45;&gt;A -->
<g id="edge2" class="edge">
<title>G&#45;&gt;A</title>
<path fill="none" stroke="#475569" d="M313,-252.64C313,-242.3 313,-228.94 313,-217.22"/>
<polygon fill="#475569" stroke="#475569" points="316.5,-217.05 313,-207.05 309.5,-217.05 316.5,-217.05"/>
<text text-anchor="middle" x="330" y="-227.8" font-family="DejaVu Sans" font-size="9.00">HTTP :80</text>
</g>
<!-- D -->
<g id="node7" class="node">
<title>D</title>
<path fill="#f2f6fb" stroke="#64748b" d="M373.5,-121.73C373.5,-123.53 349.07,-125 319,-125 288.93,-125 264.5,-123.53 264.5,-121.73 264.5,-121.73 264.5,-92.27 264.5,-92.27 264.5,-90.47 288.93,-89 319,-89 349.07,-89 373.5,-90.47 373.5,-92.27 373.5,-92.27 373.5,-121.73 373.5,-121.73"/>
<path fill="none" stroke="#64748b" d="M373.5,-121.73C373.5,-119.92 349.07,-118.45 319,-118.45 288.93,-118.45 264.5,-119.92 264.5,-121.73"/>
<text text-anchor="middle" x="319" y="-104.2" font-family="DejaVu Sans" font-size="11.00">db / MySQL 8.4</text>
</g>
<!-- A&#45;&gt;D -->
<g id="edge3" class="edge">
<title>A&#45;&gt;D</title>
<path fill="none" stroke="#475569" d="M314.3,-170.64C315.08,-160.3 316.08,-146.94 316.96,-135.22"/>
<polygon fill="#475569" stroke="#475569" points="320.46,-135.28 317.72,-125.05 313.48,-134.76 320.46,-135.28"/>
</g>
<!-- A&#45;&gt;M -->
<g id="edge6" class="edge">
<title>A&#45;&gt;M</title>
<path fill="none" stroke="#475569" d="M338.96,-170.84C356.66,-159.13 380.3,-143.5 399.57,-130.76"/>
<polygon fill="#475569" stroke="#475569" points="401.67,-133.57 408.09,-125.13 397.81,-127.73 401.67,-133.57"/>
<text text-anchor="middle" x="392.5" y="-145.8" font-family="DejaVu Sans" font-size="9.00">SMTP</text>
</g>
<!-- P -->
<g id="node10" class="node">
<title>P</title>
<polygon fill="#f2f6fb" stroke="#64748b" points="239.5,-125 236.5,-129 215.5,-129 212.5,-125 86.5,-125 86.5,-89 239.5,-89 239.5,-125"/>
<text text-anchor="middle" x="163" y="-104.2" font-family="DejaVu Sans" font-size="11.00">Stockage privé partagé</text>
</g>
<!-- A&#45;&gt;P -->
<g id="edge9" class="edge">
<title>A&#45;&gt;P</title>
<path fill="none" stroke="#475569" d="M280.82,-170.84C255.51,-157.34 220.42,-138.62 195.13,-125.13"/>
</g>
<!-- S -->
<g id="node5" class="node">
<title>S</title>
<path fill="#f2f6fb" stroke="#64748b" d="M82,-207C82,-207 28,-207 28,-207 22,-207 16,-201 16,-195 16,-195 16,-183 16,-183 16,-177 22,-171 28,-171 28,-171 82,-171 82,-171 88,-171 94,-177 94,-183 94,-183 94,-195 94,-195 94,-201 88,-207 82,-207"/>
<text text-anchor="middle" x="55" y="-186.2" font-family="DejaVu Sans" font-size="11.00">scheduler</text>
</g>
<!-- S&#45;&gt;D -->
<g id="edge4" class="edge">
<title>S&#45;&gt;D</title>
<path fill="none" stroke="#475569" d="M94.22,-174.78C98.19,-173.48 102.17,-172.2 106,-171 155.83,-155.33 212.56,-138.61 254.93,-126.33"/>
<polygon fill="#475569" stroke="#475569" points="255.93,-129.68 264.57,-123.54 253.99,-122.96 255.93,-129.68"/>
</g>
<!-- S&#45;&gt;P -->
<g id="edge10" class="edge">
<title>S&#45;&gt;P</title>
<path fill="none" stroke="#475569" d="M78.17,-170.84C96.39,-157.34 121.66,-138.62 139.87,-125.13"/>
</g>
<!-- W -->
<g id="node6" class="node">
<title>W</title>
<path fill="#f2f6fb" stroke="#64748b" d="M453,-207C453,-207 415,-207 415,-207 409,-207 403,-201 403,-195 403,-195 403,-183 403,-183 403,-177 409,-171 415,-171 415,-171 453,-171 453,-171 459,-171 465,-177 465,-183 465,-183 465,-195 465,-195 465,-201 459,-207 453,-207"/>
<text text-anchor="middle" x="434" y="-186.2" font-family="DejaVu Sans" font-size="11.00">worker</text>
</g>
<!-- W&#45;&gt;D -->
<g id="edge5" class="edge">
<title>W&#45;&gt;D</title>
<path fill="none" stroke="#475569" d="M421.76,-170.59C414.72,-161.5 405.25,-150.7 395,-143 387.91,-137.68 379.88,-132.9 371.77,-128.72"/>
<polygon fill="#475569" stroke="#475569" points="373.13,-125.49 362.61,-124.24 370.06,-131.78 373.13,-125.49"/>
</g>
<!-- W&#45;&gt;M -->
<g id="edge7" class="edge">
<title>W&#45;&gt;M</title>
<path fill="none" stroke="#475569" d="M434,-170.64C434,-160.3 434,-146.94 434,-135.22"/>
<polygon fill="#475569" stroke="#475569" points="437.5,-135.05 434,-125.05 430.5,-135.05 437.5,-135.05"/>
<text text-anchor="middle" x="446.5" y="-145.8" font-family="DejaVu Sans" font-size="9.00">SMTP</text>
</g>
<!-- W&#45;&gt;P -->
<g id="edge11" class="edge">
<title>W&#45;&gt;P</title>
<path fill="none" stroke="#475569" d="M402.67,-175.17C398.77,-173.7 394.81,-172.27 391,-171 338.33,-153.37 277.67,-136.78 232.17,-125.06"/>
</g>
<!-- V -->
<g id="node9" class="node">
<title>V</title>
<polygon fill="#f2f6fb" stroke="#64748b" points="372.5,-52 369.5,-56 348.5,-56 345.5,-52 265.5,-52 265.5,-16 372.5,-16 372.5,-52"/>
<text text-anchor="middle" x="319" y="-31.2" font-family="DejaVu Sans" font-size="11.00">Volume MySQL</text>
</g>
<!-- D&#45;&gt;V -->
<g id="edge8" class="edge">
<title>D&#45;&gt;V</title>
<path fill="none" stroke="#475569" d="M319,-88.81C319,-77.65 319,-63.16 319,-52.03"/>
</g>
</g>
<rect x="15" y="456.77" width="536" height="109" rx="5" fill="#f4f7fb" stroke="#64748b"/><text x="25" y="472.77" font-family="DejaVu Sans" font-size="11" font-weight="bold">AG-08 / AG-09 — v0.13</text><text x="25" y="489.77" font-family="DejaVu Sans" font-size="10">edge : gateway, frontend, backend</text><text x="25" y="505.77" font-family="DejaVu Sans" font-size="10">application : backend, db, scheduler, worker, mailpit</text><text x="25" y="521.77" font-family="DejaVu Sans" font-size="10">Gateway sans accès direct MySQL ; ports internes non publiés.</text><text x="25" y="537.77" font-family="DejaVu Sans" font-size="10">UI Mailpit et gateway : loopback uniquement ; SAPI/images à préciser.</text></svg>
```


---

## Original file: `docs/04-architecture/diagrams/DDEP-02.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DDEP-02.puml)

```plantuml
@startuml
title DDEP-02 — Déploiement cible production (fournisseur ouvert)
node "Navigateur client" as B
node "Hébergement cible (topologie candidate)" {
 node "Passerelle HTTPS / Apache" as G {
  artifact "React dist/\nindex.html + assets" as F
 }
 node "Apache / PHP 8.5 / Laravel API" as A
 node "Scheduler" as S
 node "Queue worker" as W
 database "MySQL 8.4 LTS\nréseau privé" as D
 artifact "Stockage privé persistant" as P
 artifact "Sauvegardes protégées\nstockage séparé à définir" as BK
}
cloud "SMTP production\nfournisseur à définir" as M
B --> G : HTTPS :443 / même origine
G --> A : HTTP privé (variante cible)
A --> D : SQL
S --> D : planification / queue
W --> D : queue / métier
A --> M : SMTP sécurisé
W --> M : SMTP sécurisé
A -- P
S -- P
W -- P
D ..> BK : sauvegarde
P ..> BK : sauvegarde
note bottom of G
Pas de serveur Vite dev, ni Mailpit en production.
Routes API/auth distinctes du fallback SPA.
Fournisseur, TLS, SAPI et topologie exacte ouverts.
end note
@enduml
```


---

## Original file: `docs/04-architecture/diagrams/DDEP-02.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DDEP-02.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="605pt" height="532.54pt"
 viewBox="0 0 604.73 532.54" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 427.54)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-427.54 586.73,-427.54 586.73,18 -18,18"/>
<text text-anchor="middle" x="284.37" y="-394.34" font-family="DejaVu Sans" font-size="14.00">DDEP&#45;02 · Production (hébergeur ouvert)</text>
<g id="clust1" class="cluster">
<title>cluster_p</title>
<polygon fill="white" stroke="black" points="8,-8 8,-313.77 395,-313.77 395,-8 8,-8"/>
<text text-anchor="middle" x="201.5" y="-298.57" font-family="DejaVu Sans" font-size="14.00">Hébergement cible</text>
</g>
<!-- B -->
<g id="node1" class="node">
<title>B</title>
<ellipse fill="#f2f6fb" stroke="#64748b" cx="190" cy="-368.15" rx="60.21" ry="18.27"/>
<text text-anchor="middle" x="190" y="-365.35" font-family="DejaVu Sans" font-size="11.00">Navigateur</text>
</g>
<!-- G -->
<g id="node2" class="node">
<title>G</title>
<path fill="#f2f6fb" stroke="#64748b" d="M246,-282.77C246,-282.77 134,-282.77 134,-282.77 128,-282.77 122,-276.77 122,-270.77 122,-270.77 122,-256.77 122,-256.77 122,-250.77 128,-244.77 134,-244.77 134,-244.77 246,-244.77 246,-244.77 252,-244.77 258,-250.77 258,-256.77 258,-256.77 258,-270.77 258,-270.77 258,-276.77 252,-282.77 246,-282.77"/>
<text text-anchor="middle" x="190" y="-266.97" font-family="DejaVu Sans" font-size="11.00">Apache HTTPS</text>
<text text-anchor="middle" x="190" y="-254.97" font-family="DejaVu Sans" font-size="11.00">React dist/ + assets</text>
</g>
<!-- B&#45;&gt;G -->
<g id="edge10" class="edge">
<title>B&#45;&gt;G</title>
<path fill="none" stroke="#475569" d="M190,-349.32C190,-333.88 190,-311.26 190,-293.3"/>
<polygon fill="#475569" stroke="#475569" points="193.5,-293.09 190,-283.09 186.5,-293.09 193.5,-293.09"/>
<text text-anchor="middle" x="216.5" y="-324.57" font-family="DejaVu Sans" font-size="9.00">HTTPS :443</text>
</g>
<!-- A -->
<g id="node3" class="node">
<title>A</title>
<path fill="#f2f6fb" stroke="#64748b" d="M248,-198.77C248,-198.77 132,-198.77 132,-198.77 126,-198.77 120,-192.77 120,-186.77 120,-186.77 120,-174.77 120,-174.77 120,-168.77 126,-162.77 132,-162.77 132,-162.77 248,-162.77 248,-162.77 254,-162.77 260,-168.77 260,-174.77 260,-174.77 260,-186.77 260,-186.77 260,-192.77 254,-198.77 248,-198.77"/>
<text text-anchor="middle" x="190" y="-177.97" font-family="DejaVu Sans" font-size="11.00">Apache / Laravel PHP</text>
</g>
<!-- G&#45;&gt;A -->
<g id="edge1" class="edge">
<title>G&#45;&gt;A</title>
<path fill="none" stroke="#475569" d="M190,-244.39C190,-233.95 190,-220.69 190,-209.06"/>
<polygon fill="#475569" stroke="#475569" points="193.5,-208.97 190,-198.97 186.5,-208.97 193.5,-208.97"/>
<text text-anchor="middle" x="229" y="-219.57" font-family="DejaVu Sans" font-size="9.00">HTTP privé</text>
</g>
<!-- D -->
<g id="node6" class="node">
<title>D</title>
<path fill="#f2f6fb" stroke="#64748b" d="M285.5,-122.11C285.5,-123.92 259.73,-125.38 228,-125.38 196.27,-125.38 170.5,-123.92 170.5,-122.11 170.5,-122.11 170.5,-92.66 170.5,-92.66 170.5,-90.85 196.27,-89.38 228,-89.38 259.73,-89.38 285.5,-90.85 285.5,-92.66 285.5,-92.66 285.5,-122.11 285.5,-122.11"/>
<path fill="none" stroke="#64748b" d="M285.5,-122.11C285.5,-120.31 259.73,-118.84 228,-118.84 196.27,-118.84 170.5,-120.31 170.5,-122.11"/>
<text text-anchor="middle" x="228" y="-104.58" font-family="DejaVu Sans" font-size="11.00">MySQL 8.4 privé</text>
</g>
<!-- A&#45;&gt;D -->
<g id="edge2" class="edge">
<title>A&#45;&gt;D</title>
<path fill="none" stroke="#475569" d="M199.2,-162.49C203.68,-154.07 209.16,-143.77 214.14,-134.43"/>
<polygon fill="#475569" stroke="#475569" points="217.28,-135.98 218.89,-125.51 211.1,-132.69 217.28,-135.98"/>
</g>
<!-- P -->
<g id="node7" class="node">
<title>P</title>
<polygon fill="#f2f6fb" stroke="#64748b" points="145,-125.38 142,-129.38 121,-129.38 118,-125.38 39,-125.38 39,-89.38 145,-89.38 145,-125.38"/>
<text text-anchor="middle" x="92" y="-104.58" font-family="DejaVu Sans" font-size="11.00">Stockage privé</text>
</g>
<!-- A&#45;&gt;P -->
<g id="edge5" class="edge">
<title>A&#45;&gt;P</title>
<path fill="none" stroke="#475569" d="M166.28,-162.49C150.87,-151.27 130.87,-136.7 115.5,-125.51"/>
</g>
<!-- M -->
<g id="node9" class="node">
<title>M</title>
<ellipse fill="#f2f6fb" stroke="#64748b" cx="486" cy="-107.38" rx="82.96" ry="18.27"/>
<text text-anchor="middle" x="486" y="-104.58" font-family="DejaVu Sans" font-size="11.00">SMTP production</text>
</g>
<!-- A&#45;&gt;M -->
<g id="edge12" class="edge">
<title>A&#45;&gt;M</title>
<path fill="none" stroke="#475569" d="M260.15,-162.85C309.31,-151 374.49,-135.28 422.18,-123.77"/>
<polygon fill="#475569" stroke="#475569" points="423.18,-127.13 432.09,-121.39 421.54,-120.33 423.18,-127.13"/>
</g>
<!-- S -->
<g id="node4" class="node">
<title>S</title>
<path fill="#f2f6fb" stroke="#64748b" d="M82.5,-198.77C82.5,-198.77 27.5,-198.77 27.5,-198.77 21.5,-198.77 15.5,-192.77 15.5,-186.77 15.5,-186.77 15.5,-174.77 15.5,-174.77 15.5,-168.77 21.5,-162.77 27.5,-162.77 27.5,-162.77 82.5,-162.77 82.5,-162.77 88.5,-162.77 94.5,-168.77 94.5,-174.77 94.5,-174.77 94.5,-186.77 94.5,-186.77 94.5,-192.77 88.5,-198.77 82.5,-198.77"/>
<text text-anchor="middle" x="55" y="-177.97" font-family="DejaVu Sans" font-size="11.00">Scheduler</text>
</g>
<!-- S&#45;&gt;D -->
<g id="edge3" class="edge">
<title>S&#45;&gt;D</title>
<path fill="none" stroke="#475569" d="M94.69,-163.39C119.57,-153.13 151.84,-139.81 178.39,-128.85"/>
<polygon fill="#475569" stroke="#475569" points="179.99,-131.98 187.9,-124.93 177.32,-125.51 179.99,-131.98"/>
</g>
<!-- S&#45;&gt;P -->
<g id="edge6" class="edge">
<title>S&#45;&gt;P</title>
<path fill="none" stroke="#475569" d="M63.96,-162.49C69.77,-151.27 77.32,-136.7 83.13,-125.51"/>
</g>
<!-- W -->
<g id="node5" class="node">
<title>W</title>
<path fill="#f2f6fb" stroke="#64748b" d="M375,-198.77C375,-198.77 297,-198.77 297,-198.77 291,-198.77 285,-192.77 285,-186.77 285,-186.77 285,-174.77 285,-174.77 285,-168.77 291,-162.77 297,-162.77 297,-162.77 375,-162.77 375,-162.77 381,-162.77 387,-168.77 387,-174.77 387,-174.77 387,-186.77 387,-186.77 387,-192.77 381,-198.77 375,-198.77"/>
<text text-anchor="middle" x="336" y="-177.97" font-family="DejaVu Sans" font-size="11.00">Queue worker</text>
</g>
<!-- W&#45;&gt;D -->
<g id="edge4" class="edge">
<title>W&#45;&gt;D</title>
<path fill="none" stroke="#475569" d="M310.13,-162.67C295.94,-153.29 278.16,-141.54 262.77,-131.37"/>
<polygon fill="#475569" stroke="#475569" points="264.3,-128.19 254.03,-125.59 260.44,-134.03 264.3,-128.19"/>
</g>
<!-- W&#45;&gt;P -->
<g id="edge7" class="edge">
<title>W&#45;&gt;P</title>
<path fill="none" stroke="#475569" d="M284.85,-164.8C243.9,-152.83 186.67,-136.08 145.19,-123.95"/>
</g>
<!-- W&#45;&gt;M -->
<g id="edge11" class="edge">
<title>W&#45;&gt;M</title>
<path fill="none" stroke="#475569" d="M371.93,-162.67C393.49,-152.41 421.02,-139.31 443.64,-128.55"/>
<polygon fill="#475569" stroke="#475569" points="445.15,-131.7 452.67,-124.24 442.14,-125.38 445.15,-131.7"/>
</g>
<!-- BK -->
<g id="node8" class="node">
<title>BK</title>
<polygon fill="#f2f6fb" stroke="#64748b" points="189.5,-52 186.5,-56 165.5,-56 162.5,-52 34.5,-52 34.5,-16 189.5,-16 189.5,-52"/>
<text text-anchor="middle" x="112" y="-31.2" font-family="DejaVu Sans" font-size="11.00">Sauvegardes protégées</text>
</g>
<!-- D&#45;&gt;BK -->
<g id="edge8" class="edge">
<title>D&#45;&gt;BK</title>
<path fill="none" stroke="#475569" stroke-dasharray="5,2" d="M200.22,-89.29C184.83,-79.82 165.52,-67.93 148.88,-57.7"/>
<polygon fill="#475569" stroke="#475569" points="150.31,-54.47 139.96,-52.21 146.64,-60.43 150.31,-54.47"/>
</g>
<!-- P&#45;&gt;BK -->
<g id="edge9" class="edge">
<title>P&#45;&gt;BK</title>
<path fill="none" stroke="#475569" stroke-dasharray="5,2" d="M96.84,-89.1C99.13,-80.95 101.91,-71.03 104.46,-61.92"/>
<polygon fill="#475569" stroke="#475569" points="107.88,-62.69 107.2,-52.12 101.14,-60.81 107.88,-62.69"/>
</g>
</g>
<rect x="15" y="450.54" width="574.73" height="77" rx="5" fill="#f4f7fb" stroke="#64748b"/><text x="25" y="466.54" font-family="DejaVu Sans" font-size="11" font-weight="bold">AG-08 / AG-09 — v0.13</text><text x="25" y="483.54" font-family="DejaVu Sans" font-size="10">Apache + PHP ; API privée, SPA statique, SMTP réel.</text><text x="25" y="499.54" font-family="DejaVu Sans" font-size="10">Fournisseur, intégration PHP, TLS et topologie exacte à préciser.</text></svg>
```


---

## Original file: `docs/04-architecture/diagrams/DPKG-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DPKG-01.puml)

```plantuml
@startuml
title DPKG-01 — Packages et dépendances (v0.13)
package "frontend/src" {
 package "app" as FAPP
 package "features" as FFEAT
 package "shared" as FSH
 FAPP ..> FFEAT
 FAPP ..> FSH
 FFEAT ..> FSH
}
package "backend/app" {
 package "Http / Jobs / Console" as AD
 package "Application / Workflows" as ORCH
 package "Modules" as MOD {
  package "Identity" as ID
  package "Reception" as REC
  package "Dossiers" as DOS
  package "Diagnostic" as DIA
  package "Quotes" as QUO
  package "Stock" as STO
  package "Interventions" as INT
  package "Finance" as FIN
  package "Settings" as SET
 }
 package "ReadModels / Documents" as READ
 package "Shared / Infrastructure" as INF
 AD ..> ORCH
 AD ..> READ
 ORCH ..> MOD : contrats publics
 ORCH ..> INF : unité de travail
 MOD ..> INF : ports/adaptateurs locaux
 READ ..> MOD : contrats de lecture
 READ ..> INF
}
FFEAT ..> AD : contrat HTTP JSON
note bottom of MOD
Pas de dépendance circulaire entre modules.
Les workflows composent les écritures ;
les modules possèdent leurs données.
end note
@enduml
```


---

## Original file: `docs/04-architecture/diagrams/DPKG-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/DPKG-01.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="533pt" height="580pt"
 viewBox="0.00 0.00 533.00 580.00" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 562)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-562 515,-562 515,18 -18,18"/>
<text text-anchor="middle" x="248.5" y="-528.8" font-family="DejaVu Sans" font-size="14.00">DPKG&#45;01 · Dépendances de packages</text>
<g id="clust1" class="cluster">
<title>cluster_f</title>
<polygon fill="white" stroke="black" points="8,-262 8,-513 121,-513 121,-262 8,-262"/>
<text text-anchor="middle" x="64.5" y="-497.8" font-family="DejaVu Sans" font-size="14.00">Frontend</text>
</g>
<g id="clust2" class="cluster">
<title>cluster_b</title>
<polygon fill="white" stroke="black" points="129,-8 129,-337 489,-337 489,-8 129,-8"/>
<text text-anchor="middle" x="309" y="-321.8" font-family="DejaVu Sans" font-size="14.00">Backend</text>
</g>
<!-- APP -->
<g id="node1" class="node">
<title>APP</title>
<path fill="#f2f6fb" stroke="#64748b" d="M75,-482C75,-482 45,-482 45,-482 39,-482 33,-476 33,-470 33,-470 33,-458 33,-458 33,-452 39,-446 45,-446 45,-446 75,-446 75,-446 81,-446 87,-452 87,-458 87,-458 87,-470 87,-470 87,-476 81,-482 75,-482"/>
<text text-anchor="middle" x="60" y="-461.2" font-family="DejaVu Sans" font-size="11.00">app</text>
</g>
<!-- F -->
<g id="node2" class="node">
<title>F</title>
<path fill="#f2f6fb" stroke="#64748b" d="M101,-409C101,-409 55,-409 55,-409 49,-409 43,-403 43,-397 43,-397 43,-385 43,-385 43,-379 49,-373 55,-373 55,-373 101,-373 101,-373 107,-373 113,-379 113,-385 113,-385 113,-397 113,-397 113,-403 107,-409 101,-409"/>
<text text-anchor="middle" x="78" y="-388.2" font-family="DejaVu Sans" font-size="11.00">features</text>
</g>
<!-- APP&#45;&gt;F -->
<g id="edge1" class="edge">
<title>APP&#45;&gt;F</title>
<path fill="none" stroke="#475569" d="M64.36,-445.81C66.41,-437.7 68.91,-427.84 71.21,-418.78"/>
<polygon fill="#475569" stroke="#475569" points="74.62,-419.58 73.68,-409.03 67.83,-417.86 74.62,-419.58"/>
</g>
<!-- SH -->
<g id="node3" class="node">
<title>SH</title>
<path fill="#f2f6fb" stroke="#64748b" d="M81,-306C81,-306 43,-306 43,-306 37,-306 31,-300 31,-294 31,-294 31,-282 31,-282 31,-276 37,-270 43,-270 43,-270 81,-270 81,-270 87,-270 93,-276 93,-282 93,-282 93,-294 93,-294 93,-300 87,-306 81,-306"/>
<text text-anchor="middle" x="62" y="-285.2" font-family="DejaVu Sans" font-size="11.00">shared</text>
</g>
<!-- APP&#45;&gt;SH -->
<g id="edge2" class="edge">
<title>APP&#45;&gt;SH</title>
<path fill="none" stroke="#475569" d="M47.58,-445.97C40.94,-435.79 33.44,-422.29 30,-409 21.6,-376.57 35.18,-339.3 47.16,-315.01"/>
<polygon fill="#475569" stroke="#475569" points="50.3,-316.56 51.79,-306.07 44.08,-313.34 50.3,-316.56"/>
</g>
<!-- F&#45;&gt;SH -->
<g id="edge3" class="edge">
<title>F&#45;&gt;SH</title>
<path fill="none" stroke="#475569" d="M75.29,-372.87C72.83,-357.34 69.16,-334.2 66.3,-316.16"/>
<polygon fill="#475569" stroke="#475569" points="69.75,-315.55 64.73,-306.22 62.84,-316.64 69.75,-315.55"/>
</g>
<!-- AD -->
<g id="node4" class="node">
<title>AD</title>
<path fill="#f2f6fb" stroke="#64748b" d="M273,-306C273,-306 155,-306 155,-306 149,-306 143,-300 143,-294 143,-294 143,-282 143,-282 143,-276 149,-270 155,-270 155,-270 273,-270 273,-270 279,-270 285,-276 285,-282 285,-282 285,-294 285,-294 285,-300 279,-306 273,-306"/>
<text text-anchor="middle" x="214" y="-285.2" font-family="DejaVu Sans" font-size="11.00">HTTP / Jobs / Console</text>
</g>
<!-- F&#45;&gt;AD -->
<g id="edge11" class="edge">
<title>F&#45;&gt;AD</title>
<path fill="none" stroke="#475569" d="M101.07,-372.87C123.54,-356.18 157.85,-330.7 182.76,-312.2"/>
<polygon fill="#475569" stroke="#475569" points="184.87,-314.99 190.82,-306.22 180.7,-309.37 184.87,-314.99"/>
<text text-anchor="middle" x="161.5" y="-347.8" font-family="DejaVu Sans" font-size="9.00">HTTP JSON</text>
</g>
<!-- O -->
<g id="node5" class="node">
<title>O</title>
<path fill="#f2f6fb" stroke="#64748b" d="M278.5,-233C278.5,-233 149.5,-233 149.5,-233 143.5,-233 137.5,-227 137.5,-221 137.5,-221 137.5,-209 137.5,-209 137.5,-203 143.5,-197 149.5,-197 149.5,-197 278.5,-197 278.5,-197 284.5,-197 290.5,-203 290.5,-209 290.5,-209 290.5,-221 290.5,-221 290.5,-227 284.5,-233 278.5,-233"/>
<text text-anchor="middle" x="214" y="-212.2" font-family="DejaVu Sans" font-size="11.00">Application / Workflows</text>
</g>
<!-- AD&#45;&gt;O -->
<g id="edge4" class="edge">
<title>AD&#45;&gt;O</title>
<path fill="none" stroke="#475569" d="M214,-269.81C214,-261.79 214,-252.05 214,-243.07"/>
<polygon fill="#475569" stroke="#475569" points="217.5,-243.03 214,-233.03 210.5,-243.03 217.5,-243.03"/>
</g>
<!-- R -->
<g id="node6" class="node">
<title>R</title>
<path fill="#f2f6fb" stroke="#64748b" d="M468.5,-233C468.5,-233 327.5,-233 327.5,-233 321.5,-233 315.5,-227 315.5,-221 315.5,-221 315.5,-209 315.5,-209 315.5,-203 321.5,-197 327.5,-197 327.5,-197 468.5,-197 468.5,-197 474.5,-197 480.5,-203 480.5,-209 480.5,-209 480.5,-221 480.5,-221 480.5,-227 474.5,-233 468.5,-233"/>
<text text-anchor="middle" x="398" y="-212.2" font-family="DejaVu Sans" font-size="11.00">ReadModels / Documents</text>
</g>
<!-- AD&#45;&gt;R -->
<g id="edge5" class="edge">
<title>AD&#45;&gt;R</title>
<path fill="none" stroke="#475569" d="M258.07,-269.99C283.94,-260.01 316.82,-247.32 344.21,-236.76"/>
<polygon fill="#475569" stroke="#475569" points="345.58,-239.98 353.65,-233.11 343.06,-233.45 345.58,-239.98"/>
</g>
<!-- M -->
<g id="node7" class="node">
<title>M</title>
<path fill="#f2f6fb" stroke="#64748b" d="M381,-151C381,-151 199,-151 199,-151 193,-151 187,-145 187,-139 187,-139 187,-101 187,-101 187,-95 193,-89 199,-89 199,-89 381,-89 381,-89 387,-89 393,-95 393,-101 393,-101 393,-139 393,-139 393,-145 387,-151 381,-151"/>
<text text-anchor="middle" x="290" y="-135.2" font-family="DejaVu Sans" font-size="11.00">Modules métier</text>
<text text-anchor="middle" x="290" y="-123.2" font-family="DejaVu Sans" font-size="11.00">Identity · Reception · Dossiers</text>
<text text-anchor="middle" x="290" y="-111.2" font-family="DejaVu Sans" font-size="11.00">Diagnostic · Quotes · Stock</text>
<text text-anchor="middle" x="290" y="-99.2" font-family="DejaVu Sans" font-size="11.00">Interventions · Finance · Settings</text>
</g>
<!-- O&#45;&gt;M -->
<g id="edge6" class="edge">
<title>O&#45;&gt;M</title>
<path fill="none" stroke="#475569" d="M227.94,-196.94C236.6,-186.35 248.09,-172.29 258.83,-159.15"/>
<polygon fill="#475569" stroke="#475569" points="261.77,-161.08 265.38,-151.12 256.35,-156.65 261.77,-161.08"/>
<text text-anchor="middle" x="268" y="-171.8" font-family="DejaVu Sans" font-size="9.00">contrats</text>
</g>
<!-- I -->
<g id="node8" class="node">
<title>I</title>
<path fill="#f2f6fb" stroke="#64748b" d="M352.5,-52C352.5,-52 227.5,-52 227.5,-52 221.5,-52 215.5,-46 215.5,-40 215.5,-40 215.5,-28 215.5,-28 215.5,-22 221.5,-16 227.5,-16 227.5,-16 352.5,-16 352.5,-16 358.5,-16 364.5,-22 364.5,-28 364.5,-28 364.5,-40 364.5,-40 364.5,-46 358.5,-52 352.5,-52"/>
<text text-anchor="middle" x="290" y="-31.2" font-family="DejaVu Sans" font-size="11.00">Shared / Infrastructure</text>
</g>
<!-- O&#45;&gt;I -->
<g id="edge7" class="edge">
<title>O&#45;&gt;I</title>
<path fill="none" stroke="#475569" d="M199.93,-196.62C181.25,-171.31 153.06,-123.54 175,-89 184.01,-74.82 197.84,-64.29 212.83,-56.5"/>
<polygon fill="#475569" stroke="#475569" points="214.76,-59.46 222.28,-52 211.74,-53.14 214.76,-59.46"/>
</g>
<!-- R&#45;&gt;M -->
<g id="edge8" class="edge">
<title>R&#45;&gt;M</title>
<path fill="none" stroke="#475569" d="M378.19,-196.94C365.42,-185.95 348.32,-171.22 332.58,-157.66"/>
<polygon fill="#475569" stroke="#475569" points="334.84,-155 324.98,-151.12 330.27,-160.3 334.84,-155"/>
<text text-anchor="middle" x="372" y="-171.8" font-family="DejaVu Sans" font-size="9.00">lecture</text>
</g>
<!-- R&#45;&gt;I -->
<g id="edge9" class="edge">
<title>R&#45;&gt;I</title>
<path fill="none" stroke="#475569" d="M405.11,-196.65C414.4,-170.93 427.16,-122.19 406,-89 396.87,-74.67 382.83,-64.09 367.65,-56.28"/>
<polygon fill="#475569" stroke="#475569" points="369.14,-53.12 358.6,-52.01 366.14,-59.44 369.14,-53.12"/>
</g>
<!-- M&#45;&gt;I -->
<g id="edge10" class="edge">
<title>M&#45;&gt;I</title>
<path fill="none" stroke="#475569" d="M290,-88.67C290,-80.08 290,-70.78 290,-62.38"/>
<polygon fill="#475569" stroke="#475569" points="293.5,-62.33 290,-52.33 286.5,-62.33 293.5,-62.33"/>
</g>
</g>
</svg>
```


---

## Original file: `docs/04-architecture/diagrams/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/diagrams/README.md)

# Diagrammes d'architecture — v0.13

| ID | Objet | Source | Vue |
| --- | --- | --- | --- |
| DCMP-01 | Composants | [PlantUML](DCMP-01.puml) | [SVG](DCMP-01.svg) |
| DPKG-01 | Packages | [PlantUML](DPKG-01.puml) | [SVG](DPKG-01.svg) |
| DDEP-01 | Développement Compose Apache/PHP | [PlantUML](DDEP-01.puml) | [SVG](DDEP-01.svg) |
| DDEP-02 | Production Apache/PHP | [PlantUML](DDEP-02.puml) | [SVG](DDEP-02.svg) |

Les sources de phase 4.2 ont été adaptées à AG-08. Les SVG Graphviz d'origine sont conservés avec libellés adaptés et panneaux pour les vues de déploiement ; pas de recompilation PlantUML ni validation visuelle exhaustive. Sources et [topologie détaillée](../08-deployment-topology.md) font référence. Aucun fichier exécutable.



---

## Original file: `docs/04-architecture/frontend-design/01-architecture.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/01-architecture.md)

# Architecture frontend — v0.17
Base v0.16 (d25a730), AG-05/06, AT-03–07/11/12. Aucun code exécutable.
## Structure cible
```text
frontend/src/
├── main.tsx                  # Provider + BrowserRouter + App
├── app/
│   ├── router/               # Routes/Route, guards, layouts, composition workspace
│   ├── store/                # configureStore, RootState, AppDispatch, reset, invalidation
│   └── providers/            # initialisation session, error boundary
├── features/
│   ├── auth/  users/  clients/  devices/  dossiers/
│   ├── diagnostics/  quotes/  stock/  interventions/
│   ├── finance/  settings/  dashboard/  portal/
│   └── documents/            # adaptateur lecture HTML/CSV, pas de slice obligatoire
├── shared/
│   ├── api/                  # Axios, erreurs, contrats générés, transport
│   ├── components/           # DataState, DataTable, FormField, ConfirmDialog
│   ├── hooks/                # hooks génériques et testables
│   ├── layouts/              # structure sans import feature
│   ├── types/                # types communs, pas de duplication OpenAPI
│   └── utils/                # URL, format exact, dates, ULID
├── assets/                   # logo SVG et icônes importés
└── styles/                   # tokens candidats, Bootstrap, responsive
```
Chaque feature : pages/, components/, api/, store/ (slice/thunks/selectors), types/ si nécessaire, index.ts public. app compose les écrans inter-features via exports publics ; les composants enfants reçoivent props ; shared ne dépend ni de features ni de app. Aucun import circulaire entre domaines. documents est une feature de lecture transversale proposée, sans nouvelle règle. Les 13 slices suivent AG-06 ; pas de Redux pour état modal ou HTML/Blob.
## Flux
Navigation → paramètres route/URL → sélecteur de critères → thunk GET → Axios → serveur → reducer → selector de vue → props. Mutation explicite → validation locale ergonomique → thunk → résultat confirmé → invalidation des lectures touchées → relecture autorisée. Le serveur reste autorité. Pas de transaction distribuée côté React, pas d'orchestration manuelle des écritures atomiques TX09/TX16/TX22.
## Dépendances
React Router v6.30, React 19.2, TS 6 strict, Redux Toolkit 2 + React Redux 9, Axios 1, Bootstrap 5.3/React Bootstrap 2, Vite 8 (déjà validés). Pas de RTK Query en remplacement des thunks, pas de nouvelle bibliothèque obligatoire. Génération de types depuis OpenAPI validée ; version outil à confirmer. Les routes SPA sont anglaises validées, distinctes des chemins API ; textes UI français. Voir [routes](02-routes-ecrans.md).



---

## Original file: `docs/04-architecture/frontend-design/02-routes-ecrans.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/02-routes-ecrans.md)

# Routes et écrans — FE-02/03 (validées)

Les 27 gabarits ne sont pas 27 pages indépendantes. Variantes partagées, dialogs locaux et workspace imbriqué. Sources : [inventaire UX](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/03-screen-inventory.md), [galerie](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/mockups/README.md).

| MF | Écran | Rôle écran (garde serveur en plus) | Chemin SPA validé (conception) | Feature | Composant / props indicatives |
| --- | --- | --- | --- | --- | --- |
| MF-01 | Connexion | V / session | /login | auth | LoginPage / LoginForm(fields,onSubmit,pending,errors) |
| MF-02 | Inscription | V | /register | auth | RegisterPage / RegistrationForm(values,errors,onSubmit) |
| MF-03 | Vérification | C non vérifié actif | /verify-email | auth | VerifyEmailPage / VerificationPanel(status,onVerify,onResend) |
| MF-04 | Tableau de bord | G | /app/dashboard | dashboard | DashboardPage / KpiGrid(metrics), RecentCases(rows) |
| MF-05 | Clients | G,R | /app/clients | clients | ClientsPage / ClientTable(rows,actions), ClientDialog(initial,onSubmit) |
| MF-06 | Fiche client et appareils | G,R | /app/clients/:clientId ; /app/devices (variante) | clients,devices | ClientDetailPage / DeviceTable(rows), DeviceDialog(clientId,categories) |
| MF-07 | Liste des dossiers | G,R | /app/repair-cases | dossiers | RepairCasesPage / CaseFilters(criteria,onChange), CaseTable(rows) |
| MF-08 | Nouveau dossier | G,R | /app/repair-cases/new | dossiers | OpenCasePage / IntakeForm(clients,devices), AssignmentDialog(caseId) |
| MF-09 | Workspace dossier | G,R,T affecté | /app/repair-cases/:caseId (index) | dossiers | RepairWorkspace / CaseHeader(summary), StateSummary(projections), ActionPanel(actions) |
| MF-10 | Comptes | G | /app/users | users | UsersPage / AccountTable(rows), AccountDialog(role,values), ActivityDialog(account) |
| MF-11 | Paramètres et tarifs | G | /app/settings | settings | SettingsPage / TariffTable(rows), QuoteValidityForm(value) |
| MF-12 | Mes dossiers | T affecté | /app/my-cases | dossiers | RepairCasesPage / CaseFilters(criteria), CaseTable(rows) |
| MF-13 | Diagnostic | T affecté | /app/repair-cases/:caseId/diagnostic | diagnostics | DiagnosticTab / DiagnosticForm(data,onComplete), InvestigationForm |
| MF-14 | Devis et versions | G,R | /app/repair-cases/:caseId/quotes | quotes | QuotesTab / QuoteVersionList, QuoteEditor(lines,onSave), DiscountForm(G), DocumentLink |
| MF-15 | Interventions | T affecté | /app/repair-cases/:caseId/interventions | interventions,stock | InterventionsTab / InterventionCard(data,actions), PartRequestDialog |
| MF-16 | Tests | T affecté | /app/repair-cases/:caseId/tests | interventions | TestsTab / TestForm(interventionId), OutcomeDialog |
| MF-17 | Pièces | G,S | /app/stock/parts | stock | PartsPage / PartsTable(rows), PartDialog, LowStockAlert |
| MF-18 | Pièce / mouvements | G,S | /app/stock/parts/:partId ; /app/stock/movements (variante) | stock | PartDetailPage / StockSummary, MovementTable, MovementDialog(type,fields) |
| MF-19 | Demandes / réservations | G,S | /app/stock/reservations | stock | ReservationsPage / RequestTable, ReservationTable, LotDialog, MovementDialog |
| MF-20 | Situation financière | G,R | /app/repair-cases/:caseId/finance | finance | FinanceTab / ExpenseForm, FinancialSummary, CashPaymentDialog |
| MF-21 | Corrections | G ; R lecture | /app/repair-cases/:caseId/finance/corrections | finance | CorrectionsTab / HistoryTable, RectificationDialog, PaymentCorrectionDialog |
| MF-22 | Restitution | G,R | /app/repair-cases/:caseId/return | dossiers | ReturnTab / ReturnChecklist, ReturnConfirmDialog |
| MF-23 | Accueil / appareils client | C propriétaire | /portal ; /portal/devices ; /portal/repair-cases (variantes) | portal | PortalHome / OwnDeviceList, OwnCaseList |
| MF-24 | Suivi client | C propriétaire | /portal/repair-cases/:caseId | portal | PortalCase / StateSummary, OwnQuoteSummary, OwnPaymentList |
| MF-25 | Accord diagnostic | C propriétaire | /portal/repair-cases/:caseId/diagnostic-consent | portal | ConsentPage / DiagnosticTerms, ConsentForm |
| MF-26 | Décision devis | C propriétaire | /portal/repair-cases/:caseId/quotes/:versionId | portal | QuoteDecisionPage / QuoteReadOnly, DecisionConfirmDialog |
| MF-27 | Documents | G,R,C propriétaire selon document | /portal/repair-cases/:caseId/documents ; /app/repair-cases/:caseId/documents | documents | DocumentsPage / DocumentList, PrintableDocumentLink |

## Arbre logique (non exécutable)
- BrowserRouter > Routes > Route element. Racine `/` : résolution après /me (G dashboard, R dossiers, T my-cases, S stock/parts, C portal, non vérifié verify-email, anonyme login).
- PublicLayout : login/register. VerifyLayout : verify-email, session client actif non vérifié ; si jeton, confirmation POST explicite ; aucune mutation GET. Token jamais Redux, URL nettoyée dès lecture en mémoire selon 4.7.
- RequireSession > RequireInternal > InternalLayout (Outlet) > app/* ; RoleGate par enfant, workspace parent charge GetRepairCase via useParams(caseId). Les onglets autorisés sont des routes enfants avec Outlet ; finance/corrections imbriquée sans imposer deux chargements identiques. Pas d'onglets G/R exposés au T par simple maquette. Les variantes /app/devices et /app/stock/movements réutilisent MF-06/18, à dessiner. /app/stock/reservations inclut demandes, pas de page séparée nécessaire. /app/my-cases et /app/repair-cases partagent le composant, pas le cache d'une autre session.
- RequireSession > RequireVerifiedClient > PortalLayout > portal/* ; accès propriétaire imposé par chaque requête ; sous-routes de dossier. Documents restent contextualisés par dossier faute d'index global ; navigation portail "Mes documents" conduit à une sélection de dossier. Le lien client vers version utilise données soumises de ListOwnSubmittedVersions, jamais GetQuoteVersion (G/R).
- 403 (rôle incompatible), 404 (hors périmètre/absent, message générique), `path="*"` global et enfant. Pas de redirection automatique d'un 404 confidentiel vers détail. Retour post-login limité à URL relative autorisée (pas de redirection ouverte).
- F5 : Apache fallback uniquement GET/HEAD SPA, API/auth prioritaire ; GET /login React, POST /login Laravel. Aucun fallback JSON vers HTML. Deep links et back/forward préservent critères. Lazy loading par feature candidat, Suspense écran distinct de chargement des données.
- Dialogues création/édition, annulation, abandon, affectation, mouvements et paiement ne sont pas des nouvelles routes ; fermeture/back ne relance pas mutation. Refresh relit serveur, pas de restauration des confirmations physiques.

MF-17/18 : dialogue de suppression conditionnelle prévu FE-11, uniquement G/S ; backend vérifie toute dépendance et compteurs. Variante graphique à concevoir, pas de nouveau gabarit.



---

## Original file: `docs/04-architecture/frontend-design/03-redux-et-selecteurs.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/03-redux-et-selecteurs.md)

# Redux Store, état et sélecteurs — FE-04–06
13 slices métier/UI de domaine (documents est sans slice propre). Chaque slice est créée par createSlice ; configureStore dans app/store ; Provider à la racine ; useSelector/useDispatch via hooks typés. Thunks createAsyncThunk : actions pending, fulfilled, rejected. Aucun RTK Query, aucune persistence Redux de données privées.
## Forme JS commentée (document académique, pas code de réalisation)
```js
// Vue conceptuelle du RootState (JS commenté conformément au CDC).
{
  auth: { session: null, phase: 'unknown', error: null, epoch: 0 },
  users: { reads: {}, commands: {} },
  clients: { reads: {}, commands: {} },
  devices: { reads: {}, commands: {} },
  dossiers: { reads: {}, commands: {} },
  diagnostics: { reads: {}, commands: {} },
  quotes: { reads: {}, commands: {} },
  stock: { reads: {}, commands: {} },
  interventions: { reads: {}, commands: {} },
  finance: { reads: {}, commands: {} },
  settings: { reads: {}, commands: {} },
  dashboard: { reads: {}, commands: {} },
  portal: { reads: {}, commands: {} }
  // reads[requestKey] = réponse brute {data,meta?}, phase,
  // error, requestId, receivedAt, stale ; pas de liste dérivée.
  // commands[operation + resource] = phase, requestId, error,
  // outcomeUnknown ; jamais un formulaire ni un secret.
}
```
Choix validé : cache borné par requête canonique et projection (opération, paramètres parent, critères URL, epoch). On conserve la réponse serveur brute de la requête active, pas une seconde liste filtrée ; pas d'index global mêlant portails, détails et listes. Purge sur changement identité/rôle, déconnexion ou 401 confirmée. Éviction/taille à définir (4.9) ; ne pas persister dans localStorage, logs, ou devtools production. Redux sérialisable ; pas de Date, AxiosError, AbortController, Blob, Promise, fonctions ni BigInt. Le transport des justificatifs reste 4.7.
## Données Redux / local / URL / calculé
| Donnée | Emplacement | Justification |
| --- | --- | --- |
| Session et rôle vérifiés | Redux auth | Partagés entre route/layout ; pas de cookie/secret dans store |
| Réponses API page/détail | Redux slice du domaine | Source serveur, clé projection et requête |
| Statut des lectures et mutations | Redux par clé | Feedback ciblé, concurrence |
| q, avancement, technicien_id, resultat, page, per_page, sort | URL | F5, lien partageable, navigation arrière ; pas copie Redux |
| Texte de recherche avant debounce | Local | Brouillon non autoritaire |
| Saisie, validation locale, modal, confirmation physique | Local | Éphémère ; ne pas journaliser les secrets |
| Liste affichée, badges, navigation visible | Calculé (selector) | Pas de duplication ; projection autorisée |
| Montants formatés | Calculé | String décimale préservée ; jamais prix autoritaire JS |
| KPI | Redux réponse Dashboard puis sélecteur formaté | Calcul global serveur, jamais depuis page partielle |
| Accessibilité, menu replié | Local layout | Pas métier |
| Token vérification, password, HTML/Blob | Mémoire locale courte / transport | Hors Redux, actions/meta.arg et logs ; durée de lien 4.7 |

## Slices et responsabilités
| Slice | Lectures et écritures | Selectors candidats |
| --- | --- | --- |
| auth | InitializeCsrf, Authenticate, EndSession, GetSession, RegisterClient, VerifyEmail, ResendVerificationEmail | selectAuthRead ; selectAuthView ; selectCommandStatus |
| users | ListAccounts, CreateInternalAccount, GetAccount, UpdateInternalProfile, SetAccountActivity | selectUsersRead ; selectUsersView ; selectCommandStatus |
| clients | ListClients, CreateClient, GetClient, UpdateClient, DeleteUnlinkedClient | selectClientsRead ; selectClientsView ; selectCommandStatus |
| devices | ListCategories, ListDevices, CreateDevice, GetDevice, UpdateDevice | selectDevicesRead ; selectDevicesView ; selectCommandStatus |
| dossiers | ListRepairCases, OpenRepairCase, GetRepairCase, AssignTechnician, ReadDiagnosticTermsStaff, FinishWithoutRepair, ReturnDevice, GetCaseHistory, SignalAbandon, DecideAbandon, CancelRepairCase, ListAssignableTechnicians | selectDossiersRead ; selectDossiersView ; selectCommandStatus |
| diagnostics | GetDiagnostic, StartDiagnostic, CompleteDiagnostic, AppendInvestigation | selectDiagnosticsRead ; selectDiagnosticsView ; selectCommandStatus |
| quotes | GetQuote, CreateQuoteDraft, UpdateQuoteDraft, SubmitQuote, ReviseQuote, ListQuoteVersions, ApplyQuoteDiscount, GetQuoteVersion | selectQuotesRead ; selectQuotesView ; selectCommandStatus |
| stock | ListPartsForRequest, RequestParts, ListPartRequests, ListReservations, ReserveRemainingParts, ReleaseReservations, ListParts, CreatePart, GetPart, UpdatePart, DeleteUnusedPart, RecordStockMovement, GetStockHistory, ListLowStock | selectStockRead ; selectStockView ; selectCommandStatus |
| interventions | ListInterventions, PlanIntervention, StartIntervention, SuspendIntervention, ResumeIntervention, CompleteIntervention, RecordTechnicalTest, DetermineTechnicalOutcome | selectInterventionsRead ; selectInterventionsView ; selectCommandStatus |
| finance | RecordActualExpense, ListActualExpenses, FinalizeAmount, RectifyAmount, RecordCashPayment, CorrectPayment, GetFinancialHistory | selectFinanceRead ; selectFinanceView ; selectCommandStatus |
| settings | GetDiagnosticTariff, SetDiagnosticTariff, GetWorkshopSettings, SetQuoteValidity | selectSettingsRead ; selectSettingsView ; selectCommandStatus |
| dashboard | GetDashboard, ExportAuthorizedData | selectDashboardRead ; selectDashboardView ; selectCommandStatus |
| portal | ReadDiagnosticTerms, AcceptDiagnosticTerms, GetOwnDiagnosticConsent, DecideQuote, ListOwnCases, GetClientPortal, ListOwnSubmittedVersions, GetOwnProfile, ListOwnDevices, ListOwnPayments | selectPortalRead ; selectPortalView ; selectCommandStatus |

## Sélecteurs externes
- Base : selectSession, selectReadByKey, selectCommandByKey. Paramétrer par scope, resource id et query key ; factory memoized par instance d'écran si nécessaire.
- createSelector : selectCaseQueryArgs(criteria URL normalisés, rôle) -> objet API autorisé, suppression du filtre technicien pour T ; selectCasePageView(readEntry, queryKey) -> lignes de la page autorisée, badges et meta ; selectCaseFilterChips(criteria) ; selectVisibleNavigation(session) ; selectDashboardCards(metrics) ; selectFinancialSummary(FinanceHistorique) ; selectStockSummary(Piece). Aucune donnée derived conservée dans reducer.
- CT-09 : la recherche et les deux filtres doivent passer par un sélecteur. Proposition hybride : selectCaseQueryArgs (createSelector) compose q, avancement, technicien_id et pagination depuis URL ; serveur applique critères sur ensemble autorisé, le sélecteur de vue restitue le résultat de cette requête exacte. Ne pas appeler filter() sur une seule page en prétendant filtrer l'ensemble. Pour démontrer une vraie dérivation locale si le formateur l'exige, proposer une liste de référence bornée, complète, autorisée, non filtrée, puis selectFilteredCatalog (createSelector) sur ce jeu de données ; ne jamais charger tous les dossiers/clients ni remplacer API-07. Option supplémentaire à valider avec formateur (aucun endpoint ajouté). CT-09 reste à confirmer, pas réputée satisfaite.
## Actions et transitions
Actions sync : clearSession/resetDomains, markReadStale, clearCommandError, dismiss feedback local (pas de modification métier). Actions async : catalogue [thunks](04-thunks-api.md). pending conserve donnée précédente uniquement pour même clé et même session ; fulfilled ignore requestId obsolète/epoch différent, écrit réponse brute, marque success ; rejected normalise Problem, distingue abort d'une erreur, conserve stale si refresh échoue, pas de faux succès. Un verrou UI par commande/ressource ; plusieurs lectures indépendantes possibles. Aucune écriture optimiste des états métier ou financières.
## Invalidation après confirmation
| Commande | Données à relire selon droits |
|---|---|
| Auth/logout/activation | session si concernée, purger à changement de scope ; comptes et lectures touchées |
| Client/appareil | clients, devices, listes/détails dossiers concernés |
| Dossier / affectation / annulation / fin / abandon | dossier, liste, historique, finance/stock autorisés, KPI |
| Devis / décision / révision | versions, dossier, réservations, interventions, finance selon autorisation ; portail own uniquement |
| Mouvement / réserve | pièces, réservations/demandes, dossier, intervention et KPI si droits |
| Intervention / test | intervention, dossier, projections finance/portail si présentes |
| Paiement / correction / rectification / restitution | finance, documents historiques, dossier, listes, KPI |
| Paramètre/tarif | paramètres et tarifs ; ne pas recalculer accords historiques |
La mutation d'une autre session n'est pas poussée automatiquement : relecture au retour focus/navigation ou manuelle (cadence à valider). Pas d'appel aux endpoints d'un autre rôle pour invalider ; invalider localement et relire uniquement les vues autorisées montées. Les guards affichage ne sont pas garanties de sécurité.

Les formulaires login/inscription/vérification appellent des adaptateurs locaux (pas de secret dans createAsyncThunk.meta.arg), puis GetSession hydrate le store. La création de compte interne (API-E09, CompteInterne) utilise également un adaptateur local ; seul le résultat autorisé ou une erreur nettoyée entre dans Redux, puis invalidation des lectures comptes. Ne pas remplacer la session du gérant. Références de preuves opaques à contrôler 4.7 ; aucun document brut dans Redux.

FE-11 : après DELETE confirmé (204), invalider liste/détail de la pièce et lectures stock autorisées ; aucun retrait optimiste ; en cas de 409 conserver la référence.



---

## Original file: `docs/04-architecture/frontend-design/04-thunks-api.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/04-thunks-api.md)

# Catalogue Axios et opérations — FE-07/08

93 opérations v0.17. 85 opérations candidates pour createAsyncThunk ; 8 opérations en transport local dédié (CSRF, connexion, inscription, vérification e-mail, création de compte interne, deux lectures HTML et export CSV). Les noms de thunks sont candidats ; aucun endpoint supplémentaire au-delà du complément API-E93 validé. `InitializeCsrf` helper transport ; `Authenticate`, `RegisterClient`, `VerifyEmail` adaptateurs locaux avec secrets en mémoire uniquement, puis GetSession thunk pour synchroniser la session ; `CreateInternalAccount` utilise aussi un adaptateur local sans secret Redux, invalide les lectures utilisateurs après réponse confirmée et ne change pas la session du gérant ; `GetPrintableQuote`/`GetReceipt` navigation document autorisée ; `ExportAuthorizedData` téléchargement contrôlé via helper sans sérialiser fichier. Pour les 85 autres, createAsyncThunk avec rejectWithValue et signal sur lectures. Un thunk ne doit jamais recevoir un mot de passe, jeton, justificatif brut ou fichier dans meta.arg (DevTools/middleware) ; si une commande ultérieure comporte un secret, adapter localement avant dispatch de l’état public. Nettoyer immédiatement les champs sensibles ; ne pas journaliser config Axios/headers/cookies.

| ID API | Opération / transport candidat | Méthode et chemin exact | Domaine | CU | MF | Scope API | Requête | Succès |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| API-E01 | InitializeCsrf | GET `/sanctum/csrf-cookie` | auth | CU-01 | MF-01, MF-02 | Visiteur (CSRF anonyme) | — | 204 sans corps |
| API-E02 | Authenticate | POST `/login` | auth | CU-01 | MF-01 | Visiteur (CSRF anonyme) | Login | 200 application/json: data: Compte |
| API-E03 | EndSession | POST `/logout` | auth | CU-01 | MF-01 | Compte actif authentifié (C non vérifié limité) | — | 204 sans corps |
| API-E04 | GetSession | GET `/api/v1/me` | auth | CU-01 | MF-01, MF-03 | Compte actif authentifié (C non vérifié limité) | — | 200 application/json: data: Compte |
| API-E05 | RegisterClient | POST `/api/v1/auth/registrations` | auth | CU-02 | MF-02 | Visiteur (CSRF anonyme) | Inscription | 201 application/json: data: Compte |
| API-E06 | VerifyEmail | POST `/api/v1/auth/email-verification` | auth | CU-03 | MF-03 | Client actif authentifié, parcours vérification | Verification | 200 application/json: data: Compte |
| API-E07 | ResendVerificationEmail | POST `/api/v1/auth/email-verification/resend` | auth | CU-03 | MF-03 | Client actif authentifié, parcours vérification | — | 202 sans corps |
| API-E08 | ListAccounts | GET `/api/v1/users` | users | CU-04 | MF-10 | Gérant actif | — | 200 application/json: data: Array<Compte> + PageMeta |
| API-E09 | CreateInternalAccount (transport local, mot de passe hors Redux) | POST `/api/v1/users` | users | CU-04 | MF-10 | Gérant actif | CompteInterne | 201 application/json: data: Compte |
| API-E10 | GetAccount | GET `/api/v1/users/{user}` | users | CU-04 | MF-10 | Gérant actif | — | 200 application/json: data: Compte |
| API-E11 | UpdateInternalProfile | PATCH `/api/v1/users/{user}` | users | CU-04 | MF-10 | Gérant actif | ProfilInterne | 200 application/json: data: Compte |
| API-E12 | SetAccountActivity | PATCH `/api/v1/users/{user}/activity` | users | CU-04 | MF-10 | Gérant actif | Activite | 200 application/json: data: Compte |
| API-E13 | ListClients | GET `/api/v1/clients` | clients | CU-05 | MF-05, MF-08 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Client> + PageMeta |
| API-E14 | CreateClient | POST `/api/v1/clients` | clients | CU-05 | MF-05 | Gérant/réceptionniste actifs | ClientInput | 201 application/json: data: Client |
| API-E15 | GetClient | GET `/api/v1/clients/{client}` | clients | CU-05 | MF-05, MF-06 | Gérant/réceptionniste actifs | — | 200 application/json: data: Client |
| API-E16 | UpdateClient | PATCH `/api/v1/clients/{client}` | clients | CU-05 | MF-05, MF-06 | Gérant/réceptionniste actifs | ClientPatch | 200 application/json: data: Client |
| API-E85 | DeleteUnlinkedClient | DELETE `/api/v1/clients/{client}` | clients | CU-05 | MF-05, MF-06 | Gérant/réceptionniste actifs | — | 204 sans corps |
| API-E17 | ListCategories | GET `/api/v1/device-categories` | devices | CU-06, CU-10 | MF-06, MF-11 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Categorie> + PageMeta |
| API-E18 | ListDevices | GET `/api/v1/devices` | devices | CU-06 | MF-06, MF-08 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Appareil> + PageMeta |
| API-E19 | CreateDevice | POST `/api/v1/devices` | devices | CU-06 | MF-06 | Gérant/réceptionniste actifs | AppareilInput | 201 application/json: data: Appareil |
| API-E20 | GetDevice | GET `/api/v1/devices/{device}` | devices | CU-06 | MF-06 | Gérant/réceptionniste actifs | — | 200 application/json: data: Appareil |
| API-E21 | UpdateDevice | PATCH `/api/v1/devices/{device}` | devices | CU-06 | MF-06 | Gérant/réceptionniste actifs | AppareilPatch | 200 application/json: data: Appareil |
| API-E22 | ListRepairCases | GET `/api/v1/repair-cases` | dossiers | CU-08, CU-37 | MF-04, MF-07, MF-12 | Gérant/réceptionniste ou technicien affecté | — | 200 application/json: data: Array<Dossier> + PageMeta |
| API-E23 | OpenRepairCase | POST `/api/v1/repair-cases` | dossiers | CU-07 | MF-08 | Gérant/réceptionniste actifs | DossierInput | 201 application/json: data: Dossier |
| API-E24 | GetRepairCase | GET `/api/v1/repair-cases/{repair_case}` | dossiers | CU-08 | MF-09, MF-22 | Gérant/réceptionniste ou technicien affecté | — | 200 application/json: data: Dossier |
| API-E25 | AssignTechnician | POST `/api/v1/repair-cases/{repair_case}/assignment` | dossiers | CU-09 | MF-08, MF-09 | Gérant/réceptionniste actifs | AffectationInput | 201 application/json: data: Affectation |
| API-E26 | GetDiagnosticTariff | GET `/api/v1/device-categories/{category}/diagnostic-tariff` | settings | CU-10 | MF-11 | Gérant actif | — | 200 application/json: data: Tarif |
| API-E27 | SetDiagnosticTariff | PUT `/api/v1/device-categories/{category}/diagnostic-tariff` | settings | CU-10 | MF-11 | Gérant actif | TarifInput | 200 application/json: data: Tarif |
| API-E28 | ReadDiagnosticTermsStaff | GET `/api/v1/repair-cases/{repair_case}/diagnostic-terms` | dossiers | CU-11 | MF-09 | Gérant/réceptionniste actifs | — | 200 application/json: data: ConditionsDiagnostic |
| API-E29 | ReadDiagnosticTerms | GET `/api/v1/portal/repair-cases/{repair_case}/diagnostic-terms` | portal | CU-11 | MF-25 | Client actif vérifié propriétaire | — | 200 application/json: data: ConditionsDiagnostic |
| API-E30 | AcceptDiagnosticTerms | POST `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | portal | CU-11 | MF-25 | Client actif vérifié propriétaire | Consentement | 201 application/json: data: Accord |
| API-E92 | GetOwnDiagnosticConsent | GET `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | portal | CU-34, CU-11 | MF-24, MF-25 | Client actif vérifié propriétaire | — | 200 application/json: data: Accord |
| API-E31 | GetDiagnostic | GET `/api/v1/repair-cases/{repair_case}/diagnostic` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Diagnostic |
| API-E32 | StartDiagnostic | POST `/api/v1/repair-cases/{repair_case}/diagnostic` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 201 application/json: data: Diagnostic |
| API-E33 | CompleteDiagnostic | POST `/api/v1/diagnostics/{diagnostic}/completion` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | DiagnosticConclusion | 200 application/json: data: Diagnostic |
| API-E34 | AppendInvestigation | POST `/api/v1/diagnostics/{diagnostic}/investigations` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | Investigation | 201 application/json: data: InvestigationResult |
| API-E35 | GetQuote | GET `/api/v1/repair-cases/{repair_case}/quotes` | quotes | CU-13, CU-14, CU-17 | MF-14 | Gérant/réceptionniste actifs | — | 200 application/json: data: Devis |
| API-E36 | CreateQuoteDraft | POST `/api/v1/repair-cases/{repair_case}/quotes` | quotes | CU-13 | MF-14 | Gérant/réceptionniste actifs | BrouillonInput | 201 application/json: data: Devis |
| API-E37 | UpdateQuoteDraft | PUT `/api/v1/quote-versions/{version}/lines` | quotes | CU-13 | MF-14 | Gérant/réceptionniste actifs | BrouillonInput | 200 application/json: data: Version |
| API-E38 | SubmitQuote | POST `/api/v1/quote-versions/{version}/submission` | quotes | CU-14 | MF-14 | Gérant/réceptionniste actifs | — | 200 application/json: data: Version |
| API-E39 | DecideQuote | POST `/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision` | portal | CU-15, CU-16 | MF-26 | Client actif vérifié propriétaire | DecisionInput | 201 application/json: data: DecisionResult |
| API-E40 | ReviseQuote | POST `/api/v1/quotes/{quote}/versions` | quotes | CU-17 | MF-14 | Gérant/réceptionniste actifs | RevisionInput | 201 application/json: data: Version |
| API-E87 | ListQuoteVersions | GET `/api/v1/quotes/{quote}/versions` | quotes | CU-13, CU-17, CU-35 | MF-14, MF-27 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Version> + PageMeta |
| API-E41 | GetWorkshopSettings | GET `/api/v1/workshop-settings` | settings | CU-18 | MF-11 | Gérant actif | — | 200 application/json: data: Settings |
| API-E42 | SetQuoteValidity | PATCH `/api/v1/workshop-settings/quote-validity` | settings | CU-18 | MF-11 | Gérant actif | ValiditeInput | 200 application/json: data: Settings |
| API-E43 | ApplyQuoteDiscount | PUT `/api/v1/quote-versions/{version}/discount` | quotes | CU-19 | MF-14 | Gérant actif | RemiseInput | 200 application/json: data: Version |
| API-E44 | ListPartsForRequest | GET `/api/v1/parts/catalog` | stock | CU-20 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Array<PieceLimitée> + PageMeta |
| API-E45 | RequestParts | POST `/api/v1/repair-cases/{repair_case}/part-requests` | stock | CU-20 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | DemandeInput | 201 application/json: data: Demande |
| API-E46 | ListPartRequests | GET `/api/v1/part-requests` | stock | CU-21 | MF-19 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Demande> + PageMeta |
| API-E47 | ListReservations | GET `/api/v1/stock-reservations` | stock | CU-21 | MF-19 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Reservation> + PageMeta |
| API-E48 | ReserveRemainingParts | POST `/api/v1/repair-cases/{repair_case}/stock-reservations` | stock | CU-21 | MF-19 | Gérant/gestionnaire stock actifs | ReserveInput | 200 application/json: data: ReservationResult |
| API-E49 | ReleaseReservations | POST `/api/v1/stock-reservations/{reservation}/releases` | stock | CU-22 | MF-19 | Gérant/gestionnaire stock actifs | LiberationInput | 200 application/json: data: Reservation |
| API-E50 | ListParts | GET `/api/v1/parts` | stock | CU-23 | MF-17, MF-19 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Piece> + PageMeta |
| API-E51 | CreatePart | POST `/api/v1/parts` | stock | CU-23 | MF-17 | Gérant/gestionnaire stock actifs | PieceInput | 201 application/json: data: Piece |
| API-E52 | GetPart | GET `/api/v1/parts/{part}` | stock | CU-23 | MF-17, MF-18 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Piece |
| API-E53 | UpdatePart | PATCH `/api/v1/parts/{part}` | stock | CU-23 | MF-17 | Gérant/gestionnaire stock actifs | PiecePatch | 200 application/json: data: Piece |
| API-E93 | DeleteUnusedPart | DELETE `/api/v1/parts/{part}` | stock | CU-23 | MF-17, MF-18 | Gérant/gestionnaire stock actifs ; FE-11 | — | 204 sans corps |
| API-E54 | RecordStockMovement | POST `/api/v1/stock-movements` | stock | CU-24 | MF-18, MF-19 | Gérant/gestionnaire stock actifs | MouvementInput | 201 application/json: data: Mouvement |
| API-E80 | GetStockHistory | GET `/api/v1/stock-movements` | stock | CU-38 | MF-18 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Mouvement> + PageMeta |
| API-E55 | ListLowStock | GET `/api/v1/alerts/low-stock` | stock | CU-25 | MF-17, MF-18 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Piece> + PageMeta |
| API-E56 | ListInterventions | GET `/api/v1/repair-cases/{repair_case}/interventions` | interventions | CU-26 | MF-15, MF-16 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Array<Intervention> + PageMeta |
| API-E57 | PlanIntervention | POST `/api/v1/repair-cases/{repair_case}/interventions` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | PlanInput | 201 application/json: data: Intervention |
| API-E58 | StartIntervention | POST `/api/v1/interventions/{intervention}/start` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Intervention |
| API-E59 | SuspendIntervention | POST `/api/v1/interventions/{intervention}/suspension` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | Motif | 200 application/json: data: Intervention |
| API-E60 | ResumeIntervention | POST `/api/v1/interventions/{intervention}/resume` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Intervention |
| API-E61 | CompleteIntervention | POST `/api/v1/interventions/{intervention}/completion` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | InterventionFin | 200 application/json: data: Intervention |
| API-E62 | RecordTechnicalTest | POST `/api/v1/interventions/{intervention}/tests` | interventions | CU-27 | MF-16 | Technicien actif affecté (catalogue minimal si hors dossier) | TestInput | 201 application/json: data: Test |
| API-E63 | DetermineTechnicalOutcome | POST `/api/v1/repair-cases/{repair_case}/technical-outcome` | interventions | CU-27 | MF-16 | Technicien actif affecté (catalogue minimal si hors dossier) | IssueInput | 200 application/json: data: Dossier |
| API-E64 | RecordActualExpense | POST `/api/v1/repair-cases/{repair_case}/actual-expenses` | finance | CU-28 | MF-20 | Gérant/réceptionniste actifs | FraisInput | 201 application/json: data: Frais |
| API-E65 | ListActualExpenses | GET `/api/v1/repair-cases/{repair_case}/actual-expenses` | finance | CU-28 | MF-20 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Frais> + PageMeta |
| API-E66 | FinishWithoutRepair | POST `/api/v1/repair-cases/{repair_case}/finish-without-repair` | dossiers | CU-29 | MF-09, MF-20 | Gérant/réceptionniste actifs | Motif | 200 application/json: data: Dossier |
| API-E67 | FinalizeAmount | POST `/api/v1/repair-cases/{repair_case}/financial-situation` | finance | CU-29 | MF-20 | Gérant/réceptionniste actifs | — | 201 application/json: data: Finance |
| API-E68 | RectifyAmount | POST `/api/v1/financial-situations/{financial_situation}/amount-rectifications` | finance | CU-29 | MF-21 | Gérant actif | RectificationInput | 201 application/json: data: Rectification |
| API-E69 | RecordCashPayment | POST `/api/v1/financial-situations/{financial_situation}/payments` | finance | CU-30 | MF-20 | Gérant/réceptionniste actifs | PaiementInput | 201 application/json: data: Paiement |
| API-E70 | CorrectPayment | POST `/api/v1/payments/{payment}/correction` | finance | CU-31 | MF-21 | Gérant actif | CorrectionInput | 201 application/json: data: Correction |
| API-E71 | GetFinancialHistory | GET `/api/v1/repair-cases/{repair_case}/financial-history` | finance | CU-32 | MF-20, MF-21, MF-22, MF-27 | Gérant/réceptionniste actifs | — | 200 application/json: data: FinanceHistorique |
| API-E72 | ReturnDevice | POST `/api/v1/repair-cases/{repair_case}/return` | dossiers | CU-33 | MF-22 | Gérant/réceptionniste actifs | RestitutionInput | 201 application/json: data: Restitution |
| API-E73 | ListOwnCases | GET `/api/v1/portal/repair-cases` | portal | CU-34 | MF-23 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<DossierClient> + PageMeta |
| API-E74 | GetClientPortal | GET `/api/v1/portal/repair-cases/{repair_case}` | portal | CU-34 | MF-24, MF-26 | Client actif vérifié propriétaire | — | 200 application/json: data: PortailDetail |
| API-E75 | ListOwnSubmittedVersions | GET `/api/v1/portal/repair-cases/{repair_case}/quotes` | portal | CU-34, CU-35 | MF-24, MF-26, MF-27 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<Version> + PageMeta |
| API-E76 | GetPrintableQuote | GET `/api/v1/quote-versions/{version}/document` | documents | CU-35 | MF-14, MF-27 | G/R ou client actif vérifié propriétaire ; autres droits ouverts | — | 200 text/html: string |
| API-E77 | GetReceipt | GET `/api/v1/payments/{payment}/receipt` | documents | CU-35 | MF-27 | G/R ou client actif vérifié propriétaire ; autres droits ouverts | — | 200 text/html: string |
| API-E78 | GetDashboard | GET `/api/v1/dashboard` | dashboard | CU-36 | MF-04 | Gérant actif | — | 200 application/json: data: Dashboard |
| API-E79 | GetCaseHistory | GET `/api/v1/repair-cases/{repair_case}/status-history` | dossiers | CU-38 | MF-09 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<HistoriqueStatut> + PageMeta |
| API-E81 | ExportAuthorizedData | GET `/api/v1/exports/repair-cases` | dashboard | CU-40 | MF-04 | Gérant actif | — | 200 text/csv: string |
| API-E82 | SignalAbandon | POST `/api/v1/repair-cases/{repair_case}/abandonment-reports` | dossiers | CU-41 | MF-09 | Gérant/réceptionniste actifs | Motif | 201 application/json: data: Abandon |
| API-E83 | DecideAbandon | POST `/api/v1/repair-cases/{repair_case}/pending-abandonment/decision` | dossiers | CU-41 | MF-09 | Gérant actif | AbandonDecision | 200 application/json: data: Abandon |
| API-E84 | CancelRepairCase | POST `/api/v1/repair-cases/{repair_case}/cancellation` | dossiers | CU-42 | MF-09 | Gérant/réceptionniste actifs | Motif | 201 application/json: data: Annulation |
| API-E86 | ListAssignableTechnicians | GET `/api/v1/assignable-technicians` | dossiers | CU-09 | MF-07, MF-08, MF-09 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<TechnicienRef> + PageMeta |
| API-E88 | GetQuoteVersion | GET `/api/v1/quote-versions/{version}` | quotes | CU-13, CU-17, CU-35 | MF-14 | Gérant/réceptionniste actifs | — | 200 application/json: data: Version |
| API-E89 | GetOwnProfile | GET `/api/v1/portal/profile` | portal | CU-34 | MF-23 | Client actif vérifié propriétaire | — | 200 application/json: data: ProfilClient |
| API-E90 | ListOwnDevices | GET `/api/v1/portal/devices` | portal | CU-34 | MF-23 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<AppareilClient> + PageMeta |
| API-E91 | ListOwnPayments | GET `/api/v1/portal/repair-cases/{repair_case}/payments` | portal | CU-34, CU-35 | MF-24, MF-27 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<PaiementClient> + PageMeta |

## Transport Axios
Instance unique baseURL `/` (pas /api/v1 car auth hors préfixe) ; paths exacts du catalogue. withCredentials et withXSRFToken selon Sanctum, same origin ; Accept JSON sauf HTML/CSV, Content-Type JSON uniquement corps. CSRF initial avant POST login/inscription ; gestion 419 sans replay automatique d'une écriture ; renouvellement explicite à concevoir 4.7. `GET /api/v1/me` au bootstrap et après authentification, sans dépendre de Redux persisté. /logout 204 : reset local ; si réseau incertain ne pas affirmer session serveur terminée ; effacer données privées localement, confirmer état session avant reconnexion. Interceptor normalise erreurs transport et Problem ; pas de boucle /me sur 401, pas de retry physique automatique. 403 role incompatible, 404 confidentiel ; 422 erreurs champs ; 409 garde métier + relecture ; 419 informer, nouvelle confirmation ; 429 respecter délai si fourni ; 500/503/réseau, état erreur. Annuler seulement lectures en sortie/changement URL (AbortSignal createAsyncThunk) ; abort mutation ne garantit pas rollback. Un requestId/epoch empêche réponse tardive de restaurer données après logout. Ne pas afficher trace serveur, journaliser secrets, ou injecter HTML arbitraire. Timeout transport et politique cookie définitifs en 4.7/4.8. HTML imprimable ouvert via route API autorisée même origine (pas dangerouslySetInnerHTML), CSV facultatif après contrôle et téléchargement ; aucun Blob dans Redux. 204 pas de JSON ; 202 ne confirme pas livraison. Aucun endpoint système CU39/D44.
## Types TypeScript
OpenAPI 3.1.2 v0.17 (SHA 2de9b27) source normative. Choix validé : générer types `paths`, `components`, `operations` (outil candidat openapi-typescript, version/compatibilité à contrôler) ; couche feature choisit les types de requête/réponse exacts, sans renommer clés françaises. Les types n'effectuent pas de validation runtime : garde ULID canonique, parsing Problem, vérification enveloppe/dates/decimal ; stratégie générateur de validateurs ouverte. strict, no any, unknown pour erreur, discriminants oneOf pour mouvements/frais/corrections ; champs null vs optionnels. Money/UnitCost restent string, format local par manipulation décimale exacte ; dates UTC string conservées à 6 décimales, Date uniquement pour présentation locale (perte microsecondes non réécrite). Aucune conversion Number des montants, pas de BigInt dans Redux. Pas de nouveau champ de transport (duree/taux/preuves provisoires API-12).
| Schéma | Type conceptuel | Remarque |
| --- | --- | --- |
| ULID | string nominale | ^[0-7][0-9A-HJKMNP-TV-Z]{25}$ |
| Money | string nominale | ^(0\|[1-9][0-9]{0,12})\.[0-9]{2}$ |
| UnitCost | string nominale | ^(0\|[1-9][0-9]{0,12})\.[0-9]{6}$ |
| UTC | string nominale | ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$ |
| Role | union littérale | GERANT, RECEPTIONNISTE, TECHNICIEN, GESTIONNAIRE_STOCK, CLIENT |
| Avancement | union littérale | RECU, ATTENTE_ACCORD_DIAGNOSTIC, DIAGNOSTIC, ATTENTE_DEVIS, ATTENTE_DECISION, ATTENTE_PIECES, PRET_TRAVAUX, EN_REPARATION, SUSPENDU, EN_TEST, A_RESTITUER, ANNULE, CLOTURE |
| ResultatTechnique | union littérale | NON_DETERMINE, SUCCES, ECHEC, NON_REALISE, INTERROMPU |
| OrigineAction | union littérale | MANUELLE, AUTOMATIQUE |
| DecisionAbandon | union littérale | EN_ATTENTE, ABANDON_CONFIRME, NON_CONFIRME |
| ChoixDevis | union littérale | ACCEPTE, REFUSE |
| EtatVersionDevis | union littérale | BROUILLON, SOUMIS, ACCEPTE, REFUSE, EXPIRE, REMPLACE |
| TypeLigneDevis | union littérale | PIECE, MAIN_OEUVRE, AUTRE |
| EtatIntervention | union littérale | PLANIFIEE, EN_COURS, SUSPENDUE, TERMINEE, ARRETEE |
| ResultatTest | union littérale | REUSSI, ECHOUE |
| TypeEvenementReservation | union littérale | RESERVATION, LIBERATION |
| TypeMouvementStock | union littérale | ENTREE, SORTIE, RETOUR, PERTE_EN_STOCK, PERTE_APRES_SORTIE, AJUSTEMENT_PLUS, AJUSTEMENT_MOINS |
| NatureFrais | union littérale | PIECE, MAIN_OEUVRE, EXTERNE, AUTRE |
| EtatFinancier | union littérale | NON_FINALISE, NON_FACTURABLE, A_REGLER, REGLE, DETTE_ABANDONNEE |
| ModePaiement | union littérale | ESPECES |
| TypeCorrection | union littérale | ANNULATION_ERREUR, REMBOURSEMENT |
| DecisionDette | union littérale | MAINTIEN, ABANDON_INTEGRAL |
| Login | objet exact | email, mot_de_passe |
| Inscription | objet exact | nom, prenom, email, mot_de_passe, telephone |
| Verification | objet exact | jeton |
| CompteInterne | objet exact | nom, prenom, email, mot_de_passe, role |
| ProfilInterne | objet exact | nom, prenom |
| Activite | objet exact | actif |
| ClientInput | objet exact | nom, prenom, telephone, email_contact |
| ClientPatch | objet exact | nom, prenom, telephone, email_contact |
| AppareilInput | objet exact | designation, marque, modele, numero_serie, client_id, categorie_id |
| AppareilPatch | objet exact | designation, marque, modele, numero_serie, categorie_id |
| DossierInput | objet exact | appareil_id, motif_depot |
| AffectationInput | objet exact | technicien_id |
| Motif | objet exact | motif |
| TarifInput | objet exact | montant |
| Consentement | objet exact | version_conditions, montant_presente |
| DiagnosticConclusion | objet exact | constats, conclusion |
| Investigation | objet exact | constats, conclusion_complementaire |
| LigneInput | objet exact | type, libelle, quantite, prix_unitaire, piece_id |
| BrouillonInput | objet exact | lignes |
| RevisionInput | objet exact | lignes, motif |
| RemiseInput | objet exact | remise |
| DecisionInput | objet exact | choix |
| ValiditeInput | objet exact | duree_validite_devis_jours |
| DemandeInput | objet exact | piece_id, quantite, motif |
| ReserveInput | objet exact | version_id |
| LiberationInput | objet exact | quantite, motif |
| PieceInput | objet exact | reference, designation, seuil_minimal |
| PiecePatch | objet exact | designation, seuil_minimal |
| Mouvement_ENTREE | objet exact | type, piece_id, quantite, cout_unitaire_entree, motif |
| Mouvement_SORTIE | objet exact | type, piece_id, quantite, reservation_id, intervention_id, dossier_id |
| Mouvement_RETOUR | objet exact | type, piece_id, quantite, sortie_origine_id, motif |
| Mouvement_PERTE_EN_STOCK | objet exact | type, piece_id, quantite, motif |
| Mouvement_PERTE_APRES_SORTIE | objet exact | type, piece_id, quantite, sortie_origine_id, motif |
| Mouvement_AJUSTEMENT_PLUS | objet exact | type, piece_id, quantite, cout_unitaire_entree, motif |
| Mouvement_AJUSTEMENT_MOINS | objet exact | type, piece_id, quantite, motif |
| MouvementInput | discriminated union | — |
| PlanInput | objet exact | version_id |
| InterventionFin | objet exact | operations_realisees, observations |
| TestInput | objet exact | libelle, resultat, observations |
| IssueInput | objet exact | resultat |
| PreuveRef | objet exact | reference |
| Frais_PIECE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, sortie_id, quantite_imputee |
| Frais_MAIN_OEUVRE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, duree_minutes, reference_taux_autorise |
| Frais_EXTERNE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, montant_declare |
| Frais_AUTRE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, montant_declare |
| FraisInput | discriminated union | — |
| RectificationInput | objet exact | motif, justificatifs |
| PaiementInput | objet exact | montant_recu, confirmation_encaissement |
| CorrectionErreur | objet exact | type, motif |
| RemboursementInput | objet exact | type, motif, decision_dette, confirmation_remboursement, preuve |
| CorrectionInput | discriminated union | — |
| RestitutionInput | objet exact | confirmation_remise |
| AbandonDecision | objet exact | decision, motif |
| Compte | objet exact | id, nom, prenom, email, role, actif, email_verifie_le |
| Client | objet exact | id, nom, prenom, telephone, email_contact, compte_verifie_actif |
| Categorie | objet exact | id, libelle |
| Appareil | objet exact | id, designation, marque, modele, numero_serie, client_id, categorie_id |
| Dossier | objet exact | id, reference, appareil_id, recu_le, avancement, resultat, technicien_id, motif_depot |
| DossierClient | objet exact | id, reference, recu_le, avancement, resultat, designation_appareil |
| Affectation | objet exact | dossier_id, technicien_id, affecte_le |
| Tarif | objet exact | categorie_id, montant, modifie_le |
| ConditionsDiagnostic | objet exact | dossier_id, montant_presente, version_conditions, accord_deja_donne |
| Accord | objet exact | id, dossier_id, montant_accepte, accepte_le, version_conditions |
| Diagnostic | objet exact | id, dossier_id, commence_le, realise_le, constats, conclusion |
| InvestigationResult | objet exact | diagnostic_id, survenu_le, constats, conclusion_complementaire |
| Ligne | objet exact | type, libelle, quantite, prix_unitaire, montant |
| Version | objet exact | id, devis_id, numero, etat, montant_diagnostic, remise, total, lignes, soumise_le, expire_le, decision, decide_le |
| Devis | objet exact | id, reference, version_en_vigueur, derniere_acceptee_id |
| DecisionResult | objet exact | version_id, choix, decide_le, avancement, reservation |
| Settings | objet exact | duree_validite_devis_jours, duree_reservation_secondes |
| Piece | objet exact | id, reference, designation, seuil_minimal, stock_physique, stock_reserve, stock_disponible, cump |
| PieceLimitée | objet exact | id, reference, designation |
| Demande | objet exact | id, piece_id, dossier_id, quantite, demandee_le |
| Reservation | objet exact | id, piece_id, dossier_id, version_id, quantite_initiale, quantite_restante, expire_le |
| ReservationResult | objet exact | dossier_id, avancement, resultat_reservation, reservations |
| Mouvement | objet exact | id, piece_id, type, quantite, cout_unitaire_historique, date_mouvement, sortie_origine_id, responsable_id, motif |
| Intervention | objet exact | id, dossier_id, version_id, etat, debut_le, fin_le, operations_realisees, observations |
| Test | objet exact | intervention_id, libelle, resultat, realise_le, observations |
| Frais | objet exact | id, nature, libelle, montant, dossier_id, version_id |
| Finance | objet exact | id, dossier_id, montant_final, solde_exigible, encaissement_net, dette_abandonnee, etat, finalise_le, rectification_possible |
| FinanceClient | objet exact | etat, montant_final, solde_exigible |
| Paiement | objet exact | id, montant, mode, encaisse_le, reference_recu, invalide_le |
| Correction | objet exact | id, paiement_id, type, montant, decision_dette, corrige_le, motif |
| Rectification | objet exact | id, ancien_montant, nouveau_montant, rectifie_le, motif |
| FinanceHistorique | objet exact | situation, paiements, corrections, rectifications |
| PortailDetail | objet exact | dossier, finance, devis_soumis, paiements |
| HistoriqueStatut | objet exact | avant, apres, resultat_avant, resultat_apres, survenu_le, origine, auteur_id, motif |
| Abandon | objet exact | dossier_id, decision, signale_le, decide_le |
| Restitution | objet exact | dossier_id, restitue_le, resultat_conserve, avancement |
| Annulation | objet exact | dossier_id, annule_le, resultat_au_moment, avancement |
| Dashboard | objet exact | dossiers_ouverts, succes_techniques, encaissement_net, dette_exigible |
| PageMeta | objet exact | page, per_page, total, last_page |
| Problem | objet exact | type, title, status, code, detail, instance, request_id, errors |
| TechnicienRef | objet exact | id, nom, prenom |
| AppareilClient | objet exact | id, designation, marque, modele, numero_serie, categorie_id |
| ProfilClient | objet exact | id, nom, prenom, telephone, email_contact |
| PaiementClient | objet exact | id, montant, mode, encaisse_le, reference_recu, invalide_le |

API-E93 : thunk candidat deleteUnusedPart, sans corps, ULID seul ; aucun retrait optimiste. Fulfilled 204 : invalider liste/détail et recharger liste autorisée, quitter le détail supprimé ; rejected 409 : conserver référence, afficher PART_DELETE_FORBIDDEN ; résultat réseau incertain : relire, pas de replay.



---

## Original file: `docs/04-architecture/frontend-design/05-hooks-composants-ui.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/05-hooks-composants-ui.md)

# Hooks, composants Bootstrap et états UI — FE-09/10
Les noms/props sont des contrats de conception, pas de code. Bootstrap Container/Row/Col, Navbar/Offcanvas, Table responsive, Form/Modal/Alert, Badge, Spinner, Button, Tabs visuels liés aux routes, Pagination. Assets logo SVG importé de src/assets ; icônes via assets SVG ou bibliothèque à valider ; aucune nouvelle bibliothèque imposée. Charte RepairFlow v1.1 et maquettes sont encore propositions : ne pas figer thème sombre ou nouvelle palette. Transition CSS sur affichage panneau, respecte prefers-reduced-motion ; focus visible, clavier, labels et aria-live, contraste testé ultérieurement. 360/768/1440 cibles UX, pas seuils techniques figés.
## Hooks proposés et réutilisations réelles prévues
| Hook | Entrées → sortie / responsabilité | Usages prévus |
| --- | --- | --- |
| useUrlFilters | schema de critères, defaults → critères normalisés, setFilter/reset/page ; URL source de vérité | MF-07, MF-12, MF-10, MF-05 (q seul), MF-17 (q seul) |
| useDebouncedValue | valeur, délai → valeur stabilisée ; 300 ms validés ; timer cleanup | MF-05, MF-07, MF-10, MF-17 |
| useAuthorizedRead | operation, queryKey, args, enabled → status/data/error/retry ; déclenche thunk lecture, abort obsolète | MF-04, MF-06, MF-09, MF-20, MF-24 |
| useCommand | thunk, resourceKey → execute, pending, error, unknown ; aucune relance auto ; commandes sans secret dans meta.arg | MF-08, MF-14, MF-18, MF-20, MF-22, MF-26 |
| useAppSelector/useAppDispatch | hooks React Redux typés | Tous domaines Redux ; ne pas compter seuls pour CT-14 |

Deux hooks fonctionnels minimum (useUrlFilters/useDebouncedValue) sont utilisés chacun sur plusieurs gabarits ; preuve par tests et code à venir. URL : q, avancement, technicien_id, resultat, page, per_page, sort. T : pas de filtre autre technicien ; resultat disponible. q debounce 300 ms validé, filtre select immédiat, changement filtre/tri/taille remet page 1. Normaliser URL (valeurs enum, ULID, nombres, liste blanche) ; ne pas envoyer critères invalides ; replace pour frappe, push pour changement explicite (à valider). Back/forward réhydrate local q et annule requête obsolète ; page par défaut 1, per_page 20/max100. Hors page, proposer retour page valide sans boucle. Filtres stock disponibilité MF17 non présents dans ListParts : utiliser vue alertes ListLowStock (Should), pas filtre global inventé. Requêtes q sur dossiers selon périmètre, recherche nom client condition ouverte.
## Composants / props
| Composant | Props candidates | Règle |
| --- | --- | --- |
| InternalLayout / PortalLayout | userSummary, navigation, onLogout, Outlet | Aucun accès API implicite par onglet caché |
| SearchField | value,onChange,disabled,label | Contrôlé, accessible |
| FilterBar | criteria,onChange,onReset,allowedOptions | N’affiche que filtres supportés |
| DataTable<Row> | rows,columns,rowKey,renderActions,sort,onSort | Clé ULID si disponible, parent+index lecture append-only sans action par index |
| DataState<T> | status,data,error,onRetry,isFiltered,stale | Empty ≠ 404, error ≠ empty |
| PaginationBar | meta,onPage,onPerPage | Total serveur uniquement |
| FormField | id,label,value,onChange,error,required | Associer aide/erreur et focus |
| ConfirmDialog | title,description,confirmed,onConfirm,pending,onCancel | Confirmation physique locale distincte, verrou pending |
| CaseHeader/StateSummary | caseSummary,progress,result,finance?,delivery? | 4 dimensions indépendantes ; absent = inconnu, pas de valeur inventée |
| ActionPanel | actions,onAction,pendingByKey | Règles de visibilité non autoritaires, fail closed |
| MoneyDisplay | amount:string\|null,currency=MAD | null non finalisé ≠ 0.00 ; préserver exactitude |
| QuoteEditor | version,lines,onChange,onSubmit,canEdit,canDiscount | Brouillon local ; soumise figée |
| StockSummary | piece | Disponible serveur, pas de CUMP calculé comme vérité |
| DocumentLink | href contrôlé, label, accessibleState | Même origine ; aucune preuve privée en HTML injecté |
| ProblemAlert | problem,onRetryRead | Message clair, request_id non sensible |

## Quatre états sur chaque écran chargé
| État | Comportement |
|---|---|
| Loading initial | skeleton/spinner ; aria-busy ; pas de placeholder chiffré fictif |
| Error | ProblemAlert, retry GET seulement, préserver URL ; sous-section indépendante si erreur secondaire |
| Empty | absence initiale vs critères sans résultat ; reset filtre et création seulement si permise |
| Filled | données réelles, actions contextuelles et meta ; refresh non bloquant avec mention stale |
Les formulaires publics 01/02 sont prêts/pending/error/success, pas de faux tableau vide ; 03 charge session, attente vérification n'est pas un échec. Détails : 404 distinct de sous-collection vide. 27 gabarits héritent DataState, les listes/détails disposent d'un état par lecture ; les dialogues possèdent pending/error/success/unknown. Aucun succès annoncé avant commit. Geste physique avec perte réseau : "Résultat non confirmé", lecture autorisée, rapprochement humain 4.8, pas de répétition. Rechargement ne confirme pas geste. Focus au premier champ invalide, restore focus dialogue, respect reduced-motion.

FE-11 : ConfirmDialog pour API-E93, G/S ; message de refus et conservation de la référence, aucun succès avant 204. Aucun bouton ne garantit l’admissibilité SQL.



---

## Original file: `docs/04-architecture/frontend-design/06-traceabilite.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/06-traceabilite.md)

# Traçabilité écrans ↔ CU ↔ API — v0.17

Les liens UX viennent de la matrice CU↔WF v0.4, un MF par WF. Les opérations sont reprises de la spécification v0.17 ; la relation écran/opération peut servir de lecture d’appui et n’étend jamais le rôle. CU-39 interne et CU-40 facultatif.

| CU | Gabarits source | Opérations exactes v0.17 | Écrans d’usage API proposés |
| --- | --- | --- | --- |
| CU-01 | MF-01 | API-E01 InitializeCsrf; API-E02 Authenticate; API-E03 EndSession; API-E04 GetSession | MF-01, MF-02, MF-03 |
| CU-02 | MF-02 | API-E05 RegisterClient | MF-02 |
| CU-03 | MF-03 | API-E06 VerifyEmail; API-E07 ResendVerificationEmail | MF-03 |
| CU-04 | MF-10 | API-E08 ListAccounts; API-E09 CreateInternalAccount; API-E10 GetAccount; API-E11 UpdateInternalProfile; API-E12 SetAccountActivity | MF-10 |
| CU-05 | MF-05, MF-06 | API-E13 ListClients; API-E14 CreateClient; API-E15 GetClient; API-E16 UpdateClient; API-E85 DeleteUnlinkedClient | MF-05, MF-06, MF-08 |
| CU-06 | MF-06 | API-E17 ListCategories; API-E18 ListDevices; API-E19 CreateDevice; API-E20 GetDevice; API-E21 UpdateDevice | MF-06, MF-08, MF-11 |
| CU-07 | MF-08 | API-E23 OpenRepairCase | MF-08 |
| CU-08 | MF-07, MF-09, MF-12 | API-E22 ListRepairCases; API-E24 GetRepairCase | MF-04, MF-07, MF-09, MF-12, MF-22 |
| CU-09 | MF-08, MF-09 | API-E25 AssignTechnician; API-E86 ListAssignableTechnicians | MF-07, MF-08, MF-09 |
| CU-10 | MF-11 | API-E17 ListCategories; API-E26 GetDiagnosticTariff; API-E27 SetDiagnosticTariff | MF-06, MF-11 |
| CU-11 | MF-09, MF-25 | API-E28 ReadDiagnosticTermsStaff; API-E29 ReadDiagnosticTerms; API-E30 AcceptDiagnosticTerms; API-E92 GetOwnDiagnosticConsent | MF-09, MF-24, MF-25 |
| CU-12 | MF-13 | API-E31 GetDiagnostic; API-E32 StartDiagnostic; API-E33 CompleteDiagnostic; API-E34 AppendInvestigation | MF-13 |
| CU-13 | MF-14 | API-E35 GetQuote; API-E36 CreateQuoteDraft; API-E37 UpdateQuoteDraft; API-E87 ListQuoteVersions; API-E88 GetQuoteVersion | MF-14, MF-27 |
| CU-14 | MF-14 | API-E35 GetQuote; API-E38 SubmitQuote | MF-14 |
| CU-15 | MF-26, MF-19 | API-E39 DecideQuote | MF-26 |
| CU-16 | MF-26 | API-E39 DecideQuote | MF-26 |
| CU-17 | MF-14 | API-E35 GetQuote; API-E40 ReviseQuote; API-E87 ListQuoteVersions; API-E88 GetQuoteVersion | MF-14, MF-27 |
| CU-18 | MF-11 | API-E41 GetWorkshopSettings; API-E42 SetQuoteValidity | MF-11 |
| CU-19 | MF-14 | API-E43 ApplyQuoteDiscount | MF-14 |
| CU-20 | MF-15, MF-19 | API-E44 ListPartsForRequest; API-E45 RequestParts | MF-15 |
| CU-21 | MF-19 | API-E46 ListPartRequests; API-E47 ListReservations; API-E48 ReserveRemainingParts | MF-19 |
| CU-22 | MF-19 | API-E49 ReleaseReservations | MF-19 |
| CU-23 | MF-17 | API-E50 ListParts; API-E51 CreatePart; API-E52 GetPart; API-E53 UpdatePart; API-E93 DeleteUnusedPart | MF-17, MF-18, MF-19 |
| CU-24 | MF-18 | API-E54 RecordStockMovement | MF-18, MF-19 |
| CU-25 | MF-17, MF-18 | API-E55 ListLowStock | MF-17, MF-18 |
| CU-26 | MF-15 | API-E56 ListInterventions; API-E57 PlanIntervention; API-E58 StartIntervention; API-E59 SuspendIntervention; API-E60 ResumeIntervention; API-E61 CompleteIntervention | MF-15, MF-16 |
| CU-27 | MF-16 | API-E62 RecordTechnicalTest; API-E63 DetermineTechnicalOutcome | MF-16 |
| CU-28 | MF-20 | API-E64 RecordActualExpense; API-E65 ListActualExpenses | MF-20 |
| CU-29 | MF-09, MF-20, MF-21 | API-E66 FinishWithoutRepair; API-E67 FinalizeAmount; API-E68 RectifyAmount | MF-09, MF-20, MF-21 |
| CU-30 | MF-20 | API-E69 RecordCashPayment | MF-20 |
| CU-31 | MF-21 | API-E70 CorrectPayment | MF-21 |
| CU-32 | MF-21 | API-E71 GetFinancialHistory | MF-20, MF-21, MF-22, MF-27 |
| CU-33 | MF-22 | API-E72 ReturnDevice | MF-22 |
| CU-34 | MF-23, MF-24 | API-E92 GetOwnDiagnosticConsent; API-E73 ListOwnCases; API-E74 GetClientPortal; API-E75 ListOwnSubmittedVersions; API-E89 GetOwnProfile; API-E90 ListOwnDevices; API-E91 ListOwnPayments | MF-23, MF-24, MF-25, MF-26, MF-27 |
| CU-35 | MF-14, MF-27 | API-E87 ListQuoteVersions; API-E75 ListOwnSubmittedVersions; API-E76 GetPrintableQuote; API-E77 GetReceipt; API-E88 GetQuoteVersion; API-E91 ListOwnPayments | MF-14, MF-24, MF-26, MF-27 |
| CU-36 | MF-04 | API-E78 GetDashboard | MF-04 |
| CU-37 | MF-07, MF-12 | API-E22 ListRepairCases | MF-04, MF-07, MF-12 |
| CU-38 | MF-09, MF-18, MF-21 | API-E80 GetStockHistory; API-E79 GetCaseHistory | MF-09, MF-18 |
| CU-39 | MF-24 | Job interne CU39 (facultatif) | MF-24 (information seulement, pas d’API) |
| CU-40 | MF-04 | API-E81 ExportAuthorizedData | MF-04 |
| CU-41 | MF-09 | API-E82 SignalAbandon; API-E83 DecideAbandon | MF-09 |
| CU-42 | MF-09 | API-E84 CancelRepairCase | MF-09 |

## Matrice inverse écran → endpoints
| MF | Écran | Opérations API-E | CU UX |
| --- | --- | --- | --- |
| MF-01 | Connexion | API-E01 InitializeCsrf, API-E02 Authenticate, API-E04 GetSession, API-E03 EndSession | CU-01 |
| MF-02 | Inscription | API-E01 InitializeCsrf, API-E05 RegisterClient | CU-02 |
| MF-03 | Vérification | API-E04 GetSession, API-E06 VerifyEmail, API-E07 ResendVerificationEmail | CU-03 |
| MF-04 | Tableau de bord | API-E78 GetDashboard, API-E22 ListRepairCases, API-E81 ExportAuthorizedData | CU-36, CU-40 |
| MF-05 | Clients | API-E13 ListClients, API-E14 CreateClient, API-E16 UpdateClient, API-E85 DeleteUnlinkedClient, API-E15 GetClient | CU-05 |
| MF-06 | Fiche client et appareils | API-E15 GetClient, API-E16 UpdateClient, API-E85 DeleteUnlinkedClient, API-E18 ListDevices, API-E17 ListCategories, API-E19 CreateDevice, API-E20 GetDevice, API-E21 UpdateDevice | CU-05, CU-06 |
| MF-07 | Liste des dossiers | API-E22 ListRepairCases, API-E86 ListAssignableTechnicians | CU-08, CU-37 |
| MF-08 | Nouveau dossier | API-E13 ListClients, API-E18 ListDevices, API-E23 OpenRepairCase, API-E86 ListAssignableTechnicians, API-E25 AssignTechnician | CU-07, CU-09 |
| MF-09 | Workspace dossier | API-E24 GetRepairCase, API-E86 ListAssignableTechnicians, API-E25 AssignTechnician, API-E28 ReadDiagnosticTermsStaff, API-E79 GetCaseHistory, API-E66 FinishWithoutRepair, API-E82 SignalAbandon, API-E83 DecideAbandon, API-E84 CancelRepairCase | CU-08, CU-09, CU-11, CU-29, CU-38, CU-41, CU-42 |
| MF-10 | Comptes | API-E08 ListAccounts, API-E09 CreateInternalAccount, API-E10 GetAccount, API-E11 UpdateInternalProfile, API-E12 SetAccountActivity | CU-04 |
| MF-11 | Paramètres et tarifs | API-E17 ListCategories, API-E26 GetDiagnosticTariff, API-E27 SetDiagnosticTariff, API-E41 GetWorkshopSettings, API-E42 SetQuoteValidity | CU-10, CU-18 |
| MF-12 | Mes dossiers | API-E22 ListRepairCases | CU-08, CU-37 |
| MF-13 | Diagnostic | API-E31 GetDiagnostic, API-E32 StartDiagnostic, API-E33 CompleteDiagnostic, API-E34 AppendInvestigation | CU-12 |
| MF-14 | Devis et versions | API-E35 GetQuote, API-E36 CreateQuoteDraft, API-E37 UpdateQuoteDraft, API-E38 SubmitQuote, API-E40 ReviseQuote, API-E87 ListQuoteVersions, API-E88 GetQuoteVersion, API-E43 ApplyQuoteDiscount, API-E76 GetPrintableQuote | CU-13, CU-14, CU-17, CU-19, CU-35 |
| MF-15 | Interventions | API-E56 ListInterventions, API-E57 PlanIntervention, API-E58 StartIntervention, API-E59 SuspendIntervention, API-E60 ResumeIntervention, API-E61 CompleteIntervention, API-E44 ListPartsForRequest, API-E45 RequestParts | CU-20, CU-26 |
| MF-16 | Tests | API-E56 ListInterventions, API-E62 RecordTechnicalTest, API-E63 DetermineTechnicalOutcome | CU-27 |
| MF-17 | Pièces | API-E50 ListParts, API-E51 CreatePart, API-E52 GetPart, API-E53 UpdatePart, API-E93 DeleteUnusedPart, API-E55 ListLowStock | CU-23, CU-25 |
| MF-18 | Pièce / mouvements | API-E93 DeleteUnusedPart, API-E52 GetPart, API-E80 GetStockHistory, API-E54 RecordStockMovement, API-E55 ListLowStock | CU-23, CU-24, CU-25, CU-38 |
| MF-19 | Demandes / réservations | API-E46 ListPartRequests, API-E47 ListReservations, API-E50 ListParts, API-E48 ReserveRemainingParts, API-E49 ReleaseReservations, API-E54 RecordStockMovement | CU-20, CU-21, CU-22 |
| MF-20 | Situation financière | API-E71 GetFinancialHistory, API-E65 ListActualExpenses, API-E64 RecordActualExpense, API-E67 FinalizeAmount, API-E66 FinishWithoutRepair, API-E69 RecordCashPayment | CU-28, CU-29, CU-30 |
| MF-21 | Corrections | API-E71 GetFinancialHistory, API-E68 RectifyAmount, API-E70 CorrectPayment | CU-29, CU-31, CU-32 |
| MF-22 | Restitution | API-E24 GetRepairCase, API-E71 GetFinancialHistory, API-E72 ReturnDevice | CU-33 |
| MF-23 | Accueil / appareils client | API-E89 GetOwnProfile, API-E90 ListOwnDevices, API-E73 ListOwnCases | CU-34 |
| MF-24 | Suivi client | API-E74 GetClientPortal, API-E75 ListOwnSubmittedVersions, API-E91 ListOwnPayments, API-E92 GetOwnDiagnosticConsent | CU-34, CU-39 |
| MF-25 | Accord diagnostic | API-E29 ReadDiagnosticTerms, API-E92 GetOwnDiagnosticConsent, API-E30 AcceptDiagnosticTerms | CU-11 |
| MF-26 | Décision devis | API-E74 GetClientPortal, API-E75 ListOwnSubmittedVersions, API-E39 DecideQuote | CU-15, CU-16 |
| MF-27 | Documents | API-E75 ListOwnSubmittedVersions, API-E91 ListOwnPayments, API-E87 ListQuoteVersions, API-E71 GetFinancialHistory, API-E76 GetPrintableQuote, API-E77 GetReceipt | CU-35 |

## Traçabilité académique
| CT | Conception / preuve future |
|---|---|
| 01–02 | 93 opérations HTTP du contrat Laravel ; clients, appareils, dossiers, pièces et relations MPD |
| 03 | Clients CRUD conditionnel existant ; pièces DELETE conditionnel API-E93 validé FE-11 ; preuve CRUD à exécuter |
| 04 | Dossier actif unique, paiement montant exact, devis figé, stock insuffisant/invalidité : messages Problem |
| 05–07 | 13 slices, configureStore, Provider et hooks Redux, thunks trois phases |
| 08–09 | createSelector externe, queryArgs + projection ; conformité filtre via selector à confirmer FE-O02 |
| 10–11 | Routes v6, Outlet, useParams, guards, path=* ; tests deep link |
| 12–14 | Bootstrap, animation et assets, hooks réutilisés |
| 15–16 | scénarios proposés (07-ecarts-tests.md) ; quatre états par lecture |
| 17–18 | Dashboard KPI01–04 calculés serveur (périodes O12), q + avancement + technicien_id ou resultat dans URL |
| 19–20 | 5 rôles, Apache fallback F5, aucune preuve déploiement |
| 21–26 | Git, README, conception 3–6 pages (état JS et tableau inclus ici), équipe et bilan à finaliser phases 6/10 ; aucun droit d'individualisation présumé |

FE-11 : API-E93 couvre CU-23 / EF-17 / CA-17 / RG05/RG26 / CT-03 ; FET-11 complété par cas 204/409/403/404 ; tests serveur à spécifier. T41 concerne une libération de réservation et ne couvre pas cette suppression. Aucun test exécuté.



---

## Original file: `docs/04-architecture/frontend-design/07-ecarts-tests.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/07-ecarts-tests.md)

# Écarts, préconditions et tests — v0.17
FE-01–12 validées ; seul API-E93 modifie OpenAPI. MPD, rôles et maquettes inchangés.
| ID | Constat sourcé | Traitement proposé / statut |
| --- | --- | --- |
| FE-O01 | CT-03 : deux CRUD complets ; CU-23 permet suppression sans historique. | Résolu contractuellement FE-11 : API-E93 DELETE /api/v1/parts/{part}, G/S actifs ; 204 sans dépendance/historique et compteurs nuls, 409 sinon ; RESTRICT et contrôle atomique. Preuve CRUD réelle reste à produire. |
| FE-O02 | CT-09 filtre via selector vs API-07 pagination serveur. | Approche selector queryArgs + projection ; faire valider conformité pédagogique. Option jeu de référence borné complet autorisé et filtrage local réel sans liste dérivée ; aucune nouvelle route sans validation. |
| FE-O03 | MF-09/13/15/16 : état financier/restitution, accord préalable T, conditions et tests requis visibles ; Dossier et Diagnostic/Intervention ne contiennent pas toutes ces projections. Aucun GET tests dédié. | Ne pas appeler finance ou devis G/R avec T. Ajouter/adapter projections minimales autorisées ou masquer inconnu ; catalogue de tests par catégorie et lecture historique à décider 4.7/4.8. Pas de fausse checklist ni permissions ajoutées. |
| FE-O04 | MF-07 affiche appareil/client/technicien libellés ; Dossier ne fournit que ids ; T ne peut lire clients/devices/accounts. | G/R jointures via reads autorisées lorsque possible ; T projection minimale à préciser. Éviter N+1 et fuite identité ; afficher références disponibles seulement. |
| FE-O05 | MF-11 durée réserve visible ; Settings contient durée mais aucun PATCH réserve ; ListCategories G/R. | Lecture seule tant que D44 non détaillée ; pas de commande système publique. |
| FE-O06 | MF-17 filtre disponibilité non présent dans ListParts ; MF-19 lot besoin/disponible/validité à calculer serveur, pas de projection lot complète. | Utiliser ListLowStock (Should) séparé, q pour catalogue ; disponibilité jointe sur références autorisées, ne pas déclarer réservable depuis page partielle ; précontrôle transactionnel serveur seul. |
| FE-O07 | MF-20/21/22 base de calcul et checklist, Finance ne retourne pas base_calcul ni preuve/temps détaillés ; précontrôle dédié absent. | Afficher montants et flags reçus, relecture autorisée avant geste ; projections de preuve, précontrôle/rapprochement D38/D43/4.7–4.8 ouverts. Ne pas créer d’endpoint preview fictif. |
| FE-O08 | MF-23/24/27 lien appareil-dossier, chronologie, documents globaux et navigation Mes devis/Documents ; DossierClient sans appareil_id, PortailDetail sans chronologie complète, pas de GET global docs. | Parcours par dossier ; pas de jointure par désignation ; liens/chronologie seulement si projection supportée ; nouvelles projections/variantes à valider. |
| FE-O09 | MF-26 ListOwnSubmittedVersions paginée ; GET version générique G/R uniquement. | Trouver version parmi pages own autorisées ou devis_soumis courant ; si inaccessible, afficher choix version depuis liste, pas de GET staff. Endpoint own detail éventuel à valider ; ne pas déclarer 404 définitif sur seule page. |
| FE-O10 | MF-04 Dashboard contient 4 KPI calculés, périodes O12 et données récentes distinctes ; export CSV facultatif. | ListRepairCases pour récents avec page bornée et tri ; KPI serveur, période non figée ; export uniquement G et si réalisé. |
| FE-O11 | Maquettes statiques ; variantes mobiles, dialogs, permissions et états non exhaustifs. | Conception UI phase 5 à poursuivre, composants et props candidats, aucun pixel-perfect/validation UX implicite. |
| FE-O12 | Appareils liste globale présente navigation mais pas gabarit autonome ; droits de lecture historique/compte lié et changement email ouverts. | Réutiliser MF06 et documenter variantes ; ne pas élargir rôle ni permettre rattachement historique. Sécurité 4.7. |

## Tests candidats (Vitest + RTL ; Playwright ensuite AT-14)
Les identifiants FET sont locaux à cette conception, pas de nouveaux T officiels. Les tests API/transactions restent côté backend.
| ID | Scénario | Attendu |
| --- | --- | --- |
| FET-01 | Thunk lecture pending → fulfilled → rejected / réseau | Skeleton, données, message retry GET ; aucun tableau vide mensonger |
| FET-02 | URL q + avancement + technicien_id, back/F5 | Selector args canonique, page reset, per_page 20, requête stable |
| FET-03 | Réponses lectures A puis B dans ordre inverse | A ne remplace pas B ; abort distingué, requestId et epoch |
| FET-04 | Session unknown → G/R/T/S/C/non vérifié | Attente puis garde de rôle, no flash privé ; C non vérifié hors portail |
| FET-05 | 401/logout pendant GET | Purge, réponse tardive ignorée ; pas de fuite sur nouvel utilisateur |
| FET-06 | 404 confidentiel/403/422/419 | Message adapté et aucune navigation vers ressource protégée ; erreurs champs |
| FET-07 | Double clic paiement / réseau incertain | Un seul appel ; unknown et relecture, aucun replay |
| FET-08 | Devis soumis, remise R, décision client expirée | Pas d’édition, pas de bouton remise R, 409 explicite |
| FET-09 | Accord accepté mais réserve insuffisante 201 | Succès décision + ATTENTE_PIECES, pas d’erreur fictive |
| FET-10 | Money null vs 0.00 et précision | NON_FINALISE distinct, chaînes exactes, pas d’arrondi JS |
| FET-11 | Client et pièce DELETE : 204 admissible, 409 historique/dépendance/stock non nul ; 403/404 | Pas de suppression optimiste ; relecture après 204 ; référence conservée et message clair en 409 |
| FET-12 | Empty initial vs filtré ; 404 détail | CTA permis vs reset filtre, 404 distinct |
| FET-13 | useUrlFilters/useDebouncedValue sur ≥2 écrans | Réutilisation réelle, timer cleanup, back/forward |
| FET-14 | KPI et pagination | 4 KPI backend affichés, total serveur, aucun agrégat page |
| FET-15 | Route imbriquée/404/F5 en déploiement | Outlet et useParams ; fallback SPA uniquement, API JSON préservée |
| FET-16 | Modal clavier/erreur/confirmation | Focus, aria-live, disabled pending, confirmation non persistée |

6 tests minimum doivent réellement passer (CT-15) ; aucun exécuté. Soutenance : deux rôles, CRUD complet, refus, filtres URL copiée, KPI vérifié, serveur arrêté, F5, Redux DevTools time travel sans rejouer mutations réseau ; données fictives. Ne pas confondre tests mockés UI avec preuve d’intégrité serveur. Les 100 T du référentiel sont inchangés.

Complément FET-05/FET-06 : vérifier l'absence de mots de passe et jetons dans Redux, DevTools, meta.arg et journaux, y compris création de compte interne (API-E09) ; aucune session gérant remplacée. Aucun nouveau numéro FET.

## Consolidation sécurité v0.18
[SEC-01–12](../security-design/10-security-decisions.md) valident les principes session, confidentialité et preuve ; FE-O02–12, CT-09, variantes et droits fins restent ouverts. FET-05/06 à articuler avec [SEC-T](../security-design/08-security-tests.md) ; aucun nouveau FET ni extension API.



---

## Original file: `docs/04-architecture/frontend-design/08-arbitrages.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/08-arbitrages.md)

# Registre FE — décisions validées v0.17

Validation explicite le 8 décembre 2026. D, D38, AT, AG, BD, BK et API-01–12 préservés.

| ID | Décision validée |
| --- | --- |
| FE-01 | Feature-based app/features/shared ; 13 slices et documents transversal |
| FE-02 | Routes SPA anglaises, /app et /portal, workspace imbriqué |
| FE-03 | Guards session/rôle/vérification, Laravel reste autorité |
| FE-04 | 13 slices, cache brut par requête et projection ; URL/local/calculé distincts |
| FE-05 | createAsyncThunk, requestId/epoch, invalidation ciblée, aucun optimisme métier |
| FE-06 | Sélecteurs mémorisés, critères URL et filtrage serveur ; conformité CT-09 à confirmer |
| FE-07 | Client même origine, Sanctum, Problem Details, aucun replay automatique des mutations |
| FE-08 | Types générés depuis OpenAPI, Axios et thunks explicites |
| FE-09 | Hooks réutilisables et debounce 300 ms |
| FE-10 | Bootstrap, quatre états UI, accessibilité et responsive ; charte encore à valider |
| FE-11 | Valider la proposition DELETE conditionnel des pièces et traiter les autres écarts séparément |
| FE-12 | Vitest/RTL, 16 scénarios candidats, Playwright ensuite ; KPI serveur |

FE-11 : API-E93 DeleteUnusedPart, seul complément approuvé ; FE-O01 résolu contractuellement. FE-O02–12, CT-09, charte, variantes UX, preuve des tests, D44, sécurité, droits fins, représentation D38, cache/timeout, O11/O12 restent ouverts. Noms des composants/thunks et props indicatifs ; aucun fichier applicatif ni test exécuté.



---

## Original file: `docs/04-architecture/frontend-design/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/README.md)

# RepairWorkshop — phase 4.6 frontend (v0.17)
Base officielle [v0.16](https://github.com/MOuhhaje/RepairWorkshop/tree/d25a73066053d248e16ecb8427cc8684e8b4ae6d); 113 décisions antérieures conservées ; 12 FE validées (125 au total). Décisions FE-01–12 validées ; documentation uniquement, aucun code applicatif, installation ou migration. 27 MF haute fidélité statiques, 42 CU, 93 opérations, 74 chemins, 118 schémas et 17 enums. 13 slices et 12 décisions FE validées. 4 diagrammes (PlantUML + SVG Graphviz).
## Documents
- [01-architecture.md](01-architecture.md)
- [02-routes-ecrans.md](02-routes-ecrans.md)
- [03-redux-et-selecteurs.md](03-redux-et-selecteurs.md)
- [04-thunks-api.md](04-thunks-api.md)
- [05-hooks-composants-ui.md](05-hooks-composants-ui.md)
- [06-traceabilite.md](06-traceabilite.md)
- [07-ecarts-tests.md](07-ecarts-tests.md)
- [08-arbitrages.md](08-arbitrages.md)

## Diagrammes
- DFE-01 : [Architecture feature-based (SVG)](diagrams/DFE-01.svg) · [PlantUML](diagrams/DFE-01.puml)
- DFE-02 : [Arbre des routes et guards (SVG)](diagrams/DFE-02.svg) · [PlantUML](diagrams/DFE-02.puml)
- DFE-03 : [Flux Redux / URL et asynchronisme (SVG)](diagrams/DFE-03.svg) · [PlantUML](diagrams/DFE-03.puml)
- DFE-04 : [Session et commandes critiques (SVG)](diagrams/DFE-04.svg) · [PlantUML](diagrams/DFE-04.puml)
## Sources directement relues
- Cahier des charges OFPPT M204/C12, pages 1–4, sections 2, 4.1, 5.2 : obligations académiques (fichier PDF du projet).
- [OpenAPI](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/04-architecture/api-design/openapi.yaml) SHA Git blob dd1df4acdd3c939f42cd690d428f9138ccdf1aa7 vérifié sur copie locale ; [conventions](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/04-architecture/api-design/02-conventions-contrats.md).
- [Inventaire](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/03-screen-inventory.md), [matrice UX](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/05-traceability-matrix.md), [galerie MF](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/mockups/README.md), contenu textuel des 27 SVG inspecté, [états UI](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/06-ui-states-responsive.md).
- [Organisation du dépôt](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/04-architecture/07-repository-organization.md), [CT](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/02-requirements/03-technical-constraints.md), [CU23](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/03-uml/use-case-specifications/05-stock.md), [KPI et MVP](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/02-requirements/07-mvp-scope.md).
- Références techniques : https://reactrouter.com/6.30.3 ; https://redux-toolkit.js.org/api/createAsyncThunk ; https://redux-toolkit.js.org/api/createSelector ; https://laravel.com/docs/13.x/sanctum .
## Contrôles
Empreinte Git OpenAPI exacte ; 93 operationId uniques, chaque opération associée à un domaine et au moins un écran, 27 MF, 42 CU (CU39 interne), 118 schémas recensés, sources et SVG générés à partir des mêmes nœuds/arcs, XML valide. Pas de compilation PlantUML, ni contrôle visuel exhaustif des maquettes, ni exécution React/Redux, génération de types TS ou test HTTP. Les exemples de props et état JS sont documentaires, non implémentés. FE-O01 résolu au niveau du contrat ; FE-O02–12 restent ouverts. L’archive ne remplace pas le document académique final 3–6 pages.

## Consolidation v0.17
Contrat source [OpenAPI v0.17](../api-design/openapi.yaml), empreinte Git 2de9b2753f422f16f1e8d3a732a274bc3ab72991. FE-11 ajoute API-E93 au chemin existant, 85 thunks candidats et 8 transports dédiés ; 93 opérations/74 chemins, 118 schémas, 42 CU, 27 MF. FET-11 complété, 16 scénarios conservés. CT-09 et FE-O02–12 non résolus ; maquettes et charte non approuvées.

Le catalogue exclut explicitement API-E09 (CompteInterne contient mot_de_passe) des arguments des thunks ; ceci applique la politique de non-sérialisation des secrets déjà retenue, sans modification OpenAPI.

### Portée des diagrammes consolidés
DFE-01 à DFE-04 : version v0.17, schémas de conception et non preuve d’implémentation. DFE-03 représente les thunks sans secrets ; les huit transports dédiés décrits dans [04-thunks-api.md](04-thunks-api.md) restent hors de ce flux Redux. DFE-04 représente les commandes via thunk ou adaptateur local selon le contrat ; les règles de purge, de confirmation et de non-rejeu restent identiques. CT-09 reste à confirmer.



---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-01.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DFE-01 — Architecture feature-based — v0.17
component "React pages / composants" as UI
component "app / router + store" as APP
component "features (13 domaines)" as F
component "shared / api + hooks + types" as S
component "Axios même origine" as A
component "Laravel API v0.17" as API
component "assets / styles Bootstrap" as AS
APP --> F : compose
APP --> S : utilise
F --> UI : pages
F --> S : contrats
UI --> AS : présentation
S --> A : transport
A --> API : HTTP
@enduml
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-01.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="1107pt" height="167pt"
 viewBox="0.00 0.00 1107.00 167.00" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 149)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-149 1089,-149 1089,18 -18,18"/>
<text text-anchor="middle" x="535.5" y="-115.8" font-family="DejaVu Sans" font-size="14.00">DFE&#45;01 — Architecture feature&#45;based — v0.17</text>
<!-- UI -->
<g id="node1" class="node">
<title>UI</title>
<path fill="#eef4f7" stroke="#46657b" d="M606.5,-108C606.5,-108 467.5,-108 467.5,-108 461.5,-108 455.5,-102 455.5,-96 455.5,-96 455.5,-84 455.5,-84 455.5,-78 461.5,-72 467.5,-72 467.5,-72 606.5,-72 606.5,-72 612.5,-72 618.5,-78 618.5,-84 618.5,-84 618.5,-96 618.5,-96 618.5,-102 612.5,-108 606.5,-108"/>
<text text-anchor="middle" x="537" y="-87.2" font-family="DejaVu Sans" font-size="11.00">React pages / composants</text>
</g>
<!-- AS -->
<g id="node7" class="node">
<title>AS</title>
<path fill="#eef4f7" stroke="#46657b" d="M875,-108C875,-108 744,-108 744,-108 738,-108 732,-102 732,-96 732,-96 732,-84 732,-84 732,-78 738,-72 744,-72 744,-72 875,-72 875,-72 881,-72 887,-78 887,-84 887,-84 887,-96 887,-96 887,-102 881,-108 875,-108"/>
<text text-anchor="middle" x="809.5" y="-87.2" font-family="DejaVu Sans" font-size="11.00">assets / styles Bootstrap</text>
</g>
<!-- UI&#45;&gt;AS -->
<g id="edge5" class="edge">
<title>UI&#45;&gt;AS</title>
<path fill="none" stroke="#566f81" d="M618.79,-90C651.24,-90 688.71,-90 721.74,-90"/>
<polygon fill="#566f81" stroke="#566f81" points="721.83,-93.5 731.83,-90 721.83,-86.5 721.83,-93.5"/>
<text text-anchor="middle" x="679" y="-92.8" font-family="DejaVu Sans" font-size="9.00">présentation</text>
</g>
<!-- APP -->
<g id="node2" class="node">
<title>APP</title>
<path fill="#eef4f7" stroke="#46657b" d="M115,-49C115,-49 12,-49 12,-49 6,-49 0,-43 0,-37 0,-37 0,-25 0,-25 0,-19 6,-13 12,-13 12,-13 115,-13 115,-13 121,-13 127,-19 127,-25 127,-25 127,-37 127,-37 127,-43 121,-49 115,-49"/>
<text text-anchor="middle" x="63.5" y="-28.2" font-family="DejaVu Sans" font-size="11.00">app / router + store</text>
</g>
<!-- F -->
<g id="node3" class="node">
<title>F</title>
<path fill="#eef4f7" stroke="#46657b" d="M350,-78C350,-78 228,-78 228,-78 222,-78 216,-72 216,-66 216,-66 216,-54 216,-54 216,-48 222,-42 228,-42 228,-42 350,-42 350,-42 356,-42 362,-48 362,-54 362,-54 362,-66 362,-66 362,-72 356,-78 350,-78"/>
<text text-anchor="middle" x="289" y="-57.2" font-family="DejaVu Sans" font-size="11.00">features (13 domaines)</text>
</g>
<!-- APP&#45;&gt;F -->
<g id="edge1" class="edge">
<title>APP&#45;&gt;F</title>
<path fill="none" stroke="#566f81" d="M127.05,-39.12C151.45,-42.28 179.76,-45.96 205.77,-49.33"/>
<polygon fill="#566f81" stroke="#566f81" points="205.62,-52.84 215.99,-50.66 206.52,-45.9 205.62,-52.84"/>
<text text-anchor="middle" x="171.5" y="-49.8" font-family="DejaVu Sans" font-size="9.00">compose</text>
</g>
<!-- S -->
<g id="node4" class="node">
<title>S</title>
<path fill="#eef4f7" stroke="#46657b" d="M614,-36C614,-36 460,-36 460,-36 454,-36 448,-30 448,-24 448,-24 448,-12 448,-12 448,-6 454,0 460,0 460,0 614,0 614,0 620,0 626,-6 626,-12 626,-12 626,-24 626,-24 626,-30 620,-36 614,-36"/>
<text text-anchor="middle" x="537" y="-15.2" font-family="DejaVu Sans" font-size="11.00">shared / api + hooks + types</text>
</g>
<!-- APP&#45;&gt;S -->
<g id="edge2" class="edge">
<title>APP&#45;&gt;S</title>
<path fill="none" stroke="#566f81" d="M127.1,-25.52C154.38,-23.37 186.75,-21.15 216,-20 290.15,-17.08 374.03,-16.66 437.31,-16.93"/>
<polygon fill="#566f81" stroke="#566f81" points="437.66,-20.43 447.68,-16.98 437.7,-13.43 437.66,-20.43"/>
<text text-anchor="middle" x="289" y="-22.8" font-family="DejaVu Sans" font-size="9.00">utilise</text>
</g>
<!-- F&#45;&gt;UI -->
<g id="edge3" class="edge">
<title>F&#45;&gt;UI</title>
<path fill="none" stroke="#566f81" d="M362.15,-68.8C388.16,-71.97 417.85,-75.59 445.25,-78.93"/>
<polygon fill="#566f81" stroke="#566f81" points="444.88,-82.41 455.23,-80.15 445.72,-75.46 444.88,-82.41"/>
<text text-anchor="middle" x="405" y="-77.8" font-family="DejaVu Sans" font-size="9.00">pages</text>
</g>
<!-- F&#45;&gt;S -->
<g id="edge4" class="edge">
<title>F&#45;&gt;S</title>
<path fill="none" stroke="#566f81" d="M362.15,-47.68C385.8,-43.64 412.5,-39.09 437.75,-34.77"/>
<polygon fill="#566f81" stroke="#566f81" points="438.45,-38.21 447.72,-33.07 437.27,-31.31 438.45,-38.21"/>
<text text-anchor="middle" x="405" y="-44.8" font-family="DejaVu Sans" font-size="9.00">contrats</text>
</g>
<!-- A -->
<g id="node5" class="node">
<title>A</title>
<path fill="#eef4f7" stroke="#46657b" d="M860.5,-36C860.5,-36 758.5,-36 758.5,-36 752.5,-36 746.5,-30 746.5,-24 746.5,-24 746.5,-12 746.5,-12 746.5,-6 752.5,0 758.5,0 758.5,0 860.5,0 860.5,0 866.5,0 872.5,-6 872.5,-12 872.5,-12 872.5,-24 872.5,-24 872.5,-30 866.5,-36 860.5,-36"/>
<text text-anchor="middle" x="809.5" y="-15.2" font-family="DejaVu Sans" font-size="11.00">Axios même origine</text>
</g>
<!-- S&#45;&gt;A -->
<g id="edge6" class="edge">
<title>S&#45;&gt;A</title>
<path fill="none" stroke="#566f81" d="M626.2,-18C661.69,-18 702.11,-18 735.86,-18"/>
<polygon fill="#566f81" stroke="#566f81" points="736.11,-21.5 746.11,-18 736.11,-14.5 736.11,-21.5"/>
<text text-anchor="middle" x="679" y="-20.8" font-family="DejaVu Sans" font-size="9.00">transport</text>
</g>
<!-- API -->
<g id="node6" class="node">
<title>API</title>
<path fill="#eef4f7" stroke="#46657b" d="M1059,-36C1059,-36 970,-36 970,-36 964,-36 958,-30 958,-24 958,-24 958,-12 958,-12 958,-6 964,0 970,0 970,0 1059,0 1059,0 1065,0 1071,-6 1071,-12 1071,-12 1071,-24 1071,-24 1071,-30 1065,-36 1059,-36"/>
<text text-anchor="middle" x="1014.5" y="-15.2" font-family="DejaVu Sans" font-size="11.00">Laravel API v0.17</text>
</g>
<!-- A&#45;&gt;API -->
<g id="edge7" class="edge">
<title>A&#45;&gt;API</title>
<path fill="none" stroke="#566f81" d="M872.51,-18C896.28,-18 923.48,-18 947.6,-18"/>
<polygon fill="#566f81" stroke="#566f81" points="947.73,-21.5 957.73,-18 947.73,-14.5 947.73,-21.5"/>
<text text-anchor="middle" x="922.5" y="-20.8" font-family="DejaVu Sans" font-size="9.00">HTTP</text>
</g>
</g>
</svg>
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-02.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-02.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DFE-02 — Arbre des routes et guards — v0.17
component "BrowserRouter / Routes" as R
component "Public : login/register" as P
component "Verify-email : client non vérifié" as V
component "RequireSession" as A
component "InternalLayout / Outlet" as I
component "PortalLayout / Outlet" as C
component "G/R : clients, devices, dossiers" as G
component "T : my-cases / workspace" as T
component "G/S : stock" as S
component "G : dashboard/users/settings" as M
component "Workspace dossier / Outlet" as W
component "Diagnostic / devis / interventions / tests" as D
component "Finance / corrections / restitution / docs" as F
component "Own cases / consent / decision / docs" as O
component "403 / 404 path=*" as X
R --> P : public
R --> V : session limitée
R --> A : privé
R --> X : fallback
A --> I : interne
A --> C : client vérifié
I --> G : roles
I --> T : roles
I --> S : roles
I --> M : roles
G --> W : caseId
T --> W : caseId
W --> D : onglets autorisés
W --> F : onglets autorisés
C --> O : propriétaire
@enduml
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-02.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-02.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="1661pt" height="339pt"
 viewBox="0.00 0.00 1661.00 339.00" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 321)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-321 1643,-321 1643,18 -18,18"/>
<text text-anchor="middle" x="812.5" y="-287.8" font-family="DejaVu Sans" font-size="14.00">DFE&#45;02 — Arbre des routes et guards — v0.17</text>
<!-- R -->
<g id="node1" class="node">
<title>R</title>
<path fill="#eef4f7" stroke="#46657b" d="M136,-140C136,-140 12,-140 12,-140 6,-140 0,-134 0,-128 0,-128 0,-116 0,-116 0,-110 6,-104 12,-104 12,-104 136,-104 136,-104 142,-104 148,-110 148,-116 148,-116 148,-128 148,-128 148,-134 142,-140 136,-140"/>
<text text-anchor="middle" x="74" y="-119.2" font-family="DejaVu Sans" font-size="11.00">BrowserRouter / Routes</text>
</g>
<!-- P -->
<g id="node2" class="node">
<title>P</title>
<path fill="#eef4f7" stroke="#46657b" d="M409,-222C409,-222 300,-222 300,-222 294,-222 288,-216 288,-210 288,-210 288,-198 288,-198 288,-192 294,-186 300,-186 300,-186 409,-186 409,-186 415,-186 421,-192 421,-198 421,-198 421,-210 421,-210 421,-216 415,-222 409,-222"/>
<text text-anchor="middle" x="354.5" y="-201.2" font-family="DejaVu Sans" font-size="11.00">Public : login/register</text>
</g>
<!-- R&#45;&gt;P -->
<g id="edge1" class="edge">
<title>R&#45;&gt;P</title>
<path fill="none" stroke="#566f81" d="M136.46,-140.1C179.59,-152.8 237.38,-169.81 282.48,-183.09"/>
<polygon fill="#566f81" stroke="#566f81" points="281.61,-186.48 292.19,-185.95 283.59,-179.77 281.61,-186.48"/>
<text text-anchor="middle" x="205" y="-169.8" font-family="DejaVu Sans" font-size="9.00">public</text>
</g>
<!-- V -->
<g id="node3" class="node">
<title>V</title>
<path fill="#eef4f7" stroke="#46657b" d="M435,-161C435,-161 274,-161 274,-161 268,-161 262,-155 262,-149 262,-149 262,-137 262,-137 262,-131 268,-125 274,-125 274,-125 435,-125 435,-125 441,-125 447,-131 447,-137 447,-137 447,-149 447,-149 447,-155 441,-161 435,-161"/>
<text text-anchor="middle" x="354.5" y="-140.2" font-family="DejaVu Sans" font-size="11.00">Verify&#45;email : client non vérifié</text>
</g>
<!-- R&#45;&gt;V -->
<g id="edge2" class="edge">
<title>R&#45;&gt;V</title>
<path fill="none" stroke="#566f81" d="M148.17,-127.52C179.86,-129.91 217.48,-132.74 251.81,-135.33"/>
<polygon fill="#566f81" stroke="#566f81" points="251.64,-138.83 261.87,-136.09 252.17,-131.85 251.64,-138.83"/>
<text text-anchor="middle" x="205" y="-135.8" font-family="DejaVu Sans" font-size="9.00">session limitée</text>
</g>
<!-- A -->
<g id="node4" class="node">
<title>A</title>
<path fill="#eef4f7" stroke="#46657b" d="M393,-100C393,-100 316,-100 316,-100 310,-100 304,-94 304,-88 304,-88 304,-76 304,-76 304,-70 310,-64 316,-64 316,-64 393,-64 393,-64 399,-64 405,-70 405,-76 405,-76 405,-88 405,-88 405,-94 399,-100 393,-100"/>
<text text-anchor="middle" x="354.5" y="-79.2" font-family="DejaVu Sans" font-size="11.00">RequireSession</text>
</g>
<!-- R&#45;&gt;A -->
<g id="edge3" class="edge">
<title>R&#45;&gt;A</title>
<path fill="none" stroke="#566f81" d="M148.17,-111.49C193.53,-104.98 251.06,-96.71 293.68,-90.59"/>
<polygon fill="#566f81" stroke="#566f81" points="294.23,-94.05 303.63,-89.16 293.23,-87.12 294.23,-94.05"/>
<text text-anchor="middle" x="205" y="-109.8" font-family="DejaVu Sans" font-size="9.00">privé</text>
</g>
<!-- X -->
<g id="node15" class="node">
<title>X</title>
<path fill="#eef4f7" stroke="#46657b" d="M398,-39C398,-39 311,-39 311,-39 305,-39 299,-33 299,-27 299,-27 299,-15 299,-15 299,-9 305,-3 311,-3 311,-3 398,-3 398,-3 404,-3 410,-9 410,-15 410,-15 410,-27 410,-27 410,-33 404,-39 398,-39"/>
<text text-anchor="middle" x="354.5" y="-18.2" font-family="DejaVu Sans" font-size="11.00">403 / 404 path=*</text>
</g>
<!-- R&#45;&gt;X -->
<g id="edge4" class="edge">
<title>R&#45;&gt;X</title>
<path fill="none" stroke="#566f81" d="M118.76,-103.86C135.36,-97.12 154.48,-89.53 172,-83 211.64,-68.22 221.97,-65.68 262,-52 271.07,-48.9 280.65,-45.64 290.06,-42.45"/>
<polygon fill="#566f81" stroke="#566f81" points="291.43,-45.68 299.78,-39.15 289.18,-39.05 291.43,-45.68"/>
<text text-anchor="middle" x="205" y="-85.8" font-family="DejaVu Sans" font-size="9.00">fallback</text>
</g>
<!-- I -->
<g id="node5" class="node">
<title>I</title>
<path fill="#eef4f7" stroke="#46657b" d="M681,-158C681,-158 563,-158 563,-158 557,-158 551,-152 551,-146 551,-146 551,-134 551,-134 551,-128 557,-122 563,-122 563,-122 681,-122 681,-122 687,-122 693,-128 693,-134 693,-134 693,-146 693,-146 693,-152 687,-158 681,-158"/>
<text text-anchor="middle" x="622" y="-137.2" font-family="DejaVu Sans" font-size="11.00">InternalLayout / Outlet</text>
</g>
<!-- A&#45;&gt;I -->
<g id="edge5" class="edge">
<title>A&#45;&gt;I</title>
<path fill="none" stroke="#566f81" d="M405.13,-92.84C443.29,-101.18 496.79,-112.87 540.98,-122.52"/>
<polygon fill="#566f81" stroke="#566f81" points="540.32,-125.96 550.84,-124.67 541.81,-119.12 540.32,-125.96"/>
<text text-anchor="middle" x="499" y="-119.8" font-family="DejaVu Sans" font-size="9.00">interne</text>
</g>
<!-- C -->
<g id="node6" class="node">
<title>C</title>
<path fill="#eef4f7" stroke="#46657b" d="M675.5,-67C675.5,-67 568.5,-67 568.5,-67 562.5,-67 556.5,-61 556.5,-55 556.5,-55 556.5,-43 556.5,-43 556.5,-37 562.5,-31 568.5,-31 568.5,-31 675.5,-31 675.5,-31 681.5,-31 687.5,-37 687.5,-43 687.5,-43 687.5,-55 687.5,-55 687.5,-61 681.5,-67 675.5,-67"/>
<text text-anchor="middle" x="622" y="-46.2" font-family="DejaVu Sans" font-size="11.00">PortalLayout / Outlet</text>
</g>
<!-- A&#45;&gt;C -->
<g id="edge6" class="edge">
<title>A&#45;&gt;C</title>
<path fill="none" stroke="#566f81" d="M405.13,-73.05C425.5,-69.59 449.33,-65.79 471,-63 495.4,-59.86 522.12,-57.14 546.16,-54.95"/>
<polygon fill="#566f81" stroke="#566f81" points="546.64,-58.42 556.29,-54.04 546.02,-51.45 546.64,-58.42"/>
<text text-anchor="middle" x="499" y="-65.8" font-family="DejaVu Sans" font-size="9.00">client vérifié</text>
</g>
<!-- G -->
<g id="node7" class="node">
<title>G</title>
<path fill="#eef4f7" stroke="#46657b" d="M987,-280C987,-280 825,-280 825,-280 819,-280 813,-274 813,-268 813,-268 813,-256 813,-256 813,-250 819,-244 825,-244 825,-244 987,-244 987,-244 993,-244 999,-250 999,-256 999,-256 999,-268 999,-268 999,-274 993,-280 987,-280"/>
<text text-anchor="middle" x="906" y="-259.2" font-family="DejaVu Sans" font-size="11.00">G/R : clients, devices, dossiers</text>
</g>
<!-- I&#45;&gt;G -->
<g id="edge7" class="edge">
<title>I&#45;&gt;G</title>
<path fill="none" stroke="#566f81" d="M651.67,-158.08C684.86,-178.37 741.69,-211.18 794,-232 802.09,-235.22 810.64,-238.21 819.26,-240.96"/>
<polygon fill="#566f81" stroke="#566f81" points="818.42,-244.36 829,-243.96 820.48,-237.67 818.42,-244.36"/>
<text text-anchor="middle" x="743.5" y="-223.8" font-family="DejaVu Sans" font-size="9.00">roles</text>
</g>
<!-- T -->
<g id="node8" class="node">
<title>T</title>
<path fill="#eef4f7" stroke="#46657b" d="M972,-219C972,-219 840,-219 840,-219 834,-219 828,-213 828,-207 828,-207 828,-195 828,-195 828,-189 834,-183 840,-183 840,-183 972,-183 972,-183 978,-183 984,-189 984,-195 984,-195 984,-207 984,-207 984,-213 978,-219 972,-219"/>
<text text-anchor="middle" x="906" y="-198.2" font-family="DejaVu Sans" font-size="11.00">T : my&#45;cases / workspace</text>
</g>
<!-- I&#45;&gt;T -->
<g id="edge8" class="edge">
<title>I&#45;&gt;T</title>
<path fill="none" stroke="#566f81" d="M693.07,-155.16C730.89,-163.34 777.93,-173.51 818.07,-182.2"/>
<polygon fill="#566f81" stroke="#566f81" points="817.34,-185.62 827.85,-184.31 818.82,-178.78 817.34,-185.62"/>
<text text-anchor="middle" x="743.5" y="-172.8" font-family="DejaVu Sans" font-size="9.00">roles</text>
</g>
<!-- S -->
<g id="node9" class="node">
<title>S</title>
<path fill="#eef4f7" stroke="#46657b" d="M932,-158C932,-158 880,-158 880,-158 874,-158 868,-152 868,-146 868,-146 868,-134 868,-134 868,-128 874,-122 880,-122 880,-122 932,-122 932,-122 938,-122 944,-128 944,-134 944,-134 944,-146 944,-146 944,-152 938,-158 932,-158"/>
<text text-anchor="middle" x="906" y="-137.2" font-family="DejaVu Sans" font-size="11.00">G/S : stock</text>
</g>
<!-- I&#45;&gt;S -->
<g id="edge9" class="edge">
<title>I&#45;&gt;S</title>
<path fill="none" stroke="#566f81" d="M693.07,-140C744.37,-140 812.61,-140 857.63,-140"/>
<polygon fill="#566f81" stroke="#566f81" points="857.7,-143.5 867.7,-140 857.7,-136.5 857.7,-143.5"/>
<text text-anchor="middle" x="743.5" y="-142.8" font-family="DejaVu Sans" font-size="9.00">roles</text>
</g>
<!-- M -->
<g id="node10" class="node">
<title>M</title>
<path fill="#eef4f7" stroke="#46657b" d="M982,-97C982,-97 830,-97 830,-97 824,-97 818,-91 818,-85 818,-85 818,-73 818,-73 818,-67 824,-61 830,-61 830,-61 982,-61 982,-61 988,-61 994,-67 994,-73 994,-73 994,-85 994,-85 994,-91 988,-97 982,-97"/>
<text text-anchor="middle" x="906" y="-76.2" font-family="DejaVu Sans" font-size="11.00">G : dashboard/users/settings</text>
</g>
<!-- I&#45;&gt;M -->
<g id="edge10" class="edge">
<title>I&#45;&gt;M</title>
<path fill="none" stroke="#566f81" d="M693.07,-124.84C728.86,-117.1 772.89,-107.58 811.53,-99.22"/>
<polygon fill="#566f81" stroke="#566f81" points="812.71,-102.54 821.75,-97.01 811.23,-95.7 812.71,-102.54"/>
<text text-anchor="middle" x="743.5" y="-120.8" font-family="DejaVu Sans" font-size="9.00">roles</text>
</g>
<!-- O -->
<g id="node14" class="node">
<title>O</title>
<path fill="#eef4f7" stroke="#46657b" d="M1006,-36C1006,-36 806,-36 806,-36 800,-36 794,-30 794,-24 794,-24 794,-12 794,-12 794,-6 800,0 806,0 806,0 1006,0 1006,0 1012,0 1018,-6 1018,-12 1018,-12 1018,-24 1018,-24 1018,-30 1012,-36 1006,-36"/>
<text text-anchor="middle" x="906" y="-15.2" font-family="DejaVu Sans" font-size="11.00">Own cases / consent / decision / docs</text>
</g>
<!-- C&#45;&gt;O -->
<g id="edge15" class="edge">
<title>C&#45;&gt;O</title>
<path fill="none" stroke="#566f81" d="M687.71,-41.34C697.52,-40.2 707.53,-39.06 717,-38 738.5,-35.6 761.39,-33.11 783.53,-30.73"/>
<polygon fill="#566f81" stroke="#566f81" points="784.07,-34.2 793.64,-29.65 783.32,-27.24 784.07,-34.2"/>
<text text-anchor="middle" x="743.5" y="-40.8" font-family="DejaVu Sans" font-size="9.00">propriétaire</text>
</g>
<!-- W -->
<g id="node11" class="node">
<title>W</title>
<path fill="#eef4f7" stroke="#46657b" d="M1250,-249C1250,-249 1108,-249 1108,-249 1102,-249 1096,-243 1096,-237 1096,-237 1096,-225 1096,-225 1096,-219 1102,-213 1108,-213 1108,-213 1250,-213 1250,-213 1256,-213 1262,-219 1262,-225 1262,-225 1262,-237 1262,-237 1262,-243 1256,-249 1250,-249"/>
<text text-anchor="middle" x="1179" y="-228.2" font-family="DejaVu Sans" font-size="11.00">Workspace dossier / Outlet</text>
</g>
<!-- G&#45;&gt;W -->
<g id="edge11" class="edge">
<title>G&#45;&gt;W</title>
<path fill="none" stroke="#566f81" d="M999.13,-251.46C1027.01,-248.27 1057.62,-244.77 1085.52,-241.58"/>
<polygon fill="#566f81" stroke="#566f81" points="1086.13,-245.03 1095.67,-240.42 1085.34,-238.08 1086.13,-245.03"/>
<text text-anchor="middle" x="1057" y="-248.8" font-family="DejaVu Sans" font-size="9.00">caseId</text>
</g>
<!-- T&#45;&gt;W -->
<g id="edge12" class="edge">
<title>T&#45;&gt;W</title>
<path fill="none" stroke="#566f81" d="M984.33,-206.51C1012.03,-208.77 1043.45,-211.64 1072,-215 1076.49,-215.53 1081.08,-216.1 1085.71,-216.7"/>
<polygon fill="#566f81" stroke="#566f81" points="1085.52,-220.21 1095.9,-218.07 1086.45,-213.27 1085.52,-220.21"/>
<text text-anchor="middle" x="1057" y="-217.8" font-family="DejaVu Sans" font-size="9.00">caseId</text>
</g>
<!-- D -->
<g id="node12" class="node">
<title>D</title>
<path fill="#eef4f7" stroke="#46657b" d="M1613,-280C1613,-280 1399,-280 1399,-280 1393,-280 1387,-274 1387,-268 1387,-268 1387,-256 1387,-256 1387,-250 1393,-244 1399,-244 1399,-244 1613,-244 1613,-244 1619,-244 1625,-250 1625,-256 1625,-256 1625,-268 1625,-268 1625,-274 1619,-280 1613,-280"/>
<text text-anchor="middle" x="1506" y="-259.2" font-family="DejaVu Sans" font-size="11.00">Diagnostic / devis / interventions / tests</text>
</g>
<!-- W&#45;&gt;D -->
<g id="edge13" class="edge">
<title>W&#45;&gt;D</title>
<path fill="none" stroke="#566f81" d="M1262.01,-238.82C1296.71,-242.13 1337.95,-246.07 1376.52,-249.75"/>
<polygon fill="#566f81" stroke="#566f81" points="1376.5,-253.26 1386.79,-250.72 1377.17,-246.29 1376.5,-253.26"/>
<text text-anchor="middle" x="1324.5" y="-250.8" font-family="DejaVu Sans" font-size="9.00">onglets autorisés</text>
</g>
<!-- F -->
<g id="node13" class="node">
<title>F</title>
<path fill="#eef4f7" stroke="#46657b" d="M1612,-219C1612,-219 1400,-219 1400,-219 1394,-219 1388,-213 1388,-207 1388,-207 1388,-195 1388,-195 1388,-189 1394,-183 1400,-183 1400,-183 1612,-183 1612,-183 1618,-183 1624,-189 1624,-195 1624,-195 1624,-207 1624,-207 1624,-213 1618,-219 1612,-219"/>
<text text-anchor="middle" x="1506" y="-198.2" font-family="DejaVu Sans" font-size="11.00">Finance / corrections / restitution / docs</text>
</g>
<!-- W&#45;&gt;F -->
<g id="edge14" class="edge">
<title>W&#45;&gt;F</title>
<path fill="none" stroke="#566f81" d="M1262.17,-223.22C1270.22,-222.47 1278.27,-221.72 1286,-221 1315.71,-218.24 1347.7,-215.3 1377.8,-212.55"/>
<polygon fill="#566f81" stroke="#566f81" points="1378.29,-216.02 1387.93,-211.63 1377.65,-209.05 1378.29,-216.02"/>
<text text-anchor="middle" x="1324.5" y="-223.8" font-family="DejaVu Sans" font-size="9.00">onglets autorisés</text>
</g>
</g>
</svg>
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-03.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-03.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DFE-03 — Flux Redux / URL et asynchronisme — v0.17
component "URL : q / filtres / page" as URL
component "createSelector : queryArgs" as SEL
component "createAsyncThunk" as TH
component "Axios / API" as AX
component "createSlice : pending / fulfilled / rejected" as RED
component "Réponse brute / requestId / epoch" as STATE
component "createSelector : vue / meta" as VIEW
component "DataState / Table" as UI
component "Formulaire et modal local" as LOCAL
URL --> SEL : critères
SEL --> TH : args
TH --> AX : requête
TH --> RED : pending / résultat
AX --> TH : réponse / Problem
RED --> STATE : écrit si courant
STATE --> VIEW : scope exact
VIEW --> UI : props
UI --> URL : interaction filtre
LOCAL --> TH : sans secret
@enduml
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-03.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-03.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="1832pt" height="197pt"
 viewBox="0.00 0.00 1832.00 197.00" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 179)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-179 1814,-179 1814,18 -18,18"/>
<text text-anchor="middle" x="898" y="-145.8" font-family="DejaVu Sans" font-size="14.00">DFE&#45;03 — Flux Redux / URL et asynchronisme — v0.17</text>
<!-- URL -->
<g id="node1" class="node">
<title>URL</title>
<path fill="#eef4f7" stroke="#46657b" d="M125,-39C125,-39 12,-39 12,-39 6,-39 0,-33 0,-27 0,-27 0,-15 0,-15 0,-9 6,-3 12,-3 12,-3 125,-3 125,-3 131,-3 137,-9 137,-15 137,-15 137,-27 137,-27 137,-33 131,-39 125,-39"/>
<text text-anchor="middle" x="68.5" y="-18.2" font-family="DejaVu Sans" font-size="11.00">URL : q / filtres / page</text>
</g>
<!-- SEL -->
<g id="node2" class="node">
<title>SEL</title>
<path fill="#eef4f7" stroke="#46657b" d="M371,-74C371,-74 231,-74 231,-74 225,-74 219,-68 219,-62 219,-62 219,-50 219,-50 219,-44 225,-38 231,-38 231,-38 371,-38 371,-38 377,-38 383,-44 383,-50 383,-50 383,-62 383,-62 383,-68 377,-74 371,-74"/>
<text text-anchor="middle" x="301" y="-53.2" font-family="DejaVu Sans" font-size="11.00">createSelector : queryArgs</text>
</g>
<!-- URL&#45;&gt;SEL -->
<g id="edge1" class="edge">
<title>URL&#45;&gt;SEL</title>
<path fill="none" stroke="#566f81" d="M137.1,-31.26C159.53,-34.67 184.89,-38.52 208.8,-42.15"/>
<polygon fill="#566f81" stroke="#566f81" points="208.54,-45.65 218.95,-43.69 209.59,-38.73 208.54,-45.65"/>
<text text-anchor="middle" x="178" y="-41.8" font-family="DejaVu Sans" font-size="9.00">critères</text>
</g>
<!-- TH -->
<g id="node3" class="node">
<title>TH</title>
<path fill="#eef4f7" stroke="#46657b" d="M637,-101C637,-101 543,-101 543,-101 537,-101 531,-95 531,-89 531,-89 531,-77 531,-77 531,-71 537,-65 543,-65 543,-65 637,-65 637,-65 643,-65 649,-71 649,-77 649,-77 649,-89 649,-89 649,-95 643,-101 637,-101"/>
<text text-anchor="middle" x="590" y="-80.2" font-family="DejaVu Sans" font-size="11.00">createAsyncThunk</text>
</g>
<!-- SEL&#45;&gt;TH -->
<g id="edge2" class="edge">
<title>SEL&#45;&gt;TH</title>
<path fill="none" stroke="#566f81" d="M383.09,-63.63C426.58,-67.72 479.57,-72.71 520.9,-76.59"/>
<polygon fill="#566f81" stroke="#566f81" points="520.59,-80.08 530.88,-77.53 521.25,-73.11 520.59,-80.08"/>
<text text-anchor="middle" x="457" y="-77.8" font-family="DejaVu Sans" font-size="9.00">args</text>
</g>
<!-- AX -->
<g id="node4" class="node">
<title>AX</title>
<path fill="#eef4f7" stroke="#46657b" d="M924,-75C924,-75 873,-75 873,-75 867,-75 861,-69 861,-63 861,-63 861,-51 861,-51 861,-45 867,-39 873,-39 873,-39 924,-39 924,-39 930,-39 936,-45 936,-51 936,-51 936,-63 936,-63 936,-69 930,-75 924,-75"/>
<text text-anchor="middle" x="898.5" y="-54.2" font-family="DejaVu Sans" font-size="11.00">Axios / API</text>
</g>
<!-- TH&#45;&gt;AX -->
<g id="edge3" class="edge">
<title>TH&#45;&gt;AX</title>
<path fill="none" stroke="#566f81" d="M649.01,-78.08C707.54,-73.11 796.78,-65.54 850.88,-60.95"/>
<polygon fill="#566f81" stroke="#566f81" points="851.22,-64.44 860.88,-60.11 850.62,-57.46 851.22,-64.44"/>
<text text-anchor="middle" x="714" y="-78.8" font-family="DejaVu Sans" font-size="9.00">requête</text>
</g>
<!-- RED -->
<g id="node5" class="node">
<title>RED</title>
<path fill="#eef4f7" stroke="#46657b" d="M1006,-138C1006,-138 791,-138 791,-138 785,-138 779,-132 779,-126 779,-126 779,-114 779,-114 779,-108 785,-102 791,-102 791,-102 1006,-102 1006,-102 1012,-102 1018,-108 1018,-114 1018,-114 1018,-126 1018,-126 1018,-132 1012,-138 1006,-138"/>
<text text-anchor="middle" x="898.5" y="-117.2" font-family="DejaVu Sans" font-size="11.00">createSlice : pending / fulfilled / rejected</text>
</g>
<!-- TH&#45;&gt;RED -->
<g id="edge4" class="edge">
<title>TH&#45;&gt;RED</title>
<path fill="none" stroke="#566f81" d="M649.01,-90C682.91,-94.1 727.11,-99.43 768.82,-104.47"/>
<polygon fill="#566f81" stroke="#566f81" points="768.45,-107.95 778.8,-105.67 769.29,-101 768.45,-107.95"/>
<text text-anchor="middle" x="714" y="-104.8" font-family="DejaVu Sans" font-size="9.00">pending / résultat</text>
</g>
<!-- AX&#45;&gt;TH -->
<g id="edge5" class="edge">
<title>AX&#45;&gt;TH</title>
<path fill="none" stroke="#566f81" d="M860.61,-52.03C815.84,-47 738.25,-41.44 673,-53 662.48,-54.86 651.54,-57.98 641.2,-61.51"/>
<polygon fill="#566f81" stroke="#566f81" points="639.74,-58.31 631.51,-64.99 642.11,-64.9 639.74,-58.31"/>
<text text-anchor="middle" x="714" y="-55.8" font-family="DejaVu Sans" font-size="9.00">réponse / Problem</text>
</g>
<!-- STATE -->
<g id="node6" class="node">
<title>STATE</title>
<path fill="#eef4f7" stroke="#46657b" d="M1327,-124C1327,-124 1147,-124 1147,-124 1141,-124 1135,-118 1135,-112 1135,-112 1135,-100 1135,-100 1135,-94 1141,-88 1147,-88 1147,-88 1327,-88 1327,-88 1333,-88 1339,-94 1339,-100 1339,-100 1339,-112 1339,-112 1339,-118 1333,-124 1327,-124"/>
<text text-anchor="middle" x="1237" y="-103.2" font-family="DejaVu Sans" font-size="11.00">Réponse brute / requestId / epoch</text>
</g>
<!-- RED&#45;&gt;STATE -->
<g id="edge6" class="edge">
<title>RED&#45;&gt;STATE</title>
<path fill="none" stroke="#566f81" d="M1018.14,-115.06C1052.84,-113.62 1090.63,-112.05 1124.85,-110.62"/>
<polygon fill="#566f81" stroke="#566f81" points="1125.03,-114.12 1134.88,-110.21 1124.74,-107.13 1125.03,-114.12"/>
<text text-anchor="middle" x="1076.5" y="-115.8" font-family="DejaVu Sans" font-size="9.00">écrit si courant</text>
</g>
<!-- VIEW -->
<g id="node7" class="node">
<title>VIEW</title>
<path fill="#eef4f7" stroke="#46657b" d="M1598,-103C1598,-103 1454,-103 1454,-103 1448,-103 1442,-97 1442,-91 1442,-91 1442,-79 1442,-79 1442,-73 1448,-67 1454,-67 1454,-67 1598,-67 1598,-67 1604,-67 1610,-73 1610,-79 1610,-79 1610,-91 1610,-91 1610,-97 1604,-103 1598,-103"/>
<text text-anchor="middle" x="1526" y="-82.2" font-family="DejaVu Sans" font-size="11.00">createSelector : vue / meta</text>
</g>
<!-- STATE&#45;&gt;VIEW -->
<g id="edge7" class="edge">
<title>STATE&#45;&gt;VIEW</title>
<path fill="none" stroke="#566f81" d="M1339.19,-98.6C1369.21,-96.4 1401.96,-94 1431.47,-91.84"/>
<polygon fill="#566f81" stroke="#566f81" points="1432.05,-95.31 1441.77,-91.09 1431.54,-88.33 1432.05,-95.31"/>
<text text-anchor="middle" x="1390.5" y="-98.8" font-family="DejaVu Sans" font-size="9.00">scope exact</text>
</g>
<!-- UI -->
<g id="node8" class="node">
<title>UI</title>
<path fill="#eef4f7" stroke="#46657b" d="M1784,-39C1784,-39 1696,-39 1696,-39 1690,-39 1684,-33 1684,-27 1684,-27 1684,-15 1684,-15 1684,-9 1690,-3 1696,-3 1696,-3 1784,-3 1784,-3 1790,-3 1796,-9 1796,-15 1796,-15 1796,-27 1796,-27 1796,-33 1790,-39 1784,-39"/>
<text text-anchor="middle" x="1740" y="-18.2" font-family="DejaVu Sans" font-size="11.00">DataState / Table</text>
</g>
<!-- VIEW&#45;&gt;UI -->
<g id="edge8" class="edge">
<title>VIEW&#45;&gt;UI</title>
<path fill="none" stroke="#566f81" d="M1586.9,-66.92C1614.17,-58.68 1646.5,-48.92 1674.33,-40.52"/>
<polygon fill="#566f81" stroke="#566f81" points="1675.4,-43.85 1683.97,-37.61 1673.38,-37.15 1675.4,-43.85"/>
<text text-anchor="middle" x="1647" y="-53.8" font-family="DejaVu Sans" font-size="9.00">props</text>
</g>
<!-- UI&#45;&gt;URL -->
<g id="edge9" class="edge">
<title>UI&#45;&gt;URL</title>
<path fill="none" stroke="#566f81" d="M1683.8,-12.52C1641.1,-6.69 1580.44,0 1527,0 300,0 300,0 300,0 249.02,0 191.96,-5.16 147.37,-10.36"/>
<polygon fill="#566f81" stroke="#566f81" points="146.7,-6.92 137.18,-11.57 147.52,-13.87 146.7,-6.92"/>
<text text-anchor="middle" x="898.5" y="-2.8" font-family="DejaVu Sans" font-size="9.00">interaction filtre</text>
</g>
<!-- LOCAL -->
<g id="node9" class="node">
<title>LOCAL</title>
<path fill="#eef4f7" stroke="#46657b" d="M367.5,-135C367.5,-135 234.5,-135 234.5,-135 228.5,-135 222.5,-129 222.5,-123 222.5,-123 222.5,-111 222.5,-111 222.5,-105 228.5,-99 234.5,-99 234.5,-99 367.5,-99 367.5,-99 373.5,-99 379.5,-105 379.5,-111 379.5,-111 379.5,-123 379.5,-123 379.5,-129 373.5,-135 367.5,-135"/>
<text text-anchor="middle" x="301" y="-114.2" font-family="DejaVu Sans" font-size="11.00">Formulaire et modal local</text>
</g>
<!-- LOCAL&#45;&gt;TH -->
<g id="edge10" class="edge">
<title>LOCAL&#45;&gt;TH</title>
<path fill="none" stroke="#566f81" d="M379.67,-107.8C423.77,-102.57 478.48,-96.09 520.9,-91.07"/>
<polygon fill="#566f81" stroke="#566f81" points="521.34,-94.54 530.86,-89.89 520.51,-87.59 521.34,-94.54"/>
<text text-anchor="middle" x="457" y="-106.8" font-family="DejaVu Sans" font-size="9.00">sans secret</text>
</g>
</g>
</svg>
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-04.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-04.puml)

```plantuml
@startuml
left to right direction
skinparam shadowing false
title DFE-04 — Session et commandes critiques — v0.17
component "Bootstrap /me" as BOOT
component "Session connue" as AUTH
component "401 / purge / login" as DENY
component "Guard UI / Policy serveur" as POL
component "Commande / confirmation locale" as CMD
component "Pending / verrou UI" as WAIT
component "Commit confirmé" as OK
component "Refus / Problem" as ERR
component "Réseau incertain" as UNK
component "Relecture autorisée / invalidation" as READ
component "Rapprochement humain 4.8" as RECON
BOOT --> AUTH : 200
BOOT --> DENY : 401
AUTH --> POL : role / scope
POL --> CMD : autorisé en UI
CMD --> WAIT : appel
WAIT --> OK : 2xx confirmé
WAIT --> ERR : refus
WAIT --> UNK : pas de réponse
OK --> READ : après commit
ERR --> READ : 409 si utile
UNK --> READ : GET seulement
READ --> RECON : si geste incertain
@enduml
```


---

## Original file: `docs/04-architecture/frontend-design/diagrams/DFE-04.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/frontend-design/diagrams/DFE-04.svg)

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN"
 "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">
<!-- Generated by graphviz version 2.42.4 (0)
 -->
<!-- Title: G Pages: 1 -->
<svg width="1914pt" height="217pt"
 viewBox="0.00 0.00 1914.00 217.00" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
<g id="graph0" class="graph" transform="scale(1 1) rotate(0) translate(18 199)">
<title>G</title>
<polygon fill="white" stroke="transparent" points="-18,18 -18,-199 1896,-199 1896,18 -18,18"/>
<text text-anchor="middle" x="939" y="-165.8" font-family="DejaVu Sans" font-size="14.00">DFE&#45;04 — Session et commandes critiques — v0.17</text>
<!-- BOOT -->
<g id="node1" class="node">
<title>BOOT</title>
<path fill="#eef4f7" stroke="#46657b" d="M83,-56C83,-56 12,-56 12,-56 6,-56 0,-50 0,-44 0,-44 0,-32 0,-32 0,-26 6,-20 12,-20 12,-20 83,-20 83,-20 89,-20 95,-26 95,-32 95,-32 95,-44 95,-44 95,-50 89,-56 83,-56"/>
<text text-anchor="middle" x="47.5" y="-35.2" font-family="DejaVu Sans" font-size="11.00">Bootstrap /me</text>
</g>
<!-- AUTH -->
<g id="node2" class="node">
<title>AUTH</title>
<path fill="#eef4f7" stroke="#46657b" d="M259.5,-97C259.5,-97 181.5,-97 181.5,-97 175.5,-97 169.5,-91 169.5,-85 169.5,-85 169.5,-73 169.5,-73 169.5,-67 175.5,-61 181.5,-61 181.5,-61 259.5,-61 259.5,-61 265.5,-61 271.5,-67 271.5,-73 271.5,-73 271.5,-85 271.5,-85 271.5,-91 265.5,-97 259.5,-97"/>
<text text-anchor="middle" x="220.5" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Session connue</text>
</g>
<!-- BOOT&#45;&gt;AUTH -->
<g id="edge1" class="edge">
<title>BOOT&#45;&gt;AUTH</title>
<path fill="none" stroke="#566f81" d="M95.23,-49.2C115.03,-53.95 138.36,-59.54 159.42,-64.6"/>
<polygon fill="#566f81" stroke="#566f81" points="158.69,-68.02 169.23,-66.95 160.33,-61.21 158.69,-68.02"/>
<text text-anchor="middle" x="128.5" y="-61.8" font-family="DejaVu Sans" font-size="9.00">200</text>
</g>
<!-- DENY -->
<g id="node3" class="node">
<title>DENY</title>
<path fill="#eef4f7" stroke="#46657b" d="M267,-36C267,-36 174,-36 174,-36 168,-36 162,-30 162,-24 162,-24 162,-12 162,-12 162,-6 168,0 174,0 174,0 267,0 267,0 273,0 279,-6 279,-12 279,-12 279,-24 279,-24 279,-30 273,-36 267,-36"/>
<text text-anchor="middle" x="220.5" y="-15.2" font-family="DejaVu Sans" font-size="11.00">401 / purge / login</text>
</g>
<!-- BOOT&#45;&gt;DENY -->
<g id="edge2" class="edge">
<title>BOOT&#45;&gt;DENY</title>
<path fill="none" stroke="#566f81" d="M95.08,-30.29C103.05,-29.1 111.25,-27.95 119,-27 129.58,-25.7 140.82,-24.51 151.79,-23.45"/>
<polygon fill="#566f81" stroke="#566f81" points="152.14,-26.94 161.77,-22.52 151.49,-19.97 152.14,-26.94"/>
<text text-anchor="middle" x="128.5" y="-29.8" font-family="DejaVu Sans" font-size="9.00">401</text>
</g>
<!-- POL -->
<g id="node4" class="node">
<title>POL</title>
<path fill="#eef4f7" stroke="#46657b" d="M520,-97C520,-97 391,-97 391,-97 385,-97 379,-91 379,-85 379,-85 379,-73 379,-73 379,-67 385,-61 391,-61 391,-61 520,-61 520,-61 526,-61 532,-67 532,-73 532,-73 532,-85 532,-85 532,-91 526,-97 520,-97"/>
<text text-anchor="middle" x="455.5" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Guard UI / Policy serveur</text>
</g>
<!-- AUTH&#45;&gt;POL -->
<g id="edge3" class="edge">
<title>AUTH&#45;&gt;POL</title>
<path fill="none" stroke="#566f81" d="M271.77,-79C299.9,-79 335.74,-79 368.21,-79"/>
<polygon fill="#566f81" stroke="#566f81" points="368.62,-82.5 378.62,-79 368.62,-75.5 368.62,-82.5"/>
<text text-anchor="middle" x="329" y="-81.8" font-family="DejaVu Sans" font-size="9.00">role / scope</text>
</g>
<!-- CMD -->
<g id="node5" class="node">
<title>CMD</title>
<path fill="#eef4f7" stroke="#46657b" d="M827,-97C827,-97 656,-97 656,-97 650,-97 644,-91 644,-85 644,-85 644,-73 644,-73 644,-67 650,-61 656,-61 656,-61 827,-61 827,-61 833,-61 839,-67 839,-73 839,-73 839,-85 839,-85 839,-91 833,-97 827,-97"/>
<text text-anchor="middle" x="741.5" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Commande / confirmation locale</text>
</g>
<!-- POL&#45;&gt;CMD -->
<g id="edge4" class="edge">
<title>POL&#45;&gt;CMD</title>
<path fill="none" stroke="#566f81" d="M532.23,-79C563.28,-79 599.78,-79 633.47,-79"/>
<polygon fill="#566f81" stroke="#566f81" points="633.83,-82.5 643.83,-79 633.83,-75.5 633.83,-82.5"/>
<text text-anchor="middle" x="588" y="-81.8" font-family="DejaVu Sans" font-size="9.00">autorisé en UI</text>
</g>
<!-- WAIT -->
<g id="node6" class="node">
<title>WAIT</title>
<path fill="#eef4f7" stroke="#46657b" d="M1025,-97C1025,-97 927,-97 927,-97 921,-97 915,-91 915,-85 915,-85 915,-73 915,-73 915,-67 921,-61 927,-61 927,-61 1025,-61 1025,-61 1031,-61 1037,-67 1037,-73 1037,-73 1037,-85 1037,-85 1037,-91 1031,-97 1025,-97"/>
<text text-anchor="middle" x="976" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Pending / verrou UI</text>
</g>
<!-- CMD&#45;&gt;WAIT -->
<g id="edge5" class="edge">
<title>CMD&#45;&gt;WAIT</title>
<path fill="none" stroke="#566f81" d="M839.08,-79C861.07,-79 884.02,-79 904.67,-79"/>
<polygon fill="#566f81" stroke="#566f81" points="904.92,-82.5 914.92,-79 904.92,-75.5 904.92,-82.5"/>
<text text-anchor="middle" x="877" y="-81.8" font-family="DejaVu Sans" font-size="9.00">appel</text>
</g>
<!-- OK -->
<g id="node7" class="node">
<title>OK</title>
<path fill="#eef4f7" stroke="#46657b" d="M1254,-158C1254,-158 1167,-158 1167,-158 1161,-158 1155,-152 1155,-146 1155,-146 1155,-134 1155,-134 1155,-128 1161,-122 1167,-122 1167,-122 1254,-122 1254,-122 1260,-122 1266,-128 1266,-134 1266,-134 1266,-146 1266,-146 1266,-152 1260,-158 1254,-158"/>
<text text-anchor="middle" x="1210.5" y="-137.2" font-family="DejaVu Sans" font-size="11.00">Commit confirmé</text>
</g>
<!-- WAIT&#45;&gt;OK -->
<g id="edge6" class="edge">
<title>WAIT&#45;&gt;OK</title>
<path fill="none" stroke="#566f81" d="M1037.18,-94.79C1070.24,-103.46 1111.26,-114.23 1144.99,-123.07"/>
<polygon fill="#566f81" stroke="#566f81" points="1144.19,-126.48 1154.75,-125.63 1145.96,-119.71 1144.19,-126.48"/>
<text text-anchor="middle" x="1096" y="-120.8" font-family="DejaVu Sans" font-size="9.00">2xx confirmé</text>
</g>
<!-- ERR -->
<g id="node8" class="node">
<title>ERR</title>
<path fill="#eef4f7" stroke="#46657b" d="M1250.5,-97C1250.5,-97 1170.5,-97 1170.5,-97 1164.5,-97 1158.5,-91 1158.5,-85 1158.5,-85 1158.5,-73 1158.5,-73 1158.5,-67 1164.5,-61 1170.5,-61 1170.5,-61 1250.5,-61 1250.5,-61 1256.5,-61 1262.5,-67 1262.5,-73 1262.5,-73 1262.5,-85 1262.5,-85 1262.5,-91 1256.5,-97 1250.5,-97"/>
<text text-anchor="middle" x="1210.5" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Refus / Problem</text>
</g>
<!-- WAIT&#45;&gt;ERR -->
<g id="edge7" class="edge">
<title>WAIT&#45;&gt;ERR</title>
<path fill="none" stroke="#566f81" d="M1037.18,-79C1071.2,-79 1113.64,-79 1147.89,-79"/>
<polygon fill="#566f81" stroke="#566f81" points="1148.24,-82.5 1158.24,-79 1148.24,-75.5 1148.24,-82.5"/>
<text text-anchor="middle" x="1096" y="-81.8" font-family="DejaVu Sans" font-size="9.00">refus</text>
</g>
<!-- UNK -->
<g id="node9" class="node">
<title>UNK</title>
<path fill="#eef4f7" stroke="#46657b" d="M1253,-36C1253,-36 1168,-36 1168,-36 1162,-36 1156,-30 1156,-24 1156,-24 1156,-12 1156,-12 1156,-6 1162,0 1168,0 1168,0 1253,0 1253,0 1259,0 1265,-6 1265,-12 1265,-12 1265,-24 1265,-24 1265,-30 1259,-36 1253,-36"/>
<text text-anchor="middle" x="1210.5" y="-15.2" font-family="DejaVu Sans" font-size="11.00">Réseau incertain</text>
</g>
<!-- WAIT&#45;&gt;UNK -->
<g id="edge8" class="edge">
<title>WAIT&#45;&gt;UNK</title>
<path fill="none" stroke="#566f81" d="M1037.18,-63.21C1070.61,-54.44 1112.18,-43.53 1146.11,-34.63"/>
<polygon fill="#566f81" stroke="#566f81" points="1147.14,-37.98 1155.92,-32.06 1145.36,-31.21 1147.14,-37.98"/>
<text text-anchor="middle" x="1096" y="-58.8" font-family="DejaVu Sans" font-size="9.00">pas de réponse</text>
</g>
<!-- READ -->
<g id="node10" class="node">
<title>READ</title>
<path fill="#eef4f7" stroke="#46657b" d="M1571,-97C1571,-97 1395,-97 1395,-97 1389,-97 1383,-91 1383,-85 1383,-85 1383,-73 1383,-73 1383,-67 1389,-61 1395,-61 1395,-61 1571,-61 1571,-61 1577,-61 1583,-67 1583,-73 1583,-73 1583,-85 1583,-85 1583,-91 1577,-97 1571,-97"/>
<text text-anchor="middle" x="1483" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Relecture autorisée / invalidation</text>
</g>
<!-- OK&#45;&gt;READ -->
<g id="edge9" class="edge">
<title>OK&#45;&gt;READ</title>
<path fill="none" stroke="#566f81" d="M1266.24,-127.66C1302.33,-119.52 1350.44,-108.67 1392.07,-99.28"/>
<polygon fill="#566f81" stroke="#566f81" points="1392.96,-102.67 1401.95,-97.05 1391.42,-95.84 1392.96,-102.67"/>
<text text-anchor="middle" x="1324.5" y="-123.8" font-family="DejaVu Sans" font-size="9.00">après commit</text>
</g>
<!-- ERR&#45;&gt;READ -->
<g id="edge10" class="edge">
<title>ERR&#45;&gt;READ</title>
<path fill="none" stroke="#566f81" d="M1262.7,-79C1293.77,-79 1334.65,-79 1372.69,-79"/>
<polygon fill="#566f81" stroke="#566f81" points="1372.81,-82.5 1382.81,-79 1372.8,-75.5 1372.81,-82.5"/>
<text text-anchor="middle" x="1324.5" y="-81.8" font-family="DejaVu Sans" font-size="9.00">409 si utile</text>
</g>
<!-- UNK&#45;&gt;READ -->
<g id="edge11" class="edge">
<title>UNK&#45;&gt;READ</title>
<path fill="none" stroke="#566f81" d="M1265.27,-30.12C1301.5,-38.29 1350.16,-49.27 1392.2,-58.75"/>
<polygon fill="#566f81" stroke="#566f81" points="1391.65,-62.21 1402.17,-61 1393.19,-55.38 1391.65,-62.21"/>
<text text-anchor="middle" x="1324.5" y="-53.8" font-family="DejaVu Sans" font-size="9.00">GET seulement</text>
</g>
<!-- RECON -->
<g id="node11" class="node">
<title>RECON</title>
<path fill="#eef4f7" stroke="#46657b" d="M1866,-97C1866,-97 1721,-97 1721,-97 1715,-97 1709,-91 1709,-85 1709,-85 1709,-73 1709,-73 1709,-67 1715,-61 1721,-61 1721,-61 1866,-61 1866,-61 1872,-61 1878,-67 1878,-73 1878,-73 1878,-85 1878,-85 1878,-91 1872,-97 1866,-97"/>
<text text-anchor="middle" x="1793.5" y="-76.2" font-family="DejaVu Sans" font-size="11.00">Rapprochement humain 4.8</text>
</g>
<!-- READ&#45;&gt;RECON -->
<g id="edge12" class="edge">
<title>READ&#45;&gt;RECON</title>
<path fill="none" stroke="#566f81" d="M1583.31,-79C1620.34,-79 1662.23,-79 1698.75,-79"/>
<polygon fill="#566f81" stroke="#566f81" points="1698.89,-82.5 1708.89,-79 1698.89,-75.5 1698.89,-82.5"/>
<text text-anchor="middle" x="1646" y="-81.8" font-family="DejaVu Sans" font-size="9.00">si geste incertain</text>
</g>
</g>
</svg>
```


---

## Original file: `docs/04-architecture/security-design/01-security-architecture.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/01-security-architecture.md)

# Architecture de sécurité — SEC-08/10

## Frontières de confiance
Navigateur non fiable → Apache HTTPS même origine → Laravel (session, CSRF, limitation) → Policy et périmètre → Form Request/DTO → workflow et recontrôle transactionnel → MySQL. Les guards React ne sont qu'ergonomiques ; toute donnée reçue du navigateur, y compris ULID, rôle prétendu, horloge, montant ou statut, reste non fiable. Le réseau interne, worker et scheduler n'obtiennent pas de droit humain implicite.

| Frontière | Contrôle | Refus / effet |
|---|---|---|
| Client/Apache | HTTPS, origine commune, limites de corps, headers | Aucun fallback HTML pour API |
| Apache/Laravel | Proxy de confiance explicite, session, CSRF, throttling | 401/419/429 selon contrat |
| Identity / modules | Compte actif, vérification client, rôle unique | 403 rôle/non vérifié ; 401 après révocation |
| Objet/collection | Scope avant recherche, compte et pagination, Policy | 404 confidentiel ; pas de total hors périmètre |
| Commande | Validation stricte, DTO allowlist, gardes de phase | 422/409 sans écriture partielle |
| Transaction | Relire acteur et objets, contraintes, preuve durable | Rollback complet ; concurrence 4.8 |
| Sortie | Resource/projection explicite, erreur nettoyée | Aucune sérialisation de secret ni Eloquent brut |
| Jobs et logs | Acteur système borné, relecture droits/état, séparation | Pas de commande physique rejouée ; pas de preuve après commit seule |

## Menaces principales
Usurpation de session et compte, CSRF, XSS, injection SQL/CSV, BOLA/IDOR, abus d'inscription, falsification d'accord ou de montant, lecture transversale et journalisation de secrets. Les [mesures](05-data-protection-owasp.md) et [scénarios](08-security-tests.md) répondent à ces risques, sans prétendre les éliminer intégralement.

DSEC-01 illustre les frontières ; DSEC-02 le cycle session ; DSEC-03 le flux Sanctum ; DSEC-04 la preuve. L'architecture reste monolithe modulaire, sans nouveau service ni API. Détails verrous, retry, outbox, réconciliation 4.8 ; durcissement et exploitation 4.9.



---

## Original file: `docs/04-architecture/security-design/02-authentication-sessions.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/02-authentication-sessions.md)

# Authentification, sessions et comptes — SEC-01–04/07

## Session
Database Session Driver validé. La table d'infrastructure sessions est distincte des 31 tables métier ; pas de DDL. Structure candidate : identifiant opaque, référence utilisateur interne indexée, données de session minimales, dernière activité et référence à l'instant d'authentification initial. Un index par utilisateur facilite la révocation. Ne jamais retourner ces identifiants dans JSON, logs ni Redux. Le TTL du driver ne suffit pas à la limite absolue : vérifier côté serveur les deux bornes à chaque requête protégée ; une rotation ne réinitialise pas l'instant initial. À l'échéance (>=), session refusée et invalidée. Le nettoyage physique peut être différé, jamais l'expiration logique. Activité et politique de polling à préciser ; pas de keepalive caché destiné à contourner l'inactivité.

| Paramètre | Statut |
|---|---|
| 30 min d'inactivité / 8 h absolues | Validé |
| Rotation à l'authentification, révocation | Validé |
| HttpOnly cookie session, Secure en HTTPS, SameSite=Lax, host-only, Path=/ | Modalités candidates de durcissement ; XSRF-TOKEN doit rester lisible par Axios |
| Nom repairworkshop_session ; remember-me désactivé | Candidats |
| Configuration proxy, exceptions développement, politique de nettoyage | 4.9 |

## Flux CU01 (contrat v0.17)
GET /sanctum/csrf-cookie (E01) → POST /login (E02, CSRF et credentials) → rotation session et token CSRF selon mécanisme retenu → GET /api/v1/me (E04) → guard selon rôle, activité et vérification. Connexion invalide ou compte inactif : réponse uniforme INVALID_CREDENTIALS. Client non vérifié : parcours limité session/vérification/logout ; aucune opération métier. Le frontend ne stocke pas de cookie/session/token/password dans Redux ; FE-05/07/08 et les huit transports dédiés sont préservés. POST /logout (E03) invalide la session et renouvelle la protection CSRF ; purge frontend. Erreur réseau : ne pas prétendre logout serveur confirmé. 419 : nouvelle initialisation CSRF explicite et nouvelle confirmation utilisateur si mutation ; pas de replay automatique. Ne pas confondre 419, 401, 403.

## Mots de passe
Argon2id côté Laravel, longueur 15–128 caractères (unité de comptage et validation Unicode à préciser ; ne pas tronquer silencieusement). Jamais de stockage clair, hash renvoyé ou secret dans meta.arg. Paramètres mémoire/temps/parallélisme et rehash à vérifier sur PHP cible. Autoriser espaces et caractères spéciaux ; politique de composition, recherche de mots de passe compromis, récupération, MFA et expiration périodique restent des détails candidats/non approuvés. E09 création interne par G utilise transport local ; pas de remplacement de session G ni de secret Redux.

## Activation D39
E12 : G seul, acteur actif. Protéger le dernier gérant actif ; le comptage hors transaction ne suffit pas. Contrôle commun sérialisé à concevoir 4.8, avec relecture du rôle et activité de l'acteur et de la cible. Si refus, aucune modification ni événement de succès. Si succès, état et trace D39 dans même transaction, révocation de toutes sessions de la cible ; middleware vérifie aussi actif à chaque accès. Réactivation conserve vérification si adresse inchangée et n'autorise pas les anciennes sessions à revivre. La stratégie de génération/révocation résistante aux courses (session en vol ou écriture tardive, échec de purge) reste à spécifier en 4.8 : ne pas considérer un DELETE sessions seul comme suffisant. Les commandes sensibles revalident acteur actif dans leur transaction. Aucun changement rôle, adresse, suppression historique ou endpoint supplémentaire autorisé. Auto-désactivation hors dernier gérant non décidée.



---

## Original file: `docs/04-architecture/security-design/03-email-verification.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/03-email-verification.md)

# Vérification e-mail — SEC-05/06

## Contrat
E05 RegisterClient : rôle CLIENT imposé, nouvelle fiche, aucun rattachement historique, e-mail unique, compte non vérifié. E06 VerifyEmail : POST explicite avec jeton, session du compte actif concerné, CSRF, aucun effet métier sur GET. E07 ResendVerificationEmail : 202 signifie accepté pour traitement, pas livraison. E04 et E03 restent accessibles au client non vérifié. Aucun accès métier avant preuve vérifiée (CU03, D25, D39).

## Jeton
Validés : opaque, haché au stockage, durée 24 h et usage unique. Liaison au compte et à l'adresse exacte lors de l'émission ; comparaison à l'heure UTC serveur (expiration à échéance). Proposition technique : 32 octets aléatoires cryptographiques, encodage URL-safe, SHA-256 du jeton de haute entropie, comparaison sûre ; aucun jeton brut en DB, logs, Redux, meta.arg, analytics ou URL persistée. Le lien SPA ne réalise aucune mutation ; retirer le secret de l'URL dès capture locale (fragment ou autre transport à valider), Referrer-Policy no-referrer sur écran de vérification ; pas de tiers sur ce parcours. Si authentification requise, gérer perte du jeton lors du login sans stockage persistant non protégé ; réouverture du lien ou renvoi autorisé.

Structure d'infrastructure candidate (hors MPD) : compte interne, liaison adresse, empreinte, émis_le, expire_le, consommé_le et révocation ; contraintes et index à préciser. Consommer jeton et enregistrer email_verifie_le atomiquement ; concurrence à traiter 4.8. Si déjà vérifié, réponse informative sans nouvel effet selon CU03, sans transformer un jeton invalide en preuve. Désactivation bloque usage ; ne pas réactiver les anciens liens par inadvertance. Révocation au renvoi, un seul jeton courant, règles après réactivation et changement d'adresse sont candidats ; changement adresse absent du contrat.

## Livraison et confidentialité
Job après commit, recontrôler compte et adresse avant envoi ; token brut nécessaire uniquement au canal de livraison et à sa mémoire transitoire. Ne pas placer un secret brut dans le payload de Database Queue/failed_jobs ; stratégie de génération au worker, chiffrement éventuel, gestion d'échec et course entre renvois à arbitrer 4.8. Aucune promesse exactly-once ; aucun message ne garantit la livraison. Le renvoi est authentifié et limité ; seuils proposés dans 05.

## Refus
Compte différent/inactif, jeton invalide, expiré, consommé, adresse changée : aucune nouvelle vérification. Messages minimaux compatibles avec les codes existants ; mapping précis des erreurs de jeton à spécifier sans modifier OpenAPI.



---

## Original file: `docs/04-architecture/security-design/04-authorization-policies.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/04-authorization-policies.md)

# Autorisation et projections — SEC-08/09

Le modèle RBAC (cinq rôles uniques) + périmètre ressource + Policy + garde métier est validé. Aucun Gate::before universel pour G : jamais signer à la place du client. Référentiel normatif : [permissions](../../02-requirements/08-business-policies.md), [Policies](../backend-design/04-dto-policies.md), [matrice API](../api-design/04-traceabilite.md). Cette synthèse n'étend aucun endpoint.

| Domaine / action | G | R | T | S | C |
|---|---|---|---|---|---|
| Gestion comptes / activité | Oui | — | — | — | — |
| Session propre | Soi | Soi | Soi | Soi | Soi |
| Gestion clients/appareils | Oui | Oui | — | — | Portail propre, lecture prévue |
| Dossiers internes | Tous | Tous | Affectés | — | Portail propres |
| Diagnostic : communication | Oui | Oui | — | — | Conditions propres |
| Diagnostic : consentement | — | — | — | — | Propriétaire vérifié |
| Diagnostic / intervention / test | — | — | Affecté | — | — |
| Devis rédaction/soumission | Oui | Oui | — | — | — |
| Remise / décision devis | Remise | — | — | — | Décision propre |
| Pièces/stock gestion | Oui | — | Demande + lecture limitée | Oui | — |
| Frais/finance/paiement | Oui | Oui selon action | — | — | Projection propre |
| Rectification/correction/remboursement | Oui | — | — | — | — |
| Restitution | Oui | Oui | — | — | — |
| Documents E76/E77 | Oui | Oui | — | — | Propres vérifiés |
| KPI global / export facultatif | Oui | — | — | — | — |

Les accès techniques complémentaires (ex. statut accord pour T, lecture de tests, historique, logistique dossier pour S, données financières précises pour C) restent ouverts ; « — » signifie pas de permission ajoutée ici, pas une révocation d'un droit déjà validé. Vérifier la matrice API pour chaque opération.

## Projections
G/R : uniquement champs nécessaires et autorisés par opération ; T : dossier affecté et références nécessaires, pas de coordonnées privées ni accès générique comptes/finance ; S : informations logistiques et références autorisées, pas de données privées client ; C : projections propriétaires, jamais modèle interne, coût CUMP, brouillon, note interne ou preuves brutes. Pas de champ caché simplement en CSS. Autoriser champs via Resources/listes blanches et scope SQL avant recherche/count/page ; vérifier parent/enfant pour toute ULID, y compris docs, export et téléchargement. Éviter la jointure par nom ou identifiant interne. Tous les clients actifs vérifiés pour opérations métier ; compte inactif bloqué.

## Pipeline et refus
Session → compte actif → vérification → rôle → scope objet/collection → forme → Policy d'action → gardes et relecture sous transaction → projection. Ordre exact middleware/validation à vérifier pour éviter l'oracle d'existence ; aucune erreur de champ/état ne révèle une ressource confidentielle. 401 session absente/expirée ; 403 rôle incompatible/non vérifié/inactif session encore détectée ; 404 absent ou hors scope ; 409 état métier ; 422 forme ; 419 CSRF. Référence : [codes v0.17](../api-design/03-erreurs.md).

Exemple E39 : seul C propriétaire actif vérifié, dossier et version liés, version soumise en vigueur, avant échéance serveur, une décision terminale ; transaction TX09 décision + preuve + réservation complète ou ATTENTE_PIECES. Aucun G/R/T ne décide. L'insuffisance stock ne supprime pas l'accord.

FE-O03–12 et CT-09 restent ouverts. Toute extension de projection ou d'endpoint est à valider séparément.



---

## Original file: `docs/04-architecture/security-design/05-data-protection-owasp.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/05-data-protection-owasp.md)

# Protection des données et abus — SEC-06/10

## Mesures multicouches
| Risque | Mesure de conception | Vérification future |
|---|---|---|
| Injection SQL | Requêtes paramétrées, liste blanche sort/colonnes, aucune concaténation entrée | Payloads invalides et tri non autorisé |
| XSS | Échappement React/HTML, pas d'injection HTML brute, CSP à définir | Contenu hostile dans champs/devis |
| CSRF/fixation | Sanctum, token, rotation session | Token absent/ancien, session fixation |
| BOLA/IDOR | Scope + Policy parent/enfant, 404 confidentiel | Deux clients, T non affecté, S hors scope |
| Mass assignment | Form Request/DTO explicites, clés inconnues refusées | Rôle/état/auteur/total injecté |
| Brute force/abus | Limiteurs centralisés, réponse générique | 429 et aucun effet métier |
| Secrets | Hors Git/bundle/actions/logs, accès restreint, rotation exploitation | Scan et revue des payloads/erreurs |
| Mauvaise configuration | HTTPS, APP_DEBUG=false, webroot public uniquement, proxy de confiance | Requête directe fichiers/config, erreur 500 |
| Données privées/cache | Cache-Control: no-store candidat, purge Redux, pas de persistance privée | Retour arrière, autre session, documents |
| CSV injection | Neutraliser formules et échapper champs si export CU40 retenu | = + - @ et caractères de contrôle |
| Clickjacking / fuite référent | frame-ancestors, nosniff, Referrer-Policy et HSTS après validation HTTPS | Contrôler headers Apache |
| Abus de volume | Pagination 20/100, corps/temps/export bornés à définir | Limites, pas de déni de service par requête |

Les headers exacts, exceptions et déploiement CSP (y compris Bootstrap/assets) restent à tester ; CORS permissif et cookies inter-domaines non nécessaires. Le cookie session HttpOnly ne protège pas contre toutes actions XSS. Ne pas masquer les défauts par des guards React.

## Rate limiting — seuils candidats, non normatifs
| Opération | Proposition initiale |
|---|---|
| Login | 5 échecs/minute par couple compte normalisé + IP, avec limites complémentaires indépendantes à définir |
| Inscription | 5 demandes/heure/IP |
| Renvoi | Intervalle 60 s, 5/heure/compte |
| Vérification | 10 tentatives/minute/compte |
| Lectures API | 120/minute/utilisateur |
| Mutations API | 30/minute/utilisateur |

Utiliser clés non sensibles (identifiant interne ou clé pseudonymisée pour entrée de login), IP issue uniquement de proxy fiable, stockage central partagé (choix précis ouvert), TTL et 429 RATE_LIMITED / Retry-After si connu. Distinguer échecs de login et requêtes réussies. Un limiteur n'est ni contrôle d'autorisation ni mécanisme idempotent ; éviter les verrouillages permanents exploitables contre un tiers. Les seuils et politiques IPv6/NAT, cache, reset, métriques, fallback panne et limites complémentaires restent à éprouver. Aucun seuil candidat n'est réputé approuvé.

## Données personnelles
Minimisation à la collecte, séparation des projections et journaux, accès par besoin, pas d'export massif sans validation, données fictives pour démo/tests. Sauvegardes et environnements séparés, accès et chiffrement au repos selon conception 4.9 ; aucune donnée réelle ni secret de production en développement. Politique de rétention et obligations applicables à vérifier ; pas de garantie juridique.



---

## Original file: `docs/04-architecture/security-design/06-digital-evidence.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/06-digital-evidence.md)

# Preuves numériques — SEC-11

## Principes validés
Snapshots historiques immuables, versionnés et transactionnels. Identité, date UTC serveur, portée et montants obtenus/recontrôlés côté Laravel. Toute écriture de preuve requise échouée implique rollback de l'opération associée. Les notifications après commit ne sont pas une preuve. Une confirmation applicative n'est pas une signature électronique qualifiée ni une garantie de non-répudiation juridique.

| Fait | Contenu à figer / source métier existante |
|---|---|
| Accord diagnostic (E30, D26) | Dossier, signataire propriétaire vérifié, version/snapshot conditions, montant et date ; preuve_accord |
| Décision devis (E39, D34/D41) | Version soumise figée, contenu et total, choix, décideur, échéance et date serveur ; décision historique unique |
| Frais réels (D38) | Autorisation, justificatif, sources, sortie/coût historique, quantité nette, temps effectif et taux historique si applicable |
| Finalisation (D38-F) | Politique versionnée, issue, accord/devis applicable, postes/sources, quantités, coûts, arrondis, remise, plafond et total ; base_calcul |
| Rectification (D43) | Même situation, ancienne/nouvelle base, ancien/nouveau montant, auteur/date/motif/preuves ; avant paiement historique et restitution |
| Paiement / correction (D29) | Original, montant exact, acteur/date, motif, confirmation réelle si applicable, décision dette ; aucun original effacé |
| Restitution (CU33) | Dossier, confirmation remise, auteur, date et état ; contrôle solde et autres gardes |
| Investigations D32 | Journal technique append-only, auteur T affecté, constats/conclusion éventuelle |

Exemple documentaire de snapshot interne (pas un payload OpenAPI) :
```json
{
  "schema_version": 1,
  "type": "ACCORD_DIAGNOSTIC",
  "dossier_id": "<ULID>",
  "signataire_id": "<ULID>",
  "version_conditions": "v1",
  "montant_accepte": "100.00",
  "devise": "MAD",
  "decision": "ACCEPTE",
  "accepte_le": "2026-12-08T20:00:00.000000Z"
}
```
Les références et données obligatoires doivent permettre de retrouver le contenu réellement présenté, pas seulement une version mutable. Les clés, version de schéma, canonicalisation et encodage exacts restent candidats. Decimal et dates conformes à API/BD ; aucune conversion float. D38-F conserve ancienne/nouvelle base lors de D43 ; pas d'effacement de l'historique par mise à jour du snapshot courant.

## Intégrité et accès
Empreinte SHA-256 d'un contenu canonique : option candidate, non validée comme mécanisme définitif. Un hash seul n'empêche pas un acteur capable de modifier à la fois données et empreinte. Contrôle d'accès, immuabilité métier, privilèges SQL restreints, sauvegardes et vérifications d'intégrité sont complémentaires ; HMAC, clé séparée, chaînage ou stockage externe à décider selon risque, sans obligation de blockchain. Les preuves opaques ne sont pas autorisées par leur seule possession : vérifier provenance, périmètre et référence. Aucun fichier, téléchargement ou endpoint de dépôt de justificatifs ajouté ; stockage privé, validation de type/taille, scan et accès à concevoir si pièces jointes retenues. Pas de preuves brutes dans Redux ni de modèle Eloquent exposé.

D38 taux chiffrés, unités commerciales, représentation temps/taux, pertes non atelier, frais avant début, preuve structurée et modalités D45 restent ouverts. MPD et OpenAPI inchangés. Rapprochement des gestes physiques et idempotence 4.8.



---

## Original file: `docs/04-architecture/security-design/07-audit-logging.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/07-audit-logging.md)

# Journal technique, audit et rétention — SEC-12

## Séparation des historiques
| Source | Rôle | Persistance |
|---|---|---|
| Security logs | Authentification, refus, throttling, anomalies et erreurs nettoyées | Journal technique d'exploitation distinct ; ne pas y écrire un secret |
| journal_technique (BD-03) | Événements métier transversaux dont investigations D32 et activité D39 | Append-only, même transaction que fait métier requis |
| Historiques spécialisés | HistoriqueStatut, stock, interventions et autres faits métier | Sources normatives existantes ; jamais remplacées par journal générique |
| Audit finance | Paiements, corrections, rectifications, preuves/bases historiques | Originaux immuables ; projections contrôlées |

Structure existante (9 colonnes) : id BIGINT UNSIGNED, type_entite VARCHAR(64), entite_id BIGINT UNSIGNED, type_evenement VARCHAR(64), survenu_le DATETIME(6) UTC, origine VARCHAR(32), auteur_id BIGINT UNSIGNED nullable, dossier_id BIGINT UNSIGNED nullable, donnees JSON. FK auteur/dossier RESTRICT, cible polymorphe contrôlée par service et vérification d'appartenance. Aucun ajout de colonne.

## Événements et payload
- INVESTIGATION_DIAGNOSTIC (D32) : type_entite DIAGNOSTIC, entite_id interne diagnostic, origine MANUELLE, auteur et dossier requis, constats non vides, conclusion complémentaire facultative ; diagnostic initial inchangé.
- Activité D39 : événement obligatoire de changement, cible utilisateur, auteur G, état avant/après et date ; code candidat ACCOUNT_ACTIVITY_CHANGED, payload versionné, dossier absent.
- Autres événements candidats : changements de configuration et opérations transversales non déjà couvertes par historique spécialisé ; liste et schémas à arbitrer. Aucun nouvel état métier ni code d'API.
- Événements de sécurité (succès/échec login, révocation, refus Policy, limite) : logs d'exploitation minimisés ; pas de doublon nécessaire dans le journal métier. Tentative refusée ≠ événement de succès.

Exemple de donnees candidat : `{"schema_version":1,"constats":"Exemple fictif","conclusion_complementaire":null}`. L'origine, l'auteur, la cible et l'heure sont résolus par serveur ; le client ne choisit pas le type d'événement. Registre des schémas et versions à préciser ; validation allowlist avant insertion. Append-only : aucun PATCH/DELETE générique, aucune réécriture ou effacement de preuve ; privilèges d'insertion/lecture adaptés, compte de migration séparé et contrôles renforcés à spécifier. Pas de cible orpheline. Lecture par scope et projection, droits fins non décidés.

## Rétention
Politique validée dans son principe : limiter conservation selon finalité, préserver preuves requises, définir archivage/effacement autorisés, distinguer données techniques et historiques. Valeurs candidates seulement : purge régulière sessions expirées ; jetons consommés/expirés après 7 jours ; logs sécurité 90 jours ; preuves et finance selon obligations/finalité à valider. Les délais, legal hold, restauration et purge des sauvegardes, anonymisation éventuelle et conformité marocaine restent ouverts. Aucun effacement automatique de preuve métier requis ; ne pas supprimer arbitrairement un historique au titre d'une durée de log. Aucun nouveau droit de lecture ni accès public aux journaux.

## Journalisation sûre
Request_id de corrélation non secret, type événement, résultat, heure et acteur/référence minimaux si autorisés. Pas de password/hash, token brut, session brute, cookie, headers auth, corps brut, justificatif, trace SQL ou donnée personnelle non nécessaire. Les logs doivent être protégés des injections CR/LF, de l'accès non autorisé et des modifications ; échec de log d'exploitation géré sans prétendre à une preuve métier. Si preuve obligatoire indisponible, rollback métier. Les détails d'accès, surveillance, privilèges et archivage sont 4.8–4.9.



---

## Original file: `docs/04-architecture/security-design/08-security-tests.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/08-security-tests.md)

# Tests de sécurité candidats — v0.18

Les SEC-T ci-dessous sont identifiants locaux de conception (pas des nouveaux T officiels). PHPUnit / tests HTTP Laravel et MySQL pour intégrité/concurrence, Vitest/RTL pour UI et Playwright ensuite ; aucun exécuté. Les seuils et formats candidats devront être fixés avant assertions définitives.

| ID | Scénario | Attendu | Liens |
|---|---|---|---|
| SEC-T01 | Authentification valide/incorrecte/inactive, fixation | Rotation, réponse uniforme au login, aucun accès inactif | T09/T10 |
| SEC-T02 | Horloge serveur : 30 min idle, 8 h absolues, activité et rotation | Refus aux bornes, pas de prolongation absolue | SEC-02 |
| SEC-T03 | Deux sessions, logout d'une puis désactivation/réactivation | Logout session courante ; désactivation toutes ; aucune résurrection | T86/FET-05 |
| SEC-T04 | Course requête en vol/écriture tardive session/désactivation | Aucun nouvel accès ni commande validée après révocation selon linéarisation 4.8 | SEC-02/07 |
| SEC-T05 | Password 14/15/128/129, hash, E09, logs | Bornes, Argon2id, aucun secret Redux/response/log | ENF-01/FET-05/06 |
| SEC-T06 | CSRF absent/incorrect, session expirée, 419 | Refus, aucune écriture, aucun replay automatique | FET-06/07 |
| SEC-T07 | Inscription rôle injecté, e-mail doublon, historique similaire | Aucun rôle interne ni rattachement, unicité | T21/T22 |
| SEC-T08 | Jeton correct, faux, autre compte, expiré à 24h, rejoué | Seul bon jeton non consommé vérifie ; GET sans effet | T46/T60 |
| SEC-T09 | Deux confirmations concurrentes, désactivation/renvoi | Au plus une validation ; règles de renvoi à fixer | SEC-05/T86 |
| SEC-T10 | Limiteurs login/inscription/renvoi/lecture/mutation | 429 et pas d'effet ; seuils à fixer | ENF-25 |
| SEC-T11 | Désactiver dernier gérant, deux G concurrents | Au moins un G actif ; contrôle transactionnel 4.8 | T47/T86 |
| SEC-T12 | C A lit B (dossier, version, reçu), T non affecté, S finance | 404 confidentiel ou 403 selon rôle, aucune fuite | T06/T48 |
| SEC-T13 | Scope avant filtre/count, payload et projection par rôle | Pas de total ou champs hors périmètre, champs injectés refusés | ENF-02/03/05 |
| SEC-T14 | G/R signe pour C ; horloge client modifiée ; tarif changé | Refus ; preuve serveur immuable | T61/T70/T44 |
| SEC-T15 | Échec insertion preuve après décision | Rollback complet ; aucun succès ni notification fausse | ENF-16/33 |
| SEC-T16 | D32/D39 append-only, cible invalide, tentative edit/delete | Trace atomique, refus réécriture et cible orpheline | T74/T86 |
| SEC-T17 | D38/D43 snapshot, correction et paiement historique | Bases avant/après, originaux et plafond conservés | T84/T93–96/T100 |
| SEC-T18 | XSS/injection SQL/CSV, erreurs, logs et cache | Pas d'exécution ni secret/donnée hors scope ; export si retenu | ENF-04/05 |
| SEC-T19 | Job vérification, secret queue/failed job, panne | Pas de token brut persistant ; livraison non garantie ; stratégie 4.8 | SEC-05/10 |
| SEC-T20 | Rétention, purge session/jeton/log et sauvegarde | Expiration indépendante purge, aucune preuve requise détruite ; délais candidats | SEC-12/ENF-19 |

Preuves d'exécution futures : dataset fictif, version/environnement, rapport par test avec résultat réel, contrôles DB après échec, captures nettoyées et compteurs. Tester API directement sans UI ; les contrôles mockés ne démontrent pas intégrité serveur. Les 100 T et 16 FET restent inchangés ; CT-15 minimum six tests passants non satisfait par cette spécification.



---

## Original file: `docs/04-architecture/security-design/09-traceability-matrix.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/09-traceability-matrix.md)

# Traçabilité sécurité — v0.18

Matrice de contribution documentaire, pas preuve de conformité. Les liens T officiels sont repris sans renumérotation ; SEC-T locaux renvoient à [08](08-security-tests.md).

| SEC | Référentiel | CU / API / périmètre | ENF | Tests existants | SEC-T / diagramme |
|---|---|---|---|---|---|
| 01 | AT-12, AG-07 | CU01 / E01–04 | 01,04,09 | T09,T10 | 01–03 / DSEC-02 |
| 02 | D39, FE-03/05/07 | CU01/04 / E02–04,E12 | 02,04 | T10,T86,FET-05 | 02–04 / DSEC-02 |
| 03 | AT-12, FE-08 | CU01/02/04 / E02,E05,E09 | 01 | FET-05/06 | 05 / DSEC-03 |
| 04 | API-06, FE-07 | CU01–03 / E01–07 | 04,05 | FET-06/07 | 06 / DSEC-03 |
| 05 | D25,D39, EF-31 | CU02/03 / E05–07 | 28,32 | T22,T46,T60,T86 | 07–09,19 / DSEC-03 |
| 06 | EF-31, API-05 | Login, inscription, vérification et API | 25 | T21 | 10 / DSEC-01 |
| 07 | D39,RG80,EF-03 | CU04 / E12 | 02,18,28 | T47,T86 | 03,04,11 / DSEC-02 |
| 08 | D23–45,BK,API-08 | Tous CU, E01–93 selon scope | 02,05,26 | T06,T28,T61 | 12–15 / DSEC-01 |
| 09 | API-08,FE-O03/04/07/08 | CU08/34/35/38 / projections et docs | 03 | T06,T48 | 12,13 / DSEC-01 |
| 10 | AT-12,AG-07,FE-07 | Transport, erreurs et toutes entrées/sorties | 01,04,05,25 | FET-05/06 | 05,06,18,19 / DSEC-01 |
| 11 | D26,D38,D43,BD-09 | CU11/15/16/28–33 / E30,E39,E68,E70 et opérations associées | 16,17,18,27,30,31,33 | T23,T61,T70,T84,T93–96 | 14,15,17 / DSEC-04 |
| 12 | BD-03,D32,D39,BD-12 | CU04/12, historiques, audit transversal | 18,19,30 | T74,T86,T100 | 16,20 / DSEC-04 |

## CT et invariants
CT-01 (Laravel autorité), CT-04 (refus explicite), CT-11 (guards SPA), CT-19 (rôles), CT-20 (HTTPS et deep links), CT-15 (tests à exécuter) : contribution seulement. CT-09, FE-O02–12, CT-03 preuve de CRUD, O11/O12 inchangés.
- API : 93 opérations, 74 chemins, OpenAPI v0.17 inchangé. E93 FE-11 conservé. Aucune route reset, MFA, changement e-mail, upload, lecture générique journal ni droit supplémentaire.
- BD : 31 tables métier/support, 256 colonnes, 19 tables avec ULID public préservés. Structures infrastructure sessions et jetons à spécifier ; aucune migration.
- D38/D43 : taux/temps/preuves résiduels ouverts ; plafond et rectification préservés.
- 4.8 : frontières TX, sérialisation des gardes, outbox, idempotence, D44 et rapprochement physique ; aucune solution implicitement validée.



---

## Original file: `docs/04-architecture/security-design/10-security-decisions.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/10-security-decisions.md)

# Registre SEC — décisions validées v0.18

Validation explicite le 8 décembre 2026. Les détails ci-dessous non repris dans la validation explicite sont des modalités candidates ou des conséquences nécessaires des exigences préexistantes ; ils ne constituent pas de nouveaux arbitrages métier.

| ID | Décision validée | Limite / conséquence |
|---|---|---|
| SEC-01 | Database Session Driver | Structure d'infrastructure hors MPD métier ; DDL et exploitation à spécifier. |
| SEC-02 | 30 min d'inactivité, 8 h maximum, rotation et révocation | Expiration serveur indépendante du navigateur ; configuration précise et tests à réaliser. |
| SEC-03 | Argon2id, longueur 15–128 caractères | Paramètres mémoire/temps, métriques et contrôle de mots de passe compromis à définir. |
| SEC-04 | Sanctum même origine, sans replay automatique | Session et CSRF existants ; aucune route ajoutée. |
| SEC-05 | Jeton opaque haché, 24 h, usage unique | Liaison compte/adresse selon CU03 ; format, rotation au renvoi et stockage détaillés candidats. |
| SEC-06 | Rate limiting avec seuils candidats | Aucun seuil numérique rendu normatif par cette validation. |
| SEC-07 | Protection dernier gérant, révocation des sessions | D39 préservée ; auto-désactivation hors dernier gérant à arbitrer ; concurrence 4.8. |
| SEC-08 | RBAC + périmètre + Policies + règles métier | Pas de bypass du gérant, autorité Laravel. |
| SEC-09 | Projections minimales, extensions API séparées | Droits fins FE-O03/04/07/08 et autres écarts non clos. |
| SEC-10 | Protection multicouche et aucun secret exposé | Paramétrage Apache/CSP, secrets et vérifications opérationnelles à préciser. |
| SEC-11 | Snapshots immuables, versionnés et transactionnels | Format exact et intégrité cryptographique renforcée candidats ; pas de signature qualifiée imposée. |
| SEC-12 | Journal append-only, séparation des historiques et politique de rétention | Rétention chiffrée et catalogue exhaustif d'événements à valider. |

## Registre des arbitrages résiduels (SEC-O locaux, non nouvelles D)

| ID | Point ouvert | Suite |
|---|---|---|
| SEC-O01 | DDL sessions/jetons/cache, atomicité révocation et courses de session, sémantique activité, purge | 4.8–4.9 ; aucune migration |
| SEC-O02 | Paramètres Argon2id, mots de passe compromis, récupération, MFA, normalisation e-mail | 4.9 / validation séparée ; pas de nouvelles routes |
| SEC-O03 | Entropie 256 bits/SHA-256, transport du lien, invalidation au renvoi, cadence et stockage de jetons/queues | Modalités candidates ; 4.8–4.9 |
| SEC-O04 | Seuils anti-abus, clés, proxy de confiance, cache et réponse homogène | 4.9 |
| SEC-O05 | Auto-désactivation hors dernier gérant, changement e-mail, workflow récupération | Validation séparée ; aucun endpoint |
| SEC-O06 | Projections T/S, documents, finance/portail et droits fins | FE-O03/04/07/08/09/12, autres écarts préservés |
| SEC-O07 | Références de preuve, justificatifs et pièces jointes éventuelles, preuve temps/taux D38, format base_calcul, contrôle d'intégrité | 4.8 et arbitrage métier ; MPD/API inchangés |
| SEC-O08 | Catalogue journal complet, privilèges SQL, contrôle append-only renforcé, accès, conservation/archivage et effacement conforme | 4.8–4.9 et validation juridique |
| SEC-O09 | Déploiement, TLS, CSP, headers, paramètres cookies, exploitation et contrôles effectifs | 4.9 |
| SEC-O10 | Idempotence, verrouillage, outbox, réconciliation gestes réels, D44 | 4.8 |
| SEC-O11 | CT-09, charte/variantes, O11/O12, fiscalité et autres modalités D45 | inchangés |

D38-A–F, D39–45, AT, AG, BD, BK, API et FE validés préservés. Aucune extension API ou MPD métier validée.



---

## Original file: `docs/04-architecture/security-design/README.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/README.md)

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



---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-01.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-01.puml)

```plantuml
@startuml
top to bottom direction
skinparam shadowing false
title DSEC-01 — Architecture de sécurité (v0.18)
component "React SPA / guards" as UI
component "Apache / HTTPS" as WEB
component "Sanctum / session / CSRF / limites" as AUTH
component "Policy / scope / DTO" as POL
component "Workflow / transaction" as TX
component "MySQL / faits et preuves" as DB
component "Audit et logs séparés" as LOG
UI --> WEB : requête
WEB --> AUTH : même origine
AUTH --> POL : acteur vérifié
POL --> TX : commande autorisée
TX --> DB : commit atomique
TX --> LOG : trace filtrée
@enduml
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-01.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-01.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 706" width="760" height="706" role="img" aria-labelledby="title"><title id="title">DSEC-01 — Architecture de sécurité (v0.18)</title><defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#45657b"/></marker></defs><rect width="760" height="706" fill="white"/><text x="380" y="30" text-anchor="middle" font-size="19" font-weight="bold" font-family="sans-serif" fill="#172b3a">DSEC-01 — Architecture de sécurité (v0.18)</text><path d="M380 107 V151" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="134" font-family="sans-serif" font-size="12" fill="#334a5b">requête</text><path d="M380 195 V239" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="222" font-family="sans-serif" font-size="12" fill="#334a5b">même origine</text><path d="M380 283 V327" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="310" font-family="sans-serif" font-size="12" fill="#334a5b">acteur vérifié</text><path d="M380 371 V415" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="398" font-family="sans-serif" font-size="12" fill="#334a5b">commande autorisée</text><path d="M380 459 V503" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="486" font-family="sans-serif" font-size="12" fill="#334a5b">commit atomique</text><path d="M590 438 H640 V614 H592" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="650" y="526" font-family="sans-serif" font-size="11" fill="#334a5b" transform="rotate(90 650 526)" text-anchor="middle">trace filtrée</text><rect x="170" y="65" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="91" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">React SPA / guards</text><rect x="170" y="153" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="179" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Apache / HTTPS</text><rect x="170" y="241" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="267" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Sanctum / session / CSRF / limites</text><rect x="170" y="329" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="355" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Policy / scope / DTO</text><rect x="170" y="417" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="443" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Workflow / transaction</text><rect x="170" y="505" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="531" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">MySQL / faits et preuves</text><rect x="170" y="593" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="619" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Audit et logs séparés</text></svg>
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-02.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-02.puml)

```plantuml
@startuml
top to bottom direction
skinparam shadowing false
title DSEC-02 — Cycle de vie des sessions (v0.18)
component "Anonyme" as AN
component "Login / rotation" as LOGIN
component "Session active / limites serveur" as ACTIVE
component "Logout / expiration / désactivation" as OUT
component "Révocation / purge Redux" as REVOKE
AN --> LOGIN : identifiants + CSRF
LOGIN --> ACTIVE : succès
ACTIVE --> OUT : fin / refus
OUT --> REVOKE : invalidation
REVOKE --> AN : nouvelle connexion requise
@enduml
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-02.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-02.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 530" width="760" height="530" role="img" aria-labelledby="title"><title id="title">DSEC-02 — Cycle de vie des sessions (v0.18)</title><defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#45657b"/></marker></defs><rect width="760" height="530" fill="white"/><text x="380" y="30" text-anchor="middle" font-size="19" font-weight="bold" font-family="sans-serif" fill="#172b3a">DSEC-02 — Cycle de vie des sessions (v0.18)</text><path d="M380 107 V151" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="134" font-family="sans-serif" font-size="12" fill="#334a5b">identifiants + CSRF</text><path d="M380 195 V239" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="222" font-family="sans-serif" font-size="12" fill="#334a5b">succès</text><path d="M380 283 V327" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="310" font-family="sans-serif" font-size="12" fill="#334a5b">fin / refus</text><path d="M380 371 V415" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="398" font-family="sans-serif" font-size="12" fill="#334a5b">invalidation</text><path d="M590 438 H640 V86 H592" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="650" y="262" font-family="sans-serif" font-size="11" fill="#334a5b" transform="rotate(90 650 262)" text-anchor="middle">nouvelle connexion requise</text><rect x="170" y="65" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="91" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Anonyme</text><rect x="170" y="153" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="179" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Login / rotation</text><rect x="170" y="241" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="267" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Session active / limites serveur</text><rect x="170" y="329" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="355" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Logout / expiration / désactivation</text><rect x="170" y="417" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="443" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Révocation / purge Redux</text></svg>
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-03.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-03.puml)

```plantuml
@startuml
top to bottom direction
skinparam shadowing false
title DSEC-03 — Authentification Sanctum (v0.18)
component "GET /sanctum/csrf-cookie" as CSRF
component "204 / XSRF-TOKEN" as COOKIE
component "POST /login + X-XSRF-TOKEN" as POST
component "200 / session régénérée" as SESSION
component "GET /api/v1/me" as ME
component "200 / rôle et vérification" as GUARD
component "401 / 403 / 419 / 429" as FAIL
CSRF --> COOKIE : serveur
COOKIE --> POST : Axios
POST --> SESSION : si valide
SESSION --> ME : bootstrap
ME --> GUARD : projection
POST --> FAIL : refus / pas de replay
@enduml
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-03.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-03.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 706" width="760" height="706" role="img" aria-labelledby="title"><title id="title">DSEC-03 — Authentification Sanctum (v0.18)</title><defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#45657b"/></marker></defs><rect width="760" height="706" fill="white"/><text x="380" y="30" text-anchor="middle" font-size="19" font-weight="bold" font-family="sans-serif" fill="#172b3a">DSEC-03 — Authentification Sanctum (v0.18)</text><path d="M380 107 V151" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="134" font-family="sans-serif" font-size="12" fill="#334a5b">serveur</text><path d="M380 195 V239" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="222" font-family="sans-serif" font-size="12" fill="#334a5b">Axios</text><path d="M380 283 V327" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="310" font-family="sans-serif" font-size="12" fill="#334a5b">si valide</text><path d="M380 371 V415" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="398" font-family="sans-serif" font-size="12" fill="#334a5b">bootstrap</text><path d="M380 459 V503" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="486" font-family="sans-serif" font-size="12" fill="#334a5b">projection</text><path d="M590 262 H640 V614 H592" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="650" y="438" font-family="sans-serif" font-size="11" fill="#334a5b" transform="rotate(90 650 438)" text-anchor="middle">refus / pas de replay</text><rect x="170" y="65" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="91" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">GET /sanctum/csrf-cookie</text><rect x="170" y="153" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="179" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">204 / XSRF-TOKEN</text><rect x="170" y="241" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="267" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">POST /login + X-XSRF-TOKEN</text><rect x="170" y="329" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="355" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">200 / session régénérée</text><rect x="170" y="417" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="443" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">GET /api/v1/me</text><rect x="170" y="505" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="531" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">200 / rôle et vérification</text><rect x="170" y="593" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="619" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">401 / 403 / 419 / 429</text></svg>
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-04.puml`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-04.puml)

```plantuml
@startuml
top to bottom direction
skinparam shadowing false
title DSEC-04 — Production et conservation des preuves (v0.18)
component "Décision / commande" as DEC
component "Policy / garde / auteur serveur" as CHECK
component "Snapshot versionné / UTC" as SNAP
component "Écriture métier + preuve" as WRITE
component "Commit / résultat confirmé" as COMMIT
component "Échec / rollback sans succès" as FAIL
DEC --> CHECK : contrôle
CHECK --> SNAP : autorisé
SNAP --> WRITE : transaction
WRITE --> COMMIT : succès
WRITE --> FAIL : échec
@enduml
```


---

## Original file: `docs/04-architecture/security-design/diagrams/DSEC-04.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/04-architecture/security-design/diagrams/DSEC-04.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 618" width="760" height="618" role="img" aria-labelledby="title"><title id="title">DSEC-04 — Production et conservation des preuves (v0.18)</title><defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#45657b"/></marker></defs><rect width="760" height="618" fill="white"/><text x="380" y="30" text-anchor="middle" font-size="19" font-weight="bold" font-family="sans-serif" fill="#172b3a">DSEC-04 — Production et conservation des preuves (v0.18)</text><path d="M380 107 V151" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="134" font-family="sans-serif" font-size="12" fill="#334a5b">contrôle</text><path d="M380 195 V239" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="222" font-family="sans-serif" font-size="12" fill="#334a5b">autorisé</text><path d="M380 283 V327" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="310" font-family="sans-serif" font-size="12" fill="#334a5b">transaction</text><path d="M380 371 V415" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="392" y="398" font-family="sans-serif" font-size="12" fill="#334a5b">succès</text><path d="M590 350 H640 V526 H592" fill="none" stroke="#45657b" stroke-width="1.5" marker-end="url(#arr)"/><text x="650" y="438" font-family="sans-serif" font-size="11" fill="#334a5b" transform="rotate(90 650 438)" text-anchor="middle">échec</text><rect x="170" y="65" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="91" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Décision / commande</text><rect x="170" y="153" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="179" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Policy / garde / auteur serveur</text><rect x="170" y="241" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="267" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Snapshot versionné / UTC</text><rect x="170" y="329" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="355" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Écriture métier + preuve</text><rect x="170" y="417" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="443" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Commit / résultat confirmé</text><rect x="170" y="505" width="420" height="42" rx="8" fill="#eef4f7" stroke="#45657b"/><text x="380" y="531" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#172b3a">Échec / rollback sans succès</text></svg>
```
