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
│   │   ├── features/{auth,users,clients,devices,dossiers,diagnostics,quotes,stock,interventions,finance,settings,dashboard,portal}/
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
Accolades : groupes de sous-dossiers, pas noms littéraux. Un module complexe peut contenir Models, Actions, Services, Contracts, DTOs, Enums, Exceptions selon nécessité ; pas d'abstraction systématique. app assemble, features porte pages/composants/hooks/api/store/types, shared ne dépend pas des features. Exemple dossiers : dossiersSlice.ts, dossiersThunks.ts, dossiersSelectors.ts. Thunks explicites, client Axios central, selectors externes, données filtrées non stockées, URL recherche + deux filtres. KPI/pagination à définir en 4.6. Document académique JS commenté malgré TS strict. Conventions détaillées, lockfiles, branches, CI/CD, secrets et répartition des commits restent ouverts. Aucun fichier exécutable ajouté.
