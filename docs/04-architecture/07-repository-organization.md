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
Accolades : groupes de sous-dossiers, pas noms littéraux. Un module complexe peut contenir Models, Actions, Services, Contracts, DTOs, Enums, Exceptions selon nécessité ; pas d'abstraction systématique. app assemble, features porte pages/composants/hooks/api/store/types, shared ne dépend pas des features. Exemple dossiers : dossiersSlice.ts, dossiersThunks.ts, dossiersSelectors.ts. Thunks explicites, client Axios central, selectors externes, données filtrées non stockées, URL recherche + deux filtres. Pagination API-07, stratégie Redux/URL FE-04–06 et KPI serveur FE-12 validés ; CT-09 et périodes KPI à confirmer. Document académique JS commenté malgré TS strict. OP-01/02/09–12 (v0.20) fixent les principes lockfiles, qualité, GitHub Flow, CI/CD et sécurité ; configurations et répartition O11 restent ouvertes. Aucun fichier exécutable ajouté.

[Architecture frontend validée v0.17](frontend-design/README.md). Arborescence cible, pas de dossier applicatif créé.


[Conception opérationnelle v0.20](operational-design/README.md) ; aucun fichier exécutable ajouté.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
