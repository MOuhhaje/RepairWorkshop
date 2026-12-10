# Hooks, composants shadcn et états UI — FE-09/10
Les noms/props sont des contrats de conception, pas de code. Tailwind layout Grid/Flex, shadcn Sidebar/Sheet, DataTable (TanStack Table), FormField (React Hook Form + Zod), Dialog/AlertDialog, Alert, Badge, Skeleton, Button, Tabs liés aux routes, Pagination. Assets SVG v2 importés de src/assets ; Lucide. Charte RepairFlow v2.0 et thèmes Light/Dark/System validés par CG. Les composants métier et props restent inchangés, aucune nouvelle permission. Transition CSS sur affichage panneau, respecte prefers-reduced-motion ; focus visible, clavier, labels et aria-live, contraste testé ultérieurement. 360/768/1440 cibles UX, pas seuils techniques figés.
## Hooks proposés et réutilisations réelles prévues
| Hook | Entrées → sortie / responsabilité | Usages prévus |
| --- | --- | --- |
| useUrlFilters | schema de critères, defaults → critères normalisés, setFilter/reset/page ; URL source de vérité | MF-07, MF-12, MF-10, MF-05 (q seul), MF-17 (q seul) |
| useDebouncedValue | valeur, délai → valeur stabilisée ; 300 ms validés ; timer cleanup | MF-05, MF-07, MF-10, MF-17 |
| useAuthorizedRead | operation, queryKey, args, enabled → status/data/error/retry ; déclenche thunk lecture, abort obsolète | MF-04, MF-06, MF-09, MF-20, MF-24 |
| useCommand | thunk, resourceKey → execute, pending, error, unknown ; aucune relance auto ; commandes sans secret dans meta.arg | MF-08, MF-14, MF-18, MF-20, MF-22, MF-26 |
| useAppSelector/useAppDispatch | hooks React Redux typés | Tous domaines Redux ; ne pas compter seuls pour CT-14 |

Deux hooks fonctionnels minimum (useUrlFilters/useDebouncedValue) sont utilisés chacun sur plusieurs gabarits ; preuve par tests et code à venir. URL : q, avancement, technicien_id, resultat, page, per_page, sort. T : pas de filtre autre technicien ; resultat disponible. q debounce 300 ms validé, filtre select immédiat, changement filtre/tri/taille remet page 1. Normaliser URL (valeurs enum, ULID, nombres, liste blanche) ; ne pas envoyer critères invalides ; replace pour frappe, push pour changement explicite (à valider). Back/forward réhydrate local q et annule requête obsolète ; page par défaut 1, per_page 20/max100. Hors page, proposer retour page valide sans boucle. Filtres stock disponibilité MF17 non présents dans ListParts : utiliser vue alertes ListLowStock (Should), pas filtre global inventé. Requêtes q sur dossiers selon périmètre, recherche nom client condition ouverte.
## Composants / props
| Composant | Props candidates | Règle |
| --- | --- | --- |
| InternalLayout / PortalLayout | userSummary, navigation, onLogout, Outlet | Aucun accès API implicite par onglet caché |
| SearchField | value,onChange,disabled,label | Contrôlé, accessible |
| FilterBar | criteria,onChange,onReset,allowedOptions | N’affiche que filtres supportés |
| DataTable<Row> | rows,columns,rowKey,renderActions,sort,onSort | Clé ULID si disponible, parent+index lecture append-only sans action par index |
| DataState<T> | status,data,error,onRetry,isFiltered,stale | Empty ≠ 404, error ≠ empty |
| PaginationBar | meta,onPage,onPerPage | Total serveur uniquement |
| FormField | id,label,value,onChange,error,required | Associer aide/erreur et focus |
| ConfirmDialog | title,description,confirmed,onConfirm,pending,onCancel | Confirmation physique locale distincte, verrou pending |
| CaseHeader/StateSummary | caseSummary,progress,result,finance?,delivery? | 4 dimensions indépendantes ; absent = inconnu, pas de valeur inventée |
| ActionPanel | actions,onAction,pendingByKey | Règles de visibilité non autoritaires, fail closed |
| MoneyDisplay | amount:string\|null,currency=MAD | null non finalisé ≠ 0.00 ; préserver exactitude |
| QuoteEditor | version,lines,onChange,onSubmit,canEdit,canDiscount | Brouillon local ; soumise figée |
| StockSummary | piece | Disponible serveur, pas de CUMP calculé comme vérité |
| DocumentLink | href contrôlé, label, accessibleState | Même origine ; aucune preuve privée en HTML injecté |
| ProblemAlert | problem,onRetryRead | Message clair, request_id non sensible |

## Quatre états sur chaque écran chargé
| État | Comportement |
|---|---|
| Loading initial | skeleton/spinner ; aria-busy ; pas de placeholder chiffré fictif |
| Error | ProblemAlert, retry GET seulement, préserver URL ; sous-section indépendante si erreur secondaire |
| Empty | absence initiale vs critères sans résultat ; reset filtre et création seulement si permise |
| Filled | données réelles, actions contextuelles et meta ; refresh non bloquant avec mention stale |
Les formulaires publics 01/02 sont prêts/pending/error/success, pas de faux tableau vide ; 03 charge session, attente vérification n'est pas un échec. Détails : 404 distinct de sous-collection vide. 27 gabarits héritent DataState, les listes/détails disposent d'un état par lecture ; les dialogues possèdent pending/error/success/unknown. Aucun succès annoncé avant commit. Geste physique avec perte réseau : "Résultat non confirmé", lecture autorisée, rapprochement humain 4.8, pas de répétition. Rechargement ne confirme pas geste. Focus au premier champ invalide, restore focus dialogue, respect reduced-motion.

FE-11 : ConfirmDialog pour API-E93, G/S ; message de refus et conservation de la référence, aucun succès avant 204. Aucun bouton ne garantit l’admissibilité SQL.



## Avenant CG-01–08 — 10 décembre 2026
Charte RepairFlow v2.0 validée, Tailwind CSS v4 + shadcn/ui + Base UI remplacent Bootstrap/React Bootstrap (AT-07/FE-10 révisées). Light/Dark/System, Geist/Geist Mono, sidebar rétractable et drawer. Lucide, Sonner, Recharts, TanStack Table, React Hook Form, Zod, Motion et Fontsource retenus selon besoin ; versions et compatibilité à vérifier. [Charte et registre](../../02-design/charte-graphique.md). React 19.2, TS 6, Redux Toolkit/createAsyncThunk, React Router 6.30, Axios, Sanctum, routes, OpenAPI v0.19 et MPD inchangés. Aucun ajout RTK Query, ni passage Router v7 validé. Les CT académiques originales restent historiques ; aucun accord formateur présumé. O11/O12 et autres arbitrages ouverts. Aucun code applicatif ni installation.
