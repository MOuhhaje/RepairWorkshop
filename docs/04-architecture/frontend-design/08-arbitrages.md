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
| FE-10 | Tailwind CSS v4, shadcn/ui, Base UI (CG-05), quatre états UI, accessibilité et responsive ; charte v2.0 validée |
| FE-11 | Valider la proposition DELETE conditionnel des pièces et traiter les autres écarts séparément |
| FE-12 | Vitest/RTL, 16 scénarios candidats, Playwright ensuite ; KPI serveur |

FE-11 : API-E93 DeleteUnusedPart, seul complément approuvé ; FE-O01 résolu contractuellement. FE-O02–12, CT-09, charte, variantes UX, preuve des tests, D44, sécurité, droits fins, représentation D38, cache/timeout, O11/O12 restent ouverts. Noms des composants/thunks et props indicatifs ; aucun fichier applicatif ni test exécuté.



## Avenant CG-01–08 — 10 décembre 2026
Charte RepairFlow v2.0 validée, Tailwind CSS v4 + shadcn/ui + Base UI remplacent Bootstrap/React Bootstrap (AT-07/FE-10 révisées). Light/Dark/System, Geist/Geist Mono, sidebar rétractable et drawer. Lucide, Sonner, Recharts, TanStack Table, React Hook Form, Zod, Motion et Fontsource retenus selon besoin ; versions et compatibilité à vérifier. [Charte et registre](../../02-design/charte-graphique.md). React 19.2, TS 6, Redux Toolkit/createAsyncThunk, React Router 6.30, Axios, Sanctum, routes, OpenAPI v0.19 et MPD inchangés. Aucun ajout RTK Query, ni passage Router v7 validé. Les CT académiques originales restent historiques ; aucun accord formateur présumé. O11/O12 et autres arbitrages ouverts. Aucun code applicatif ni installation.
