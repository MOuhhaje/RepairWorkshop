# Contraintes techniques et académiques — v0.12 (CT inchangées)

Source : cahier des charges OFPPT M204/C12, sections 2 à 6. D14 fixe le choix parmi MockAPI et Laravel. La phase 4.1 valide les [AT-01–AT-16](../04-architecture/01-technology-decisions.md), dont Laravel 13, PHP 8.5, MySQL 8.4 LTS et Sanctum SPA. Le fournisseur d'hébergement et les détails restent ouverts.

| ID | Contrainte | Vérification |
| --- | --- | --- |
| CT-01 | API Laravel | D14 sélectionne Laravel parmi les deux options autorisées ; vérifier la communication front-end/API. |
| CT-02 | Entités liées | Au moins quatre entités reliées par des relations métier. |
| CT-03 | CRUD | Au moins deux entités avec CRUD complet ; candidats clients et pièces. |
| CT-04 | Refus métier | Au moins trois opérations refusées avec message clair. |
| CT-05 | Redux Toolkit | configureStore ; createSlice par domaine. |
| CT-06 | Asynchronisme | createAsyncThunk et pending, fulfilled, rejected. |
| CT-07 | React Redux | Provider, useSelector, useDispatch. |
| CT-08 | Sélecteurs | Sélecteurs hors composants ; au moins un createSelector mémorisé. |
| CT-09 | Données dérivées | Recherche et filtres via sélecteur ; aucune liste filtrée dans le store. |
| CT-10 | React Router v6 | Au moins six routes avec Routes et Route element. |
| CT-11 | Routage avancé | Paramétrée useParams, protégée, imbriquée Outlet et 404 path=*. |
| CT-12 | Bootstrap | Bootstrap ou react-bootstrap. |
| CT-13 | Animation et assets | Au moins une transition ou keyframes et assets importés de src/assets. |
| CT-14 | Hooks personnalisés | Au moins deux hooks, chacun utilisé au moins deux fois. |
| CT-15 | Tests | Au moins six tests réussis. |
| CT-16 | États de chargement | Chargement, erreur, vide et rempli sur chaque écran chargé. |
| CT-17 | KPI | Au moins quatre indicateurs chiffrés calculés. |
| CT-18 | Filtres URL | Recherche + deux filtres combinables dans l'URL. |
| CT-19 | Rôles | Au moins deux rôles distincts ; cinq retenus par D02/D05. |
| CT-20 | Déploiement | En ligne et F5 sur route interne. |
| CT-21 | Git | Au moins vingt commits lisibles répartis sur toute la période. |
| CT-22 | README | Projet en trois lignes, trois captures, prérequis/installation/lancement serveur et app, comptes de test, réalisé/non réalisé, bugs, architecture et répartition. |
| CT-23 | Document de conception | 3–6 pages : problème/utilisateurs, trois règles, hors périmètre, données, état global JS commenté, tableau Redux/local/calculé, actions/sélecteurs, routes, maquettes/composants/props et répartition. |
| CT-24 | Équipe et avancement | Binôme, trinôme sur dérogation ; travail individuel non autorisé à ce stade. Séance : document, app connectée, CRUD, Redux DevTools, commits des membres. |
| CT-25 | Soutenance | 15 minutes max : 2 problème, 6 démonstration, 2 bilan, 5 questions ; deux rôles, CRUD, refus, filtres URL copiée, KPI vérifié, serveur arrêté, F5 en ligne et time travel Redux ; chaque membre explique le code. |
| CT-26 | Bilan | Comptes composants/slices/thunks/sélecteurs/tests, longueur max, commits par personne, temps estimé, tâches difficiles/faciles, réflexion de 15 lignes ; code et URL déployée. |

## Traçabilité des choix validés

Voir [CT-01–CT-26 ↔ AT](../04-architecture/03-technology-traceability.md). Les obligations académiques ne sont ni réduites ni réputées satisfaites par la sélection technologique. Aucune implémentation ni test exécuté.

Architecture globale v0.13 : [AG-01–AG-12 et traçabilité](../04-architecture/09-architecture-traceability.md). Apache/PHP, monorepo, même origine et environnements isolés documentés ; CT-01–CT-26 inchangées. Aucun code ni test exécuté.

## Consolidation frontend v0.17
[FE-01–12 et CT](../04-architecture/frontend-design/06-traceabilite.md). CT-03 : deux CRUD conditionnels documentés (API-E85 et API-E93) ; preuve applicative attendue. CT-09 : sélecteur de critères URL + filtrage global serveur ; conformité pédagogique à confirmer. CT-15/20/21–26 non réputées satisfaites. Aucun test exécuté.

## Consolidation opérationnelle v0.20
[OP-20 et matrice CT-01–26](../04-architecture/operational-design/16-academic-delivery.md), [stratégie tests](../04-architecture/operational-design/04-testing-strategy.md). E94 et dix headers TR-10 n'altèrent pas les exigences. CT-09 et acceptation pédagogique TypeScript à confirmer ; CT-24/O11 autorisation individuelle non obtenue dans ce référentiel. Aucune contrainte réputée satisfaite sans preuve ; prototype HTML/JS v0.6 distinct, aucun test applicatif exécuté.
