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
└── styles/                   # tokens v2, Tailwind CSS, responsive
```
Chaque feature : pages/, components/, api/, store/ (slice/thunks/selectors), types/ si nécessaire, index.ts public. app compose les écrans inter-features via exports publics ; les composants enfants reçoivent props ; shared ne dépend ni de features ni de app. Aucun import circulaire entre domaines. documents est une feature de lecture transversale proposée, sans nouvelle règle. Les 13 slices suivent AG-06 ; pas de Redux pour état modal ou HTML/Blob.
## Flux
Navigation → paramètres route/URL → sélecteur de critères → thunk GET → Axios → serveur → reducer → selector de vue → props. Mutation explicite → validation locale ergonomique → thunk → résultat confirmé → invalidation des lectures touchées → relecture autorisée. Le serveur reste autorité. Pas de transaction distribuée côté React, pas d'orchestration manuelle des écritures atomiques TX09/TX16/TX22.
## Dépendances
React Router v6.30, React 19.2, TS 6 strict, Redux Toolkit 2 + React Redux 9, Axios 1, Tailwind CSS v4 / shadcn/ui / Base UI (CG-05), Vite 8 (déjà validés). Pas de RTK Query en remplacement des thunks. Bibliothèques graphiques CG-06 selon besoin et compatibilité. Génération de types depuis OpenAPI validée ; version outil à confirmer. Les routes SPA sont anglaises validées, distinctes des chemins API ; textes UI français. Voir [routes](02-routes-ecrans.md).



## Avenant CG-01–08 — 10 décembre 2026
Charte RepairFlow v2.0 validée, Tailwind CSS v4 + shadcn/ui + Base UI remplacent Bootstrap/React Bootstrap (AT-07/FE-10 révisées). Light/Dark/System, Geist/Geist Mono, sidebar rétractable et drawer. Lucide, Sonner, Recharts, TanStack Table, React Hook Form, Zod, Motion et Fontsource retenus selon besoin ; versions et compatibilité à vérifier. [Charte et registre](../../02-design/charte-graphique.md). React 19.2, TS 6, Redux Toolkit/createAsyncThunk, React Router 6.30, Axios, Sanctum, routes, OpenAPI v0.19 et MPD inchangés. Aucun ajout RTK Query, ni passage Router v7 validé. Les CT académiques originales restent historiques ; aucun accord formateur présumé. O11/O12 et autres arbitrages ouverts. Aucun code applicatif ni installation.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
