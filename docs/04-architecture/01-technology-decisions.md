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
| AT-07 | Tailwind CSS v4 + shadcn/ui + Base UI (CG-05) | Design system RepairFlow v2.0, composants accessibles et responsive. | Remplace Bootstrap 5.3 / React Bootstrap 2 pour RepairWorkshop ; CT-12 historique non modifié. |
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
- Frontend : vérifier peerDependencies React 19.2, TypeScript 6 strict, Redux Toolkit 2/React Redux 9, Router 6.30, Tailwind 4, shadcn/ui et Base UI ; compatibilité Vite 8, Vitest et Node 24/npm 11. TypeScript ne remplace pas la validation serveur et le livrable académique conserve l'état global JavaScript commenté. Confirmer acceptation pédagogique TypeScript.
- Redux : données sources et états de requêtes, thunks explicites, listes filtrées dérivées via sélecteurs ; URL comme source des filtres, état local pour formulaires. Pagination et KPI serveur vs client à décider, pas de KPI global calculé sur une seule page. DevTools pour démonstration sur données de test, politique production à définir.
- Sanctum SPA : session serveur et cookies, CSRF, contrôles rôle/ressource/phase côté Laravel. Aucun secret serveur dans bundle ; aucun bearer token persistant dans localStorage comme mode SPA. Même domaine, cible même origine ; routes, session store, flags, révocation, durée et topologie à concevoir.
- Scheduler et Database Queue : distinguer déclenchement et exécution. Prévoir disponibilité du scheduler et du worker, reprise et déduplication ; envoi e-mail local Mailpit uniquement. D44-A–F (v0.19) fixe 48 h par défaut, expiration/libération et relance chaque minute ; détails exploitation ouverts.
- MySQL 8.4 LTS : voir [implications](02-mysql-design-implications.md). Tests de concurrence/contraintes sur même moteur, pas de substitution SQLite pour ces tests.
- Docker Compose : proposition de services PHP/Laravel, MySQL, frontend Node et Mailpit, scheduler/worker selon topologie à définir. Aucune image ni configuration créée. Les dépendances exactes seront verrouillées lors de l'initialisation (composer.lock/package-lock.json).
- Tests : PHPUnit, Vitest et React Testing Library d'abord, Playwright ensuite ; ≥6 tests réussis pour CT-15 et progression selon le plan T01–T100. Les 100 scénarios sont documentés, pas exécutés.

## Outils complémentaires non validés par AT

OP-02/11 (v0.20) retiennent Pint, PHPStan/Larastan, ESLint, Prettier et GitHub Actions ; leurs versions/configurations restent ouvertes. Redocly CLI, openapi-typescript et Bruno sont candidats OP-05. VS Code, Git/GitHub existant, Composer 2, DBeaver, PlantUML, Figma/Penpot, Jira/GitHub Projects, Lucide/Recharts/Sass restent des outils candidats ou déjà utilisés pour la documentation ; aucun ajout installé. Le fournisseur d'hébergement n'est pas choisi.

## Références techniques officielles (points d'entrée)

- [Laravel 13](https://laravel.com/docs/13.x) ; [Sanctum](https://laravel.com/docs/13.x/sanctum) ; [queues](https://laravel.com/docs/13.x/queues) ; [scheduler](https://laravel.com/docs/13.x/scheduling).
- [PHP : versions supportées](https://www.php.net/supported-versions.php), [React](https://react.dev/versions), [TypeScript](https://www.typescriptlang.org/docs/), [Redux Toolkit](https://redux-toolkit.js.org/), [React Redux](https://react-redux.js.org/), [React Router v6](https://reactrouter.com/6.30.1), [Bootstrap 5.3](https://getbootstrap.com/docs/5.3/), [React Bootstrap](https://react-bootstrap.github.io/).
- [MySQL 8.4](https://dev.mysql.com/doc/refman/8.4/en/), [Node.js](https://nodejs.org/en/about/previous-releases), [Vite](https://vite.dev/guide/), [Axios](https://axios-http.com/docs/intro), [Vitest](https://vitest.dev/), [Docker Compose](https://docs.docker.com/compose/).

Les branches sont les choix validés, pas une affirmation de compatibilité exhaustive des versions correctives. Vérification pratique ultérieure ; aucun build ni installation exécutés.


[OP-01–20](operational-design/19-operational-decisions.md) : branches AT conservées, vérification pratique obligatoire à l'initialisation, aucun fallback sans accord.


CG-01–08 : [avenant frontend](frontend-design/09-cg-revision.md). Les choix graphiques sont validés ; les versions correctives et la compatibilité restent ouvertes. CT-12/13 du cahier OFPPT original conservées, aucune conformité présumée du projet principal.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
