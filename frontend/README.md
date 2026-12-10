# Frontend — emplacement réservé

React 19.2 / TypeScript 6 / Vite 8 / Tailwind 4 / shadcn Base UI, à initialiser en phase 7.4 seulement. Aucun package.json, lockfile, code React ni dépendance. Consulter [architecture frontend](../docs/04-architecture/frontend-design/README.md), [avenant CG](../docs/04-architecture/frontend-design/09-cg-revision.md) et [charte](../docs/02-design/charte-graphique.md).

Scaffold temporaire isolé puis transfert contrôlé, sans .git imbriqué. app assemble, features portent le métier, shared ne dépend pas des features. Redux Toolkit/thunks, Router 6.30, Axios conservés. Aucun secret VITE_* ; API relative même origine. Aucun passage à RTK Query ou Router v7.

## Phase 7.4 — scaffold préparé

Manifestes, point d'entrée React, configuration TypeScript/Vite/Tailwind, configuration shadcn Base UI, thème et page de smoke, store vide, transport Axios et cinq tests présents. Le texte de réservation précédent est historique. Voir [procédure et limites](../docs/07-initialization/11-react-foundation.md). Aucun package-lock.json, node_modules, build ou test exécuté. Ne pas lancer npm create vite ni installer les dépendances maintenant : résolution dans Docker phase 7.5. Aucune feature métier.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../docs/04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.
