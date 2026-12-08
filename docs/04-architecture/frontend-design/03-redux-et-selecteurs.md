# Redux Store, état et sélecteurs — FE-04–06
13 slices métier/UI de domaine (documents est sans slice propre). Chaque slice est créée par createSlice ; configureStore dans app/store ; Provider à la racine ; useSelector/useDispatch via hooks typés. Thunks createAsyncThunk : actions pending, fulfilled, rejected. Aucun RTK Query, aucune persistence Redux de données privées.
## Forme JS commentée (document académique, pas code de réalisation)
```js
// Vue conceptuelle du RootState (JS commenté conformément au CDC).
{
  auth: { session: null, phase: 'unknown', error: null, epoch: 0 },
  users: { reads: {}, commands: {} },
  clients: { reads: {}, commands: {} },
  devices: { reads: {}, commands: {} },
  dossiers: { reads: {}, commands: {} },
  diagnostics: { reads: {}, commands: {} },
  quotes: { reads: {}, commands: {} },
  stock: { reads: {}, commands: {} },
  interventions: { reads: {}, commands: {} },
  finance: { reads: {}, commands: {} },
  settings: { reads: {}, commands: {} },
  dashboard: { reads: {}, commands: {} },
  portal: { reads: {}, commands: {} }
  // reads[requestKey] = réponse brute {data,meta?}, phase,
  // error, requestId, receivedAt, stale ; pas de liste dérivée.
  // commands[operation + resource] = phase, requestId, error,
  // outcomeUnknown ; jamais un formulaire ni un secret.
}
```
Choix validé : cache borné par requête canonique et projection (opération, paramètres parent, critères URL, epoch). On conserve la réponse serveur brute de la requête active, pas une seconde liste filtrée ; pas d'index global mêlant portails, détails et listes. Purge sur changement identité/rôle, déconnexion ou 401 confirmée. Éviction/taille à définir (4.9) ; ne pas persister dans localStorage, logs, ou devtools production. Redux sérialisable ; pas de Date, AxiosError, AbortController, Blob, Promise, fonctions ni BigInt. Le transport des justificatifs reste 4.7.
## Données Redux / local / URL / calculé
| Donnée | Emplacement | Justification |
| --- | --- | --- |
| Session et rôle vérifiés | Redux auth | Partagés entre route/layout ; pas de cookie/secret dans store |
| Réponses API page/détail | Redux slice du domaine | Source serveur, clé projection et requête |
| Statut des lectures et mutations | Redux par clé | Feedback ciblé, concurrence |
| q, avancement, technicien_id, resultat, page, per_page, sort | URL | F5, lien partageable, navigation arrière ; pas copie Redux |
| Texte de recherche avant debounce | Local | Brouillon non autoritaire |
| Saisie, validation locale, modal, confirmation physique | Local | Éphémère ; ne pas journaliser les secrets |
| Liste affichée, badges, navigation visible | Calculé (selector) | Pas de duplication ; projection autorisée |
| Montants formatés | Calculé | String décimale préservée ; jamais prix autoritaire JS |
| KPI | Redux réponse Dashboard puis sélecteur formaté | Calcul global serveur, jamais depuis page partielle |
| Accessibilité, menu replié | Local layout | Pas métier |
| Token vérification, password, HTML/Blob | Mémoire locale courte / transport | Hors Redux, actions/meta.arg et logs ; durée de lien 4.7 |

## Slices et responsabilités
| Slice | Lectures et écritures | Selectors candidats |
| --- | --- | --- |
| auth | InitializeCsrf, Authenticate, EndSession, GetSession, RegisterClient, VerifyEmail, ResendVerificationEmail | selectAuthRead ; selectAuthView ; selectCommandStatus |
| users | ListAccounts, CreateInternalAccount, GetAccount, UpdateInternalProfile, SetAccountActivity | selectUsersRead ; selectUsersView ; selectCommandStatus |
| clients | ListClients, CreateClient, GetClient, UpdateClient, DeleteUnlinkedClient | selectClientsRead ; selectClientsView ; selectCommandStatus |
| devices | ListCategories, ListDevices, CreateDevice, GetDevice, UpdateDevice | selectDevicesRead ; selectDevicesView ; selectCommandStatus |
| dossiers | ListRepairCases, OpenRepairCase, GetRepairCase, AssignTechnician, ReadDiagnosticTermsStaff, FinishWithoutRepair, ReturnDevice, GetCaseHistory, SignalAbandon, DecideAbandon, CancelRepairCase, ListAssignableTechnicians | selectDossiersRead ; selectDossiersView ; selectCommandStatus |
| diagnostics | GetDiagnostic, StartDiagnostic, CompleteDiagnostic, AppendInvestigation | selectDiagnosticsRead ; selectDiagnosticsView ; selectCommandStatus |
| quotes | GetQuote, CreateQuoteDraft, UpdateQuoteDraft, SubmitQuote, ReviseQuote, ListQuoteVersions, ApplyQuoteDiscount, GetQuoteVersion | selectQuotesRead ; selectQuotesView ; selectCommandStatus |
| stock | ListPartsForRequest, RequestParts, ListPartRequests, ListReservations, ReserveRemainingParts, ReleaseReservations, ListParts, CreatePart, GetPart, UpdatePart, DeleteUnusedPart, RecordStockMovement, GetStockHistory, ListLowStock | selectStockRead ; selectStockView ; selectCommandStatus |
| interventions | ListInterventions, PlanIntervention, StartIntervention, SuspendIntervention, ResumeIntervention, CompleteIntervention, RecordTechnicalTest, DetermineTechnicalOutcome | selectInterventionsRead ; selectInterventionsView ; selectCommandStatus |
| finance | RecordActualExpense, ListActualExpenses, FinalizeAmount, RectifyAmount, RecordCashPayment, CorrectPayment, GetFinancialHistory | selectFinanceRead ; selectFinanceView ; selectCommandStatus |
| settings | GetDiagnosticTariff, SetDiagnosticTariff, GetWorkshopSettings, SetQuoteValidity | selectSettingsRead ; selectSettingsView ; selectCommandStatus |
| dashboard | GetDashboard, ExportAuthorizedData | selectDashboardRead ; selectDashboardView ; selectCommandStatus |
| portal | ReadDiagnosticTerms, AcceptDiagnosticTerms, GetOwnDiagnosticConsent, DecideQuote, ListOwnCases, GetClientPortal, ListOwnSubmittedVersions, GetOwnProfile, ListOwnDevices, ListOwnPayments | selectPortalRead ; selectPortalView ; selectCommandStatus |

## Sélecteurs externes
- Base : selectSession, selectReadByKey, selectCommandByKey. Paramétrer par scope, resource id et query key ; factory memoized par instance d'écran si nécessaire.
- createSelector : selectCaseQueryArgs(criteria URL normalisés, rôle) -> objet API autorisé, suppression du filtre technicien pour T ; selectCasePageView(readEntry, queryKey) -> lignes de la page autorisée, badges et meta ; selectCaseFilterChips(criteria) ; selectVisibleNavigation(session) ; selectDashboardCards(metrics) ; selectFinancialSummary(FinanceHistorique) ; selectStockSummary(Piece). Aucune donnée derived conservée dans reducer.
- CT-09 : la recherche et les deux filtres doivent passer par un sélecteur. Proposition hybride : selectCaseQueryArgs (createSelector) compose q, avancement, technicien_id et pagination depuis URL ; serveur applique critères sur ensemble autorisé, le sélecteur de vue restitue le résultat de cette requête exacte. Ne pas appeler filter() sur une seule page en prétendant filtrer l'ensemble. Pour démontrer une vraie dérivation locale si le formateur l'exige, proposer une liste de référence bornée, complète, autorisée, non filtrée, puis selectFilteredCatalog (createSelector) sur ce jeu de données ; ne jamais charger tous les dossiers/clients ni remplacer API-07. Option supplémentaire à valider avec formateur (aucun endpoint ajouté). CT-09 reste à confirmer, pas réputée satisfaite.
## Actions et transitions
Actions sync : clearSession/resetDomains, markReadStale, clearCommandError, dismiss feedback local (pas de modification métier). Actions async : catalogue [thunks](04-thunks-api.md). pending conserve donnée précédente uniquement pour même clé et même session ; fulfilled ignore requestId obsolète/epoch différent, écrit réponse brute, marque success ; rejected normalise Problem, distingue abort d'une erreur, conserve stale si refresh échoue, pas de faux succès. Un verrou UI par commande/ressource ; plusieurs lectures indépendantes possibles. Aucune écriture optimiste des états métier ou financières.
## Invalidation après confirmation
| Commande | Données à relire selon droits |
|---|---|
| Auth/logout/activation | session si concernée, purger à changement de scope ; comptes et lectures touchées |
| Client/appareil | clients, devices, listes/détails dossiers concernés |
| Dossier / affectation / annulation / fin / abandon | dossier, liste, historique, finance/stock autorisés, KPI |
| Devis / décision / révision | versions, dossier, réservations, interventions, finance selon autorisation ; portail own uniquement |
| Mouvement / réserve | pièces, réservations/demandes, dossier, intervention et KPI si droits |
| Intervention / test | intervention, dossier, projections finance/portail si présentes |
| Paiement / correction / rectification / restitution | finance, documents historiques, dossier, listes, KPI |
| Paramètre/tarif | paramètres et tarifs ; ne pas recalculer accords historiques |
La mutation d'une autre session n'est pas poussée automatiquement : relecture au retour focus/navigation ou manuelle (cadence à valider). Pas d'appel aux endpoints d'un autre rôle pour invalider ; invalider localement et relire uniquement les vues autorisées montées. Les guards affichage ne sont pas garanties de sécurité.

Les formulaires login/inscription/vérification appellent des adaptateurs locaux (pas de secret dans createAsyncThunk.meta.arg), puis GetSession hydrate le store. La création de compte interne (API-E09, CompteInterne) utilise également un adaptateur local ; seul le résultat autorisé ou une erreur nettoyée entre dans Redux, puis invalidation des lectures comptes. Ne pas remplacer la session du gérant. Références de preuves opaques à contrôler 4.7 ; aucun document brut dans Redux.

FE-11 : après DELETE confirmé (204), invalider liste/détail de la pièce et lectures stock autorisées ; aucun retrait optimiste ; en cas de 409 conserver la référence.
