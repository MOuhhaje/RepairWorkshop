# Avenant frontend CG-01–08 — base v0.20



## Avenant CG-01–08 — 10 décembre 2026
Charte RepairFlow v2.0 validée, Tailwind CSS v4 + shadcn/ui + Base UI remplacent Bootstrap/React Bootstrap (AT-07/FE-10 révisées). Light/Dark/System, Geist/Geist Mono, sidebar rétractable et drawer. Lucide, Sonner, Recharts, TanStack Table, React Hook Form, Zod, Motion et Fontsource retenus selon besoin ; versions et compatibilité à vérifier. [Charte et registre](../../02-design/charte-graphique.md). React 19.2, TS 6, Redux Toolkit/createAsyncThunk, React Router 6.30, Axios, Sanctum, routes, OpenAPI v0.19 et MPD inchangés. Aucun ajout RTK Query, ni passage Router v7 validé. Les CT académiques originales restent historiques ; aucun accord formateur présumé. O11/O12 et autres arbitrages ouverts. Aucun code applicatif ni installation.

| Référence | Révision | Préservé |
|---|---|---|
| AT-07 | Bootstrap remplacé par Tailwind 4, shadcn/ui, Base UI | Autres AT |
| FE-10 | Tokens, composants, thème clair/sombre/système | États UI, accessibilité, responsive |
| FE-09 | Nouveaux composants de présentation | Hooks, debounce, règles URL |
| OP-01 | Dépendances graphiques CG | Lockfiles et contrôles |
| UX-01/11/14 | Charte v2.0, prototype v0.8 | RUX, règles, rôles, historique |

Architecture feature-based : shared/components/ui pour primitives shadcn, shared/components pour composants transversaux (DataTable, DataState, ConfirmDialog), shared/layouts pour shells, app/providers pour thème ; styles/tokens centralisés. Aucun import de feature dans shared. Zod validation UX uniquement. React Hook Form état local, pas de secrets Redux. TanStack Table mode serveur pour filtres/tri/pagination ; Recharts données agrégées backend. Base UI pour primitives, ne pas dupliquer Radix sans besoin. Notifications succès après commit et relecture, no replay. Le thème ne modifie ni session ni autorisation. La décision ne valide pas migration RTK Query, nouvelle branche Router, langue UI ni nouveaux endpoints.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.
