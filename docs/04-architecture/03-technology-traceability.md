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
