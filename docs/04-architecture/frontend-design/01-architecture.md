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
