# Frontend — emplacement réservé

React 19.2 / TypeScript 6 / Vite 8 / Tailwind 4 / shadcn Base UI, à initialiser en phase 7.4 seulement. Aucun package.json, lockfile, code React ni dépendance. Consulter [architecture frontend](../docs/04-architecture/frontend-design/README.md), [avenant CG](../docs/04-architecture/frontend-design/09-cg-revision.md) et [charte](../docs/02-design/charte-graphique.md).

Scaffold temporaire isolé puis transfert contrôlé, sans .git imbriqué. app assemble, features portent le métier, shared ne dépend pas des features. Redux Toolkit/thunks, Router 6.30, Axios conservés. Aucun secret VITE_* ; API relative même origine. Aucun passage à RTK Query ou Router v7.
