# Catalogue Axios et opérations — FE-07/08

94 opérations v0.19. 86 opérations candidates pour createAsyncThunk ; 8 opérations en transport local dédié (CSRF, connexion, inscription, vérification e-mail, création de compte interne, deux lectures HTML et export CSV). Les noms de thunks sont candidats ; compléments API-E93 et E94 validés. `InitializeCsrf` helper transport ; `Authenticate`, `RegisterClient`, `VerifyEmail` adaptateurs locaux avec secrets en mémoire uniquement, puis GetSession thunk pour synchroniser la session ; `CreateInternalAccount` utilise aussi un adaptateur local sans secret Redux, invalide les lectures utilisateurs après réponse confirmée et ne change pas la session du gérant ; `GetPrintableQuote`/`GetReceipt` navigation document autorisée ; `ExportAuthorizedData` téléchargement contrôlé via helper sans sérialiser fichier. Pour les 86 autres, createAsyncThunk avec rejectWithValue et signal sur lectures. Un thunk ne doit jamais recevoir un mot de passe, jeton, justificatif brut ou fichier dans meta.arg (DevTools/middleware) ; si une commande ultérieure comporte un secret, adapter localement avant dispatch de l’état public. Nettoyer immédiatement les champs sensibles ; ne pas journaliser config Axios/headers/cookies.

| ID API | Opération / transport candidat | Méthode et chemin exact | Domaine | CU | MF | Scope API | Requête | Succès |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| API-E01 | InitializeCsrf | GET `/sanctum/csrf-cookie` | auth | CU-01 | MF-01, MF-02 | Visiteur (CSRF anonyme) | — | 204 sans corps |
| API-E02 | Authenticate | POST `/login` | auth | CU-01 | MF-01 | Visiteur (CSRF anonyme) | Login | 200 application/json: data: Compte |
| API-E03 | EndSession | POST `/logout` | auth | CU-01 | MF-01 | Compte actif authentifié (C non vérifié limité) | — | 204 sans corps |
| API-E04 | GetSession | GET `/api/v1/me` | auth | CU-01 | MF-01, MF-03 | Compte actif authentifié (C non vérifié limité) | — | 200 application/json: data: Compte |
| API-E05 | RegisterClient | POST `/api/v1/auth/registrations` | auth | CU-02 | MF-02 | Visiteur (CSRF anonyme) | Inscription | 201 application/json: data: Compte |
| API-E06 | VerifyEmail | POST `/api/v1/auth/email-verification` | auth | CU-03 | MF-03 | Client actif authentifié, parcours vérification | Verification | 200 application/json: data: Compte |
| API-E07 | ResendVerificationEmail | POST `/api/v1/auth/email-verification/resend` | auth | CU-03 | MF-03 | Client actif authentifié, parcours vérification | — | 202 sans corps |
| API-E08 | ListAccounts | GET `/api/v1/users` | users | CU-04 | MF-10 | Gérant actif | — | 200 application/json: data: Array<Compte> + PageMeta |
| API-E09 | CreateInternalAccount (transport local, mot de passe hors Redux) | POST `/api/v1/users` | users | CU-04 | MF-10 | Gérant actif | CompteInterne | 201 application/json: data: Compte |
| API-E10 | GetAccount | GET `/api/v1/users/{user}` | users | CU-04 | MF-10 | Gérant actif | — | 200 application/json: data: Compte |
| API-E11 | UpdateInternalProfile | PATCH `/api/v1/users/{user}` | users | CU-04 | MF-10 | Gérant actif | ProfilInterne | 200 application/json: data: Compte |
| API-E12 | SetAccountActivity | PATCH `/api/v1/users/{user}/activity` | users | CU-04 | MF-10 | Gérant actif | Activite | 200 application/json: data: Compte |
| API-E13 | ListClients | GET `/api/v1/clients` | clients | CU-05 | MF-05, MF-08 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Client> + PageMeta |
| API-E14 | CreateClient | POST `/api/v1/clients` | clients | CU-05 | MF-05 | Gérant/réceptionniste actifs | ClientInput | 201 application/json: data: Client |
| API-E15 | GetClient | GET `/api/v1/clients/{client}` | clients | CU-05 | MF-05, MF-06 | Gérant/réceptionniste actifs | — | 200 application/json: data: Client |
| API-E16 | UpdateClient | PATCH `/api/v1/clients/{client}` | clients | CU-05 | MF-05, MF-06 | Gérant/réceptionniste actifs | ClientPatch | 200 application/json: data: Client |
| API-E85 | DeleteUnlinkedClient | DELETE `/api/v1/clients/{client}` | clients | CU-05 | MF-05, MF-06 | Gérant/réceptionniste actifs | — | 204 sans corps |
| API-E17 | ListCategories | GET `/api/v1/device-categories` | devices | CU-06, CU-10 | MF-06, MF-11 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Categorie> + PageMeta |
| API-E18 | ListDevices | GET `/api/v1/devices` | devices | CU-06 | MF-06, MF-08 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Appareil> + PageMeta |
| API-E19 | CreateDevice | POST `/api/v1/devices` | devices | CU-06 | MF-06 | Gérant/réceptionniste actifs | AppareilInput | 201 application/json: data: Appareil |
| API-E20 | GetDevice | GET `/api/v1/devices/{device}` | devices | CU-06 | MF-06 | Gérant/réceptionniste actifs | — | 200 application/json: data: Appareil |
| API-E21 | UpdateDevice | PATCH `/api/v1/devices/{device}` | devices | CU-06 | MF-06 | Gérant/réceptionniste actifs | AppareilPatch | 200 application/json: data: Appareil |
| API-E22 | ListRepairCases | GET `/api/v1/repair-cases` | dossiers | CU-08, CU-37 | MF-04, MF-07, MF-12 | Gérant/réceptionniste ou technicien affecté | — | 200 application/json: data: Array<Dossier> + PageMeta |
| API-E23 | OpenRepairCase | POST `/api/v1/repair-cases` | dossiers | CU-07 | MF-08 | Gérant/réceptionniste actifs | DossierInput | 201 application/json: data: Dossier |
| API-E24 | GetRepairCase | GET `/api/v1/repair-cases/{repair_case}` | dossiers | CU-08 | MF-09, MF-22 | Gérant/réceptionniste ou technicien affecté | — | 200 application/json: data: Dossier |
| API-E25 | AssignTechnician | POST `/api/v1/repair-cases/{repair_case}/assignment` | dossiers | CU-09 | MF-08, MF-09 | Gérant/réceptionniste actifs | AffectationInput | 201 application/json: data: Affectation |
| API-E26 | GetDiagnosticTariff | GET `/api/v1/device-categories/{category}/diagnostic-tariff` | settings | CU-10 | MF-11 | Gérant actif | — | 200 application/json: data: Tarif |
| API-E27 | SetDiagnosticTariff | PUT `/api/v1/device-categories/{category}/diagnostic-tariff` | settings | CU-10 | MF-11 | Gérant actif | TarifInput | 200 application/json: data: Tarif |
| API-E28 | ReadDiagnosticTermsStaff | GET `/api/v1/repair-cases/{repair_case}/diagnostic-terms` | dossiers | CU-11 | MF-09 | Gérant/réceptionniste actifs | — | 200 application/json: data: ConditionsDiagnostic |
| API-E29 | ReadDiagnosticTerms | GET `/api/v1/portal/repair-cases/{repair_case}/diagnostic-terms` | portal | CU-11 | MF-25 | Client actif vérifié propriétaire | — | 200 application/json: data: ConditionsDiagnostic |
| API-E30 | AcceptDiagnosticTerms | POST `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | portal | CU-11 | MF-25 | Client actif vérifié propriétaire | Consentement | 201 application/json: data: Accord |
| API-E92 | GetOwnDiagnosticConsent | GET `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | portal | CU-34, CU-11 | MF-24, MF-25 | Client actif vérifié propriétaire | — | 200 application/json: data: Accord |
| API-E31 | GetDiagnostic | GET `/api/v1/repair-cases/{repair_case}/diagnostic` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Diagnostic |
| API-E32 | StartDiagnostic | POST `/api/v1/repair-cases/{repair_case}/diagnostic` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 201 application/json: data: Diagnostic |
| API-E33 | CompleteDiagnostic | POST `/api/v1/diagnostics/{diagnostic}/completion` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | DiagnosticConclusion | 200 application/json: data: Diagnostic |
| API-E34 | AppendInvestigation | POST `/api/v1/diagnostics/{diagnostic}/investigations` | diagnostics | CU-12 | MF-13 | Technicien actif affecté (catalogue minimal si hors dossier) | Investigation | 201 application/json: data: InvestigationResult |
| API-E35 | GetQuote | GET `/api/v1/repair-cases/{repair_case}/quotes` | quotes | CU-13, CU-14, CU-17 | MF-14 | Gérant/réceptionniste actifs | — | 200 application/json: data: Devis |
| API-E36 | CreateQuoteDraft | POST `/api/v1/repair-cases/{repair_case}/quotes` | quotes | CU-13 | MF-14 | Gérant/réceptionniste actifs | BrouillonInput | 201 application/json: data: Devis |
| API-E37 | UpdateQuoteDraft | PUT `/api/v1/quote-versions/{version}/lines` | quotes | CU-13 | MF-14 | Gérant/réceptionniste actifs | BrouillonInput | 200 application/json: data: Version |
| API-E38 | SubmitQuote | POST `/api/v1/quote-versions/{version}/submission` | quotes | CU-14 | MF-14 | Gérant/réceptionniste actifs | — | 200 application/json: data: Version |
| API-E39 | DecideQuote | POST `/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision` | portal | CU-15, CU-16 | MF-26 | Client actif vérifié propriétaire | DecisionInput | 201 application/json: data: DecisionResult |
| API-E40 | ReviseQuote | POST `/api/v1/quotes/{quote}/versions` | quotes | CU-17 | MF-14 | Gérant/réceptionniste actifs | RevisionInput | 201 application/json: data: Version |
| API-E87 | ListQuoteVersions | GET `/api/v1/quotes/{quote}/versions` | quotes | CU-13, CU-17, CU-35 | MF-14, MF-27 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Version> + PageMeta |
| API-E41 | GetWorkshopSettings | GET `/api/v1/workshop-settings` | settings | CU-18 | MF-11 | Gérant actif | — | 200 application/json: data: Settings |
| API-E42 | SetQuoteValidity | PATCH `/api/v1/workshop-settings/quote-validity` | settings | CU-18 | MF-11 | Gérant actif | ValiditeInput | 200 application/json: data: Settings |
| API-E94 | SetReservationDuration | PATCH `/api/v1/workshop-settings/reservation-duration` | settings | CU-21 support | MF-11 | Gérant actif | ReservationDurationInput | 200 application/json: data: Settings |
| API-E43 | ApplyQuoteDiscount | PUT `/api/v1/quote-versions/{version}/discount` | quotes | CU-19 | MF-14 | Gérant actif | RemiseInput | 200 application/json: data: Version |
| API-E44 | ListPartsForRequest | GET `/api/v1/parts/catalog` | stock | CU-20 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Array<PieceLimitée> + PageMeta |
| API-E45 | RequestParts | POST `/api/v1/repair-cases/{repair_case}/part-requests` | stock | CU-20 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | DemandeInput | 201 application/json: data: Demande |
| API-E46 | ListPartRequests | GET `/api/v1/part-requests` | stock | CU-21 | MF-19 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Demande> + PageMeta |
| API-E47 | ListReservations | GET `/api/v1/stock-reservations` | stock | CU-21 | MF-19 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Reservation> + PageMeta |
| API-E48 | ReserveRemainingParts | POST `/api/v1/repair-cases/{repair_case}/stock-reservations` | stock | CU-21 | MF-19 | Gérant/gestionnaire stock actifs | ReserveInput | 200 application/json: data: ReservationResult |
| API-E49 | ReleaseReservations | POST `/api/v1/stock-reservations/{reservation}/releases` | stock | CU-22 | MF-19 | Gérant/gestionnaire stock actifs | LiberationInput | 200 application/json: data: Reservation |
| API-E50 | ListParts | GET `/api/v1/parts` | stock | CU-23 | MF-17, MF-19 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Piece> + PageMeta |
| API-E51 | CreatePart | POST `/api/v1/parts` | stock | CU-23 | MF-17 | Gérant/gestionnaire stock actifs | PieceInput | 201 application/json: data: Piece |
| API-E52 | GetPart | GET `/api/v1/parts/{part}` | stock | CU-23 | MF-17, MF-18 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Piece |
| API-E53 | UpdatePart | PATCH `/api/v1/parts/{part}` | stock | CU-23 | MF-17 | Gérant/gestionnaire stock actifs | PiecePatch | 200 application/json: data: Piece |
| API-E93 | DeleteUnusedPart | DELETE `/api/v1/parts/{part}` | stock | CU-23 | MF-17, MF-18 | Gérant/gestionnaire stock actifs ; FE-11 | — | 204 sans corps |
| API-E54 | RecordStockMovement | POST `/api/v1/stock-movements` | stock | CU-24 | MF-18, MF-19 | Gérant/gestionnaire stock actifs | MouvementInput | 201 application/json: data: Mouvement |
| API-E80 | GetStockHistory | GET `/api/v1/stock-movements` | stock | CU-38 | MF-18 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Mouvement> + PageMeta |
| API-E55 | ListLowStock | GET `/api/v1/alerts/low-stock` | stock | CU-25 | MF-17, MF-18 | Gérant/gestionnaire stock actifs | — | 200 application/json: data: Array<Piece> + PageMeta |
| API-E56 | ListInterventions | GET `/api/v1/repair-cases/{repair_case}/interventions` | interventions | CU-26 | MF-15, MF-16 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Array<Intervention> + PageMeta |
| API-E57 | PlanIntervention | POST `/api/v1/repair-cases/{repair_case}/interventions` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | PlanInput | 201 application/json: data: Intervention |
| API-E58 | StartIntervention | POST `/api/v1/interventions/{intervention}/start` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Intervention |
| API-E59 | SuspendIntervention | POST `/api/v1/interventions/{intervention}/suspension` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | Motif | 200 application/json: data: Intervention |
| API-E60 | ResumeIntervention | POST `/api/v1/interventions/{intervention}/resume` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | — | 200 application/json: data: Intervention |
| API-E61 | CompleteIntervention | POST `/api/v1/interventions/{intervention}/completion` | interventions | CU-26 | MF-15 | Technicien actif affecté (catalogue minimal si hors dossier) | InterventionFin | 200 application/json: data: Intervention |
| API-E62 | RecordTechnicalTest | POST `/api/v1/interventions/{intervention}/tests` | interventions | CU-27 | MF-16 | Technicien actif affecté (catalogue minimal si hors dossier) | TestInput | 201 application/json: data: Test |
| API-E63 | DetermineTechnicalOutcome | POST `/api/v1/repair-cases/{repair_case}/technical-outcome` | interventions | CU-27 | MF-16 | Technicien actif affecté (catalogue minimal si hors dossier) | IssueInput | 200 application/json: data: Dossier |
| API-E64 | RecordActualExpense | POST `/api/v1/repair-cases/{repair_case}/actual-expenses` | finance | CU-28 | MF-20 | Gérant/réceptionniste actifs | FraisInput | 201 application/json: data: Frais |
| API-E65 | ListActualExpenses | GET `/api/v1/repair-cases/{repair_case}/actual-expenses` | finance | CU-28 | MF-20 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<Frais> + PageMeta |
| API-E66 | FinishWithoutRepair | POST `/api/v1/repair-cases/{repair_case}/finish-without-repair` | dossiers | CU-29 | MF-09, MF-20 | Gérant/réceptionniste actifs | Motif | 200 application/json: data: Dossier |
| API-E67 | FinalizeAmount | POST `/api/v1/repair-cases/{repair_case}/financial-situation` | finance | CU-29 | MF-20 | Gérant/réceptionniste actifs | — | 201 application/json: data: Finance |
| API-E68 | RectifyAmount | POST `/api/v1/financial-situations/{financial_situation}/amount-rectifications` | finance | CU-29 | MF-21 | Gérant actif | RectificationInput | 201 application/json: data: Rectification |
| API-E69 | RecordCashPayment | POST `/api/v1/financial-situations/{financial_situation}/payments` | finance | CU-30 | MF-20 | Gérant/réceptionniste actifs | PaiementInput | 201 application/json: data: Paiement |
| API-E70 | CorrectPayment | POST `/api/v1/payments/{payment}/correction` | finance | CU-31 | MF-21 | Gérant actif | CorrectionInput | 201 application/json: data: Correction |
| API-E71 | GetFinancialHistory | GET `/api/v1/repair-cases/{repair_case}/financial-history` | finance | CU-32 | MF-20, MF-21, MF-22, MF-27 | Gérant/réceptionniste actifs | — | 200 application/json: data: FinanceHistorique |
| API-E72 | ReturnDevice | POST `/api/v1/repair-cases/{repair_case}/return` | dossiers | CU-33 | MF-22 | Gérant/réceptionniste actifs | RestitutionInput | 201 application/json: data: Restitution |
| API-E73 | ListOwnCases | GET `/api/v1/portal/repair-cases` | portal | CU-34 | MF-23 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<DossierClient> + PageMeta |
| API-E74 | GetClientPortal | GET `/api/v1/portal/repair-cases/{repair_case}` | portal | CU-34 | MF-24, MF-26 | Client actif vérifié propriétaire | — | 200 application/json: data: PortailDetail |
| API-E75 | ListOwnSubmittedVersions | GET `/api/v1/portal/repair-cases/{repair_case}/quotes` | portal | CU-34, CU-35 | MF-24, MF-26, MF-27 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<Version> + PageMeta |
| API-E76 | GetPrintableQuote | GET `/api/v1/quote-versions/{version}/document` | documents | CU-35 | MF-14, MF-27 | G/R ou client actif vérifié propriétaire ; autres droits ouverts | — | 200 text/html: string |
| API-E77 | GetReceipt | GET `/api/v1/payments/{payment}/receipt` | documents | CU-35 | MF-27 | G/R ou client actif vérifié propriétaire ; autres droits ouverts | — | 200 text/html: string |
| API-E78 | GetDashboard | GET `/api/v1/dashboard` | dashboard | CU-36 | MF-04 | Gérant actif | — | 200 application/json: data: Dashboard |
| API-E79 | GetCaseHistory | GET `/api/v1/repair-cases/{repair_case}/status-history` | dossiers | CU-38 | MF-09 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<HistoriqueStatut> + PageMeta |
| API-E81 | ExportAuthorizedData | GET `/api/v1/exports/repair-cases` | dashboard | CU-40 | MF-04 | Gérant actif | — | 200 text/csv: string |
| API-E82 | SignalAbandon | POST `/api/v1/repair-cases/{repair_case}/abandonment-reports` | dossiers | CU-41 | MF-09 | Gérant/réceptionniste actifs | Motif | 201 application/json: data: Abandon |
| API-E83 | DecideAbandon | POST `/api/v1/repair-cases/{repair_case}/pending-abandonment/decision` | dossiers | CU-41 | MF-09 | Gérant actif | AbandonDecision | 200 application/json: data: Abandon |
| API-E84 | CancelRepairCase | POST `/api/v1/repair-cases/{repair_case}/cancellation` | dossiers | CU-42 | MF-09 | Gérant/réceptionniste actifs | Motif | 201 application/json: data: Annulation |
| API-E86 | ListAssignableTechnicians | GET `/api/v1/assignable-technicians` | dossiers | CU-09 | MF-07, MF-08, MF-09 | Gérant/réceptionniste actifs | — | 200 application/json: data: Array<TechnicienRef> + PageMeta |
| API-E88 | GetQuoteVersion | GET `/api/v1/quote-versions/{version}` | quotes | CU-13, CU-17, CU-35 | MF-14 | Gérant/réceptionniste actifs | — | 200 application/json: data: Version |
| API-E89 | GetOwnProfile | GET `/api/v1/portal/profile` | portal | CU-34 | MF-23 | Client actif vérifié propriétaire | — | 200 application/json: data: ProfilClient |
| API-E90 | ListOwnDevices | GET `/api/v1/portal/devices` | portal | CU-34 | MF-23 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<AppareilClient> + PageMeta |
| API-E91 | ListOwnPayments | GET `/api/v1/portal/repair-cases/{repair_case}/payments` | portal | CU-34, CU-35 | MF-24, MF-27 | Client actif vérifié propriétaire | — | 200 application/json: data: Array<PaiementClient> + PageMeta |

## Transport Axios
Instance unique baseURL `/` (pas /api/v1 car auth hors préfixe) ; paths exacts du catalogue. withCredentials et withXSRFToken selon Sanctum, same origin ; Accept JSON sauf HTML/CSV, Content-Type JSON uniquement corps. CSRF initial avant POST login/inscription ; gestion 419 sans replay automatique d'une écriture ; renouvellement explicite à concevoir 4.7. `GET /api/v1/me` au bootstrap et après authentification, sans dépendre de Redux persisté. /logout 204 : reset local ; si réseau incertain ne pas affirmer session serveur terminée ; effacer données privées localement, confirmer état session avant reconnexion. Interceptor normalise erreurs transport et Problem ; pas de boucle /me sur 401, pas de retry physique automatique. 403 role incompatible, 404 confidentiel ; 422 erreurs champs ; 409 garde métier + relecture ; 419 informer, nouvelle confirmation ; 429 respecter délai si fourni ; 500/503/réseau, état erreur. Annuler seulement lectures en sortie/changement URL (AbortSignal createAsyncThunk) ; abort mutation ne garantit pas rollback. Un requestId/epoch empêche réponse tardive de restaurer données après logout. Ne pas afficher trace serveur, journaliser secrets, ou injecter HTML arbitraire. Timeout transport et politique cookie définitifs en 4.7/4.8. HTML imprimable ouvert via route API autorisée même origine (pas dangerouslySetInnerHTML), CSV facultatif après contrôle et téléchargement ; aucun Blob dans Redux. 204 pas de JSON ; 202 ne confirme pas livraison. Aucun endpoint système CU39/D44.
## Types TypeScript
OpenAPI 3.1.2 v0.17 (SHA 2de9b27) source normative. Choix validé : générer types `paths`, `components`, `operations` (outil candidat openapi-typescript, version/compatibilité à contrôler) ; couche feature choisit les types de requête/réponse exacts, sans renommer clés françaises. Les types n'effectuent pas de validation runtime : garde ULID canonique, parsing Problem, vérification enveloppe/dates/decimal ; stratégie générateur de validateurs ouverte. strict, no any, unknown pour erreur, discriminants oneOf pour mouvements/frais/corrections ; champs null vs optionnels. Money/UnitCost restent string, format local par manipulation décimale exacte ; dates UTC string conservées à 6 décimales, Date uniquement pour présentation locale (perte microsecondes non réécrite). Aucune conversion Number des montants, pas de BigInt dans Redux. Pas de nouveau champ de transport (duree/taux/preuves provisoires API-12).
| Schéma | Type conceptuel | Remarque |
| --- | --- | --- |
| ULID | string nominale | ^[0-7][0-9A-HJKMNP-TV-Z]{25}$ |
| Money | string nominale | ^(0\|[1-9][0-9]{0,12})\.[0-9]{2}$ |
| UnitCost | string nominale | ^(0\|[1-9][0-9]{0,12})\.[0-9]{6}$ |
| UTC | string nominale | ^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$ |
| Role | union littérale | GERANT, RECEPTIONNISTE, TECHNICIEN, GESTIONNAIRE_STOCK, CLIENT |
| Avancement | union littérale | RECU, ATTENTE_ACCORD_DIAGNOSTIC, DIAGNOSTIC, ATTENTE_DEVIS, ATTENTE_DECISION, ATTENTE_PIECES, PRET_TRAVAUX, EN_REPARATION, SUSPENDU, EN_TEST, A_RESTITUER, ANNULE, CLOTURE |
| ResultatTechnique | union littérale | NON_DETERMINE, SUCCES, ECHEC, NON_REALISE, INTERROMPU |
| OrigineAction | union littérale | MANUELLE, AUTOMATIQUE |
| DecisionAbandon | union littérale | EN_ATTENTE, ABANDON_CONFIRME, NON_CONFIRME |
| ChoixDevis | union littérale | ACCEPTE, REFUSE |
| EtatVersionDevis | union littérale | BROUILLON, SOUMIS, ACCEPTE, REFUSE, EXPIRE, REMPLACE |
| TypeLigneDevis | union littérale | PIECE, MAIN_OEUVRE, AUTRE |
| EtatIntervention | union littérale | PLANIFIEE, EN_COURS, SUSPENDUE, TERMINEE, ARRETEE |
| ResultatTest | union littérale | REUSSI, ECHOUE |
| TypeEvenementReservation | union littérale | RESERVATION, LIBERATION |
| TypeMouvementStock | union littérale | ENTREE, SORTIE, RETOUR, PERTE_EN_STOCK, PERTE_APRES_SORTIE, AJUSTEMENT_PLUS, AJUSTEMENT_MOINS |
| NatureFrais | union littérale | PIECE, MAIN_OEUVRE, EXTERNE, AUTRE |
| EtatFinancier | union littérale | NON_FINALISE, NON_FACTURABLE, A_REGLER, REGLE, DETTE_ABANDONNEE |
| ModePaiement | union littérale | ESPECES |
| TypeCorrection | union littérale | ANNULATION_ERREUR, REMBOURSEMENT |
| DecisionDette | union littérale | MAINTIEN, ABANDON_INTEGRAL |
| Login | objet exact | email, mot_de_passe |
| Inscription | objet exact | nom, prenom, email, mot_de_passe, telephone |
| Verification | objet exact | jeton |
| CompteInterne | objet exact | nom, prenom, email, mot_de_passe, role |
| ProfilInterne | objet exact | nom, prenom |
| Activite | objet exact | actif |
| ClientInput | objet exact | nom, prenom, telephone, email_contact |
| ClientPatch | objet exact | nom, prenom, telephone, email_contact |
| AppareilInput | objet exact | designation, marque, modele, numero_serie, client_id, categorie_id |
| AppareilPatch | objet exact | designation, marque, modele, numero_serie, categorie_id |
| DossierInput | objet exact | appareil_id, motif_depot |
| AffectationInput | objet exact | technicien_id |
| Motif | objet exact | motif |
| TarifInput | objet exact | montant |
| Consentement | objet exact | version_conditions, montant_presente |
| DiagnosticConclusion | objet exact | constats, conclusion |
| Investigation | objet exact | constats, conclusion_complementaire |
| LigneInput | objet exact | type, libelle, quantite, prix_unitaire, piece_id |
| BrouillonInput | objet exact | lignes |
| RevisionInput | objet exact | lignes, motif |
| RemiseInput | objet exact | remise |
| DecisionInput | objet exact | choix |
| ValiditeInput | objet exact | duree_validite_devis_jours |
| DemandeInput | objet exact | piece_id, quantite, motif |
| ReserveInput | objet exact | version_id |
| LiberationInput | objet exact | quantite, motif |
| PieceInput | objet exact | reference, designation, seuil_minimal |
| PiecePatch | objet exact | designation, seuil_minimal |
| Mouvement_ENTREE | objet exact | type, piece_id, quantite, cout_unitaire_entree, motif |
| Mouvement_SORTIE | objet exact | type, piece_id, quantite, reservation_id, intervention_id, dossier_id |
| Mouvement_RETOUR | objet exact | type, piece_id, quantite, sortie_origine_id, motif |
| Mouvement_PERTE_EN_STOCK | objet exact | type, piece_id, quantite, motif |
| Mouvement_PERTE_APRES_SORTIE | objet exact | type, piece_id, quantite, sortie_origine_id, motif |
| Mouvement_AJUSTEMENT_PLUS | objet exact | type, piece_id, quantite, cout_unitaire_entree, motif |
| Mouvement_AJUSTEMENT_MOINS | objet exact | type, piece_id, quantite, motif |
| MouvementInput | discriminated union | — |
| PlanInput | objet exact | version_id |
| InterventionFin | objet exact | operations_realisees, observations |
| TestInput | objet exact | libelle, resultat, observations |
| IssueInput | objet exact | resultat |
| PreuveRef | objet exact | reference |
| Frais_PIECE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, sortie_id, quantite_imputee |
| Frais_MAIN_OEUVRE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, duree_minutes, reference_taux_autorise |
| Frais_EXTERNE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, montant_declare |
| Frais_AUTRE | objet exact | nature, libelle, version_id, justificatif, preuve_autorisation, montant_declare |
| FraisInput | discriminated union | — |
| RectificationInput | objet exact | motif, justificatifs |
| PaiementInput | objet exact | montant_recu, confirmation_encaissement |
| CorrectionErreur | objet exact | type, motif |
| RemboursementInput | objet exact | type, motif, decision_dette, confirmation_remboursement, preuve |
| CorrectionInput | discriminated union | — |
| RestitutionInput | objet exact | confirmation_remise |
| AbandonDecision | objet exact | decision, motif |
| Compte | objet exact | id, nom, prenom, email, role, actif, email_verifie_le |
| Client | objet exact | id, nom, prenom, telephone, email_contact, compte_verifie_actif |
| Categorie | objet exact | id, libelle |
| Appareil | objet exact | id, designation, marque, modele, numero_serie, client_id, categorie_id |
| Dossier | objet exact | id, reference, appareil_id, recu_le, avancement, resultat, technicien_id, motif_depot |
| DossierClient | objet exact | id, reference, recu_le, avancement, resultat, designation_appareil |
| Affectation | objet exact | dossier_id, technicien_id, affecte_le |
| Tarif | objet exact | categorie_id, montant, modifie_le |
| ConditionsDiagnostic | objet exact | dossier_id, montant_presente, version_conditions, accord_deja_donne |
| Accord | objet exact | id, dossier_id, montant_accepte, accepte_le, version_conditions |
| Diagnostic | objet exact | id, dossier_id, commence_le, realise_le, constats, conclusion |
| InvestigationResult | objet exact | diagnostic_id, survenu_le, constats, conclusion_complementaire |
| Ligne | objet exact | type, libelle, quantite, prix_unitaire, montant |
| Version | objet exact | id, devis_id, numero, etat, montant_diagnostic, remise, total, lignes, soumise_le, expire_le, decision, decide_le |
| Devis | objet exact | id, reference, version_en_vigueur, derniere_acceptee_id |
| DecisionResult | objet exact | version_id, choix, decide_le, avancement, reservation |
| Settings | objet exact | duree_validite_devis_jours, duree_reservation_secondes |
| Piece | objet exact | id, reference, designation, seuil_minimal, stock_physique, stock_reserve, stock_disponible, cump |
| PieceLimitée | objet exact | id, reference, designation |
| Demande | objet exact | id, piece_id, dossier_id, quantite, demandee_le |
| Reservation | objet exact | id, piece_id, dossier_id, version_id, quantite_initiale, quantite_restante, expire_le |
| ReservationResult | objet exact | dossier_id, avancement, resultat_reservation, reservations |
| Mouvement | objet exact | id, piece_id, type, quantite, cout_unitaire_historique, date_mouvement, sortie_origine_id, responsable_id, motif |
| Intervention | objet exact | id, dossier_id, version_id, etat, debut_le, fin_le, operations_realisees, observations |
| Test | objet exact | intervention_id, libelle, resultat, realise_le, observations |
| Frais | objet exact | id, nature, libelle, montant, dossier_id, version_id |
| Finance | objet exact | id, dossier_id, montant_final, solde_exigible, encaissement_net, dette_abandonnee, etat, finalise_le, rectification_possible |
| FinanceClient | objet exact | etat, montant_final, solde_exigible |
| Paiement | objet exact | id, montant, mode, encaisse_le, reference_recu, invalide_le |
| Correction | objet exact | id, paiement_id, type, montant, decision_dette, corrige_le, motif |
| Rectification | objet exact | id, ancien_montant, nouveau_montant, rectifie_le, motif |
| FinanceHistorique | objet exact | situation, paiements, corrections, rectifications |
| PortailDetail | objet exact | dossier, finance, devis_soumis, paiements |
| HistoriqueStatut | objet exact | avant, apres, resultat_avant, resultat_apres, survenu_le, origine, auteur_id, motif |
| Abandon | objet exact | dossier_id, decision, signale_le, decide_le |
| Restitution | objet exact | dossier_id, restitue_le, resultat_conserve, avancement |
| Annulation | objet exact | dossier_id, annule_le, resultat_au_moment, avancement |
| Dashboard | objet exact | dossiers_ouverts, succes_techniques, encaissement_net, dette_exigible |
| PageMeta | objet exact | page, per_page, total, last_page |
| Problem | objet exact | type, title, status, code, detail, instance, request_id, errors |
| TechnicienRef | objet exact | id, nom, prenom |
| AppareilClient | objet exact | id, designation, marque, modele, numero_serie, categorie_id |
| ProfilClient | objet exact | id, nom, prenom, telephone, email_contact |
| PaiementClient | objet exact | id, montant, mode, encaisse_le, reference_recu, invalide_le |

API-E93 : thunk candidat deleteUnusedPart, sans corps, ULID seul ; aucun retrait optimiste. Fulfilled 204 : invalider liste/détail et recharger liste autorisée, quitter le détail supprimé ; rejected 409 : conserver référence, afficher PART_DELETE_FORBIDDEN ; résultat réseau incertain : relire, pas de replay.


TR-10 : en-tête Idempotency-Key sur E30/E39/E48/E49/E54/E64/E68/E69/E70/E72 uniquement ; clé stable par intention, aucun replay automatique. E94 thunk candidat setReservationDuration, invalide Settings après succès ; pas de modification optimiste des lots. Génération types non exécutée.
