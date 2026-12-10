# Design system — CG-03/05/06/08
| Composant | Réalisation cible | Règle |
| --- | --- | --- |
| AppShell | shadcn Sidebar + Base UI Sheet/Dialog | 256/72, header sticky, drawer mobile, focus et Escape |
| SettingsDropdown | Dropdown Menu, theme switch | Light/Dark/System, compte et confirmation logout ; pas de nouveau droit |
| Button | shadcn Button | Primaire bleu, secondaire outline, destructive rouge, disabled explicite |
| FormField | React Hook Form + Zod | Labels, erreur associée, validation ergonomique ; Laravel autorité |
| DataTable | TanStack Table + shadcn | Pagination/tri/filtres serveur FE, URL et scopes ; pas de calcul sur page |
| DataState | Skeleton/Alert/Empty | Loading/Error/Empty/Filled et stale |
| ConfirmDialog | AlertDialog Base UI | Cible, version, montant, geste explicite, pending, résultat incertain |
| CaseHeader | Cards et StatusBadge | Quatre dimensions indépendantes, texte + couleur, codes inchangés |
| Notification | Sonner | Message après résultat confirmé, accessible ; pas de secret |
| KPI / Charts | Recharts | Agrégats Laravel, périodes O12 ouvertes |
| Icon | Lucide | 18–24px, label accessible si action |
| Motion | CSS / Motion selon besoin | 150–300ms, reduced-motion |
| Fonts | Fontsource local | Geist/Geist Mono, fallback ; pas de réseau externe |
Aucune dépendance ajoutée avant initialisation et vérification des versions. Bibliothèque UI non autorité métier, pas de React/JSX fourni. Référence [FE-09/10](../04-architecture/frontend-design/05-hooks-composants-ui.md) ; 13 slices, 86 thunks candidats et transports dédiés préservés. RTK Query et changement de Router non approuvés. Mobile : menu, scroll local, cible tactile 44px recommandée, focus et fermeture/restauration à recetter ; desktop compact conserve noms accessibles. Pas de changement de route ou de projection.
