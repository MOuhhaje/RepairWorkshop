# INIT-R02 — Next.js App Router (validé le 10 décembre 2026)

RepairWorkshop est un produit professionnel. Le cahier OFPPT et CT-01–26 restent des sources historiques du mini-projet distinct, non des critères bloquants du produit. GP-12 confirmé ; exigences métier EF/ENF, critères d'acceptation, SEC/TR, OpenAPI v0.19, MPD, UX et arbitrages résiduels restent applicables. Aucun changement non demandé de technologie ou règle. INIT-R01 (Router 7) abandonné.

| Référence | Révision |
|---|---|
| AT-03 | React 19.2 conservé, rendu App Router |
| AT-06 | Next App Router remplace React Router |
| AT-10 | Next 16.5.1 / Turbopack remplace Vite applicatif |
| AT-16 / AG-05/06 | Même origine, monorepo, serveur Node standalone, pas de fallback SPA |
| FE-02/03/09 | File-based routing, layouts, paramètres Next ; mêmes URL, filtres, rôles |
| FE-04–08 | Store factory par provider, thunks/selectors conservés |
| FE-10 | CG v2.0 inchangée, shadcn base-nova RSC, Tailwind PostCSS |
| INIT-01/02/05/06/07/08 | Next 16.5.1 conditionnel à audit/build, TS6 strict, alias sans baseUrl |
| OP-07/11 | Port 3000, HMR Next, QA Docker, sept services/jobs différés |

L'avenant prévaut uniquement sur ces points ; les versions antérieures des documents et diagrammes restent historiques. Pas d'obligation de nombre de commits, hooks ou bibliothèques issue du cahier académique. Pas d'abandon des exigences professionnelles de qualité ou de traçabilité.

## Architecture
```text
frontend/src/
  app/
    layout.tsx, page.tsx, not-found.tsx, providers.tsx
    (auth)/login/page.tsx, register/page.tsx, verify-email/page.tsx (futur)
    (workshop)/app/layout.tsx, dashboard/page.tsx, repair-cases/[caseId]/... (futur)
    portal/layout.tsx, repair-cases/[caseId]/quotes/[versionId]/page.tsx (futur)
    store/ (factory, hooks)
    providers/ (theme)
  features/ (domaines existants)
  shared/ (api, ui, hooks, utils, types)
  styles/, assets/
```
Toutes les URL FE-02/03 sont conservées ; groupes invisibles, :id devient [id] en source. Layouts, loading/error et guards à leurs lots ; pages métier non implémentées renvoient 404. Laravel seul décide droits/rôles/propriété/phase. Données privées côté client Redux/thunks/Axios, aucun cache RSC partagé, token Redux, secret NEXT_PUBLIC_, Server Action ou route handler métier. Pas de second backend ni SSR de données privées. Prévention de préchargement des URL sensibles ; traitement des tokens au lot SEC. Store makeStore par provider, aucun singleton serveur. Thème hydraté avec état initial déterministe et lecture locale après montage. Page racine technique temporaire, /me futur.

## Infrastructure
Next 16.5.1 (manifest Node >=20.9, React 19 accepté), React 19.2.9, TS 6.0.3, Node24/npm11, Tailwind/PostCSS 4.3.5. Sources : https://github.com/vercel/next.js/tree/v16.5.1 ; https://redux.js.org/usage/nextjs ; https://tailwindcss.com/docs/installation/framework-guides/nextjs ; https://nextjs.org/docs/app/guides/self-hosting . Vitest peut dépendre de Vite en transitif pour tests uniquement. Output standalone préparé, pas de déploiement. Frontend privé port 3000. Apache réserve /api/*, /sanctum/*, /up et POST /login/logout à Laravel ; navigation GET/HEAD et assets _next vers Next, HMR loopback, aucun POST Next ni proxy source. Worker/scheduler désactivés jusqu'au DDL.

## Recette
Réutiliser lock Composer exact si absent ; résoudre npm sans Router, audit puis npm ci. Tests du thème, store isolé, 404, typecheck/lint/format/build, démarrage des cinq services et HTTP réel. HMR navigateur et persistance exigent preuves distinctes. Pas de réussite présumée. Budget GP inchangé à ce stade ; coût réel à replanifier si nécessaire. Aucune migration ni feature métier.

## Preuve d'intégration initiale
Run [48612825904](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48612825904) : audits Composer/npm sans avis, 3+5 tests, TS/ESLint/build Next, cinq services et 15 contrôles HTTP réussis. Échec global uniquement Prettier (4 fichiers). Router absent du lock npm. Voir [phase 7.6](../../07-initialization/13-quality-api-contract.md). Aucune certification FT complète ni déploiement.

## Consolidation vérifiée
Commit [4792e8d](https://github.com/MOuhhaje/RepairWorkshop/commit/4792e8df962a9f54061ae74e25aac88ccb94c179), [run 48614815524](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48614815524) : 3 locks versionnés, 5 images de base épinglées, installation sans drift, 10 groupes applicatifs PASS dont Prettier. INIT-R02 techniquement éprouvé sur socle, aucune feature. Contrat historique intact ; 1 erreur Redocly QA-C01 ouverte. Voir [rapport 7.6](../../07-initialization/13-quality-api-contract.md).
