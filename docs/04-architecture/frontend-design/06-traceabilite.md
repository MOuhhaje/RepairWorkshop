# Traçabilité écrans ↔ CU ↔ API — v0.17

Les liens UX viennent de la matrice CU↔WF v0.4, un MF par WF. Les opérations sont reprises de la spécification v0.17 ; la relation écran/opération peut servir de lecture d’appui et n’étend jamais le rôle. CU-39 interne et CU-40 facultatif.

| CU | Gabarits source | Opérations exactes v0.17 | Écrans d’usage API proposés |
| --- | --- | --- | --- |
| CU-01 | MF-01 | API-E01 InitializeCsrf; API-E02 Authenticate; API-E03 EndSession; API-E04 GetSession | MF-01, MF-02, MF-03 |
| CU-02 | MF-02 | API-E05 RegisterClient | MF-02 |
| CU-03 | MF-03 | API-E06 VerifyEmail; API-E07 ResendVerificationEmail | MF-03 |
| CU-04 | MF-10 | API-E08 ListAccounts; API-E09 CreateInternalAccount; API-E10 GetAccount; API-E11 UpdateInternalProfile; API-E12 SetAccountActivity | MF-10 |
| CU-05 | MF-05, MF-06 | API-E13 ListClients; API-E14 CreateClient; API-E15 GetClient; API-E16 UpdateClient; API-E85 DeleteUnlinkedClient | MF-05, MF-06, MF-08 |
| CU-06 | MF-06 | API-E17 ListCategories; API-E18 ListDevices; API-E19 CreateDevice; API-E20 GetDevice; API-E21 UpdateDevice | MF-06, MF-08, MF-11 |
| CU-07 | MF-08 | API-E23 OpenRepairCase | MF-08 |
| CU-08 | MF-07, MF-09, MF-12 | API-E22 ListRepairCases; API-E24 GetRepairCase | MF-04, MF-07, MF-09, MF-12, MF-22 |
| CU-09 | MF-08, MF-09 | API-E25 AssignTechnician; API-E86 ListAssignableTechnicians | MF-07, MF-08, MF-09 |
| CU-10 | MF-11 | API-E17 ListCategories; API-E26 GetDiagnosticTariff; API-E27 SetDiagnosticTariff | MF-06, MF-11 |
| CU-11 | MF-09, MF-25 | API-E28 ReadDiagnosticTermsStaff; API-E29 ReadDiagnosticTerms; API-E30 AcceptDiagnosticTerms; API-E92 GetOwnDiagnosticConsent | MF-09, MF-24, MF-25 |
| CU-12 | MF-13 | API-E31 GetDiagnostic; API-E32 StartDiagnostic; API-E33 CompleteDiagnostic; API-E34 AppendInvestigation | MF-13 |
| CU-13 | MF-14 | API-E35 GetQuote; API-E36 CreateQuoteDraft; API-E37 UpdateQuoteDraft; API-E87 ListQuoteVersions; API-E88 GetQuoteVersion | MF-14, MF-27 |
| CU-14 | MF-14 | API-E35 GetQuote; API-E38 SubmitQuote | MF-14 |
| CU-15 | MF-26, MF-19 | API-E39 DecideQuote | MF-26 |
| CU-16 | MF-26 | API-E39 DecideQuote | MF-26 |
| CU-17 | MF-14 | API-E35 GetQuote; API-E40 ReviseQuote; API-E87 ListQuoteVersions; API-E88 GetQuoteVersion | MF-14, MF-27 |
| CU-18 | MF-11 | API-E41 GetWorkshopSettings; API-E42 SetQuoteValidity | MF-11 |
| CU-19 | MF-14 | API-E43 ApplyQuoteDiscount | MF-14 |
| CU-20 | MF-15, MF-19 | API-E44 ListPartsForRequest; API-E45 RequestParts | MF-15 |
| CU-21 | MF-19 | API-E46 ListPartRequests; API-E47 ListReservations; API-E48 ReserveRemainingParts | MF-19 |
| CU-22 | MF-19 | API-E49 ReleaseReservations | MF-19 |
| CU-23 | MF-17 | API-E50 ListParts; API-E51 CreatePart; API-E52 GetPart; API-E53 UpdatePart; API-E93 DeleteUnusedPart | MF-17, MF-18, MF-19 |
| CU-24 | MF-18 | API-E54 RecordStockMovement | MF-18, MF-19 |
| CU-25 | MF-17, MF-18 | API-E55 ListLowStock | MF-17, MF-18 |
| CU-26 | MF-15 | API-E56 ListInterventions; API-E57 PlanIntervention; API-E58 StartIntervention; API-E59 SuspendIntervention; API-E60 ResumeIntervention; API-E61 CompleteIntervention | MF-15, MF-16 |
| CU-27 | MF-16 | API-E62 RecordTechnicalTest; API-E63 DetermineTechnicalOutcome | MF-16 |
| CU-28 | MF-20 | API-E64 RecordActualExpense; API-E65 ListActualExpenses | MF-20 |
| CU-29 | MF-09, MF-20, MF-21 | API-E66 FinishWithoutRepair; API-E67 FinalizeAmount; API-E68 RectifyAmount | MF-09, MF-20, MF-21 |
| CU-30 | MF-20 | API-E69 RecordCashPayment | MF-20 |
| CU-31 | MF-21 | API-E70 CorrectPayment | MF-21 |
| CU-32 | MF-21 | API-E71 GetFinancialHistory | MF-20, MF-21, MF-22, MF-27 |
| CU-33 | MF-22 | API-E72 ReturnDevice | MF-22 |
| CU-34 | MF-23, MF-24 | API-E92 GetOwnDiagnosticConsent; API-E73 ListOwnCases; API-E74 GetClientPortal; API-E75 ListOwnSubmittedVersions; API-E89 GetOwnProfile; API-E90 ListOwnDevices; API-E91 ListOwnPayments | MF-23, MF-24, MF-25, MF-26, MF-27 |
| CU-35 | MF-14, MF-27 | API-E87 ListQuoteVersions; API-E75 ListOwnSubmittedVersions; API-E76 GetPrintableQuote; API-E77 GetReceipt; API-E88 GetQuoteVersion; API-E91 ListOwnPayments | MF-14, MF-24, MF-26, MF-27 |
| CU-36 | MF-04 | API-E78 GetDashboard | MF-04 |
| CU-37 | MF-07, MF-12 | API-E22 ListRepairCases | MF-04, MF-07, MF-12 |
| CU-38 | MF-09, MF-18, MF-21 | API-E80 GetStockHistory; API-E79 GetCaseHistory | MF-09, MF-18 |
| CU-39 | MF-24 | Job interne CU39 (facultatif) | MF-24 (information seulement, pas d’API) |
| CU-40 | MF-04 | API-E81 ExportAuthorizedData | MF-04 |
| CU-41 | MF-09 | API-E82 SignalAbandon; API-E83 DecideAbandon | MF-09 |
| CU-42 | MF-09 | API-E84 CancelRepairCase | MF-09 |

## Matrice inverse écran → endpoints
| MF | Écran | Opérations API-E | CU UX |
| --- | --- | --- | --- |
| MF-01 | Connexion | API-E01 InitializeCsrf, API-E02 Authenticate, API-E04 GetSession, API-E03 EndSession | CU-01 |
| MF-02 | Inscription | API-E01 InitializeCsrf, API-E05 RegisterClient | CU-02 |
| MF-03 | Vérification | API-E04 GetSession, API-E06 VerifyEmail, API-E07 ResendVerificationEmail | CU-03 |
| MF-04 | Tableau de bord | API-E78 GetDashboard, API-E22 ListRepairCases, API-E81 ExportAuthorizedData | CU-36, CU-40 |
| MF-05 | Clients | API-E13 ListClients, API-E14 CreateClient, API-E16 UpdateClient, API-E85 DeleteUnlinkedClient, API-E15 GetClient | CU-05 |
| MF-06 | Fiche client et appareils | API-E15 GetClient, API-E16 UpdateClient, API-E85 DeleteUnlinkedClient, API-E18 ListDevices, API-E17 ListCategories, API-E19 CreateDevice, API-E20 GetDevice, API-E21 UpdateDevice | CU-05, CU-06 |
| MF-07 | Liste des dossiers | API-E22 ListRepairCases, API-E86 ListAssignableTechnicians | CU-08, CU-37 |
| MF-08 | Nouveau dossier | API-E13 ListClients, API-E18 ListDevices, API-E23 OpenRepairCase, API-E86 ListAssignableTechnicians, API-E25 AssignTechnician | CU-07, CU-09 |
| MF-09 | Workspace dossier | API-E24 GetRepairCase, API-E86 ListAssignableTechnicians, API-E25 AssignTechnician, API-E28 ReadDiagnosticTermsStaff, API-E79 GetCaseHistory, API-E66 FinishWithoutRepair, API-E82 SignalAbandon, API-E83 DecideAbandon, API-E84 CancelRepairCase | CU-08, CU-09, CU-11, CU-29, CU-38, CU-41, CU-42 |
| MF-10 | Comptes | API-E08 ListAccounts, API-E09 CreateInternalAccount, API-E10 GetAccount, API-E11 UpdateInternalProfile, API-E12 SetAccountActivity | CU-04 |
| MF-11 | Paramètres et tarifs | API-E17 ListCategories, API-E26 GetDiagnosticTariff, API-E27 SetDiagnosticTariff, API-E41 GetWorkshopSettings, API-E42 SetQuoteValidity | CU-10, CU-18 |
| MF-12 | Mes dossiers | API-E22 ListRepairCases | CU-08, CU-37 |
| MF-13 | Diagnostic | API-E31 GetDiagnostic, API-E32 StartDiagnostic, API-E33 CompleteDiagnostic, API-E34 AppendInvestigation | CU-12 |
| MF-14 | Devis et versions | API-E35 GetQuote, API-E36 CreateQuoteDraft, API-E37 UpdateQuoteDraft, API-E38 SubmitQuote, API-E40 ReviseQuote, API-E87 ListQuoteVersions, API-E88 GetQuoteVersion, API-E43 ApplyQuoteDiscount, API-E76 GetPrintableQuote | CU-13, CU-14, CU-17, CU-19, CU-35 |
| MF-15 | Interventions | API-E56 ListInterventions, API-E57 PlanIntervention, API-E58 StartIntervention, API-E59 SuspendIntervention, API-E60 ResumeIntervention, API-E61 CompleteIntervention, API-E44 ListPartsForRequest, API-E45 RequestParts | CU-20, CU-26 |
| MF-16 | Tests | API-E56 ListInterventions, API-E62 RecordTechnicalTest, API-E63 DetermineTechnicalOutcome | CU-27 |
| MF-17 | Pièces | API-E50 ListParts, API-E51 CreatePart, API-E52 GetPart, API-E53 UpdatePart, API-E93 DeleteUnusedPart, API-E55 ListLowStock | CU-23, CU-25 |
| MF-18 | Pièce / mouvements | API-E93 DeleteUnusedPart, API-E52 GetPart, API-E80 GetStockHistory, API-E54 RecordStockMovement, API-E55 ListLowStock | CU-23, CU-24, CU-25, CU-38 |
| MF-19 | Demandes / réservations | API-E46 ListPartRequests, API-E47 ListReservations, API-E50 ListParts, API-E48 ReserveRemainingParts, API-E49 ReleaseReservations, API-E54 RecordStockMovement | CU-20, CU-21, CU-22 |
| MF-20 | Situation financière | API-E71 GetFinancialHistory, API-E65 ListActualExpenses, API-E64 RecordActualExpense, API-E67 FinalizeAmount, API-E66 FinishWithoutRepair, API-E69 RecordCashPayment | CU-28, CU-29, CU-30 |
| MF-21 | Corrections | API-E71 GetFinancialHistory, API-E68 RectifyAmount, API-E70 CorrectPayment | CU-29, CU-31, CU-32 |
| MF-22 | Restitution | API-E24 GetRepairCase, API-E71 GetFinancialHistory, API-E72 ReturnDevice | CU-33 |
| MF-23 | Accueil / appareils client | API-E89 GetOwnProfile, API-E90 ListOwnDevices, API-E73 ListOwnCases | CU-34 |
| MF-24 | Suivi client | API-E74 GetClientPortal, API-E75 ListOwnSubmittedVersions, API-E91 ListOwnPayments, API-E92 GetOwnDiagnosticConsent | CU-34, CU-39 |
| MF-25 | Accord diagnostic | API-E29 ReadDiagnosticTerms, API-E92 GetOwnDiagnosticConsent, API-E30 AcceptDiagnosticTerms | CU-11 |
| MF-26 | Décision devis | API-E74 GetClientPortal, API-E75 ListOwnSubmittedVersions, API-E39 DecideQuote | CU-15, CU-16 |
| MF-27 | Documents | API-E75 ListOwnSubmittedVersions, API-E91 ListOwnPayments, API-E87 ListQuoteVersions, API-E71 GetFinancialHistory, API-E76 GetPrintableQuote, API-E77 GetReceipt | CU-35 |

## Traçabilité académique
| CT | Conception / preuve future |
|---|---|
| 01–02 | 93 opérations HTTP du contrat Laravel ; clients, appareils, dossiers, pièces et relations MPD |
| 03 | Clients CRUD conditionnel existant ; pièces DELETE conditionnel API-E93 validé FE-11 ; preuve CRUD à exécuter |
| 04 | Dossier actif unique, paiement montant exact, devis figé, stock insuffisant/invalidité : messages Problem |
| 05–07 | 13 slices, configureStore, Provider et hooks Redux, thunks trois phases |
| 08–09 | createSelector externe, queryArgs + projection ; conformité filtre via selector à confirmer FE-O02 |
| 10–11 | Routes v6, Outlet, useParams, guards, path=* ; tests deep link |
| 12–14 | Bootstrap, animation et assets, hooks réutilisés |
| 15–16 | scénarios proposés (07-ecarts-tests.md) ; quatre états par lecture |
| 17–18 | Dashboard KPI01–04 calculés serveur (périodes O12), q + avancement + technicien_id ou resultat dans URL |
| 19–20 | 5 rôles, Apache fallback F5, aucune preuve déploiement |
| 21–26 | Git, README, conception 3–6 pages (état JS et tableau inclus ici), équipe et bilan à finaliser phases 6/10 ; aucun droit d'individualisation présumé |

FE-11 : API-E93 couvre CU-23 / EF-17 / CA-17 / RG05/RG26 / CT-03 ; FET-11 complété par cas 204/409/403/404 ; tests serveur à spécifier. T41 concerne une libération de réservation et ne couvre pas cette suppression. Aucun test exécuté.

## v0.19
E94 ↔ MF-11 / settings / CU-21 support / RG85 / EF-38/39 / T97/98. 94 opérations, 86 thunks candidats + 8 transports locaux. TR-10 sur dix opérations, FET-07 et TRT20/21 ; aucune implémentation.
