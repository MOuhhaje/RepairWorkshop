# Routes et écrans — FE-02/03 (validées)

Les 27 gabarits ne sont pas 27 pages indépendantes. Variantes partagées, dialogs locaux et workspace imbriqué. Sources : [inventaire UX](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/03-screen-inventory.md), [galerie](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/mockups/README.md).

| MF | Écran | Rôle écran (garde serveur en plus) | Chemin SPA validé (conception) | Feature | Composant / props indicatives |
| --- | --- | --- | --- | --- | --- |
| MF-01 | Connexion | V / session | /login | auth | LoginPage / LoginForm(fields,onSubmit,pending,errors) |
| MF-02 | Inscription | V | /register | auth | RegisterPage / RegistrationForm(values,errors,onSubmit) |
| MF-03 | Vérification | C non vérifié actif | /verify-email | auth | VerifyEmailPage / VerificationPanel(status,onVerify,onResend) |
| MF-04 | Tableau de bord | G | /app/dashboard | dashboard | DashboardPage / KpiGrid(metrics), RecentCases(rows) |
| MF-05 | Clients | G,R | /app/clients | clients | ClientsPage / ClientTable(rows,actions), ClientDialog(initial,onSubmit) |
| MF-06 | Fiche client et appareils | G,R | /app/clients/:clientId ; /app/devices (variante) | clients,devices | ClientDetailPage / DeviceTable(rows), DeviceDialog(clientId,categories) |
| MF-07 | Liste des dossiers | G,R | /app/repair-cases | dossiers | RepairCasesPage / CaseFilters(criteria,onChange), CaseTable(rows) |
| MF-08 | Nouveau dossier | G,R | /app/repair-cases/new | dossiers | OpenCasePage / IntakeForm(clients,devices), AssignmentDialog(caseId) |
| MF-09 | Workspace dossier | G,R,T affecté | /app/repair-cases/:caseId (index) | dossiers | RepairWorkspace / CaseHeader(summary), StateSummary(projections), ActionPanel(actions) |
| MF-10 | Comptes | G | /app/users | users | UsersPage / AccountTable(rows), AccountDialog(role,values), ActivityDialog(account) |
| MF-11 | Paramètres et tarifs | G | /app/settings | settings | SettingsPage / TariffTable(rows), QuoteValidityForm(value) |
| MF-12 | Mes dossiers | T affecté | /app/my-cases | dossiers | RepairCasesPage / CaseFilters(criteria), CaseTable(rows) |
| MF-13 | Diagnostic | T affecté | /app/repair-cases/:caseId/diagnostic | diagnostics | DiagnosticTab / DiagnosticForm(data,onComplete), InvestigationForm |
| MF-14 | Devis et versions | G,R | /app/repair-cases/:caseId/quotes | quotes | QuotesTab / QuoteVersionList, QuoteEditor(lines,onSave), DiscountForm(G), DocumentLink |
| MF-15 | Interventions | T affecté | /app/repair-cases/:caseId/interventions | interventions,stock | InterventionsTab / InterventionCard(data,actions), PartRequestDialog |
| MF-16 | Tests | T affecté | /app/repair-cases/:caseId/tests | interventions | TestsTab / TestForm(interventionId), OutcomeDialog |
| MF-17 | Pièces | G,S | /app/stock/parts | stock | PartsPage / PartsTable(rows), PartDialog, LowStockAlert |
| MF-18 | Pièce / mouvements | G,S | /app/stock/parts/:partId ; /app/stock/movements (variante) | stock | PartDetailPage / StockSummary, MovementTable, MovementDialog(type,fields) |
| MF-19 | Demandes / réservations | G,S | /app/stock/reservations | stock | ReservationsPage / RequestTable, ReservationTable, LotDialog, MovementDialog |
| MF-20 | Situation financière | G,R | /app/repair-cases/:caseId/finance | finance | FinanceTab / ExpenseForm, FinancialSummary, CashPaymentDialog |
| MF-21 | Corrections | G ; R lecture | /app/repair-cases/:caseId/finance/corrections | finance | CorrectionsTab / HistoryTable, RectificationDialog, PaymentCorrectionDialog |
| MF-22 | Restitution | G,R | /app/repair-cases/:caseId/return | dossiers | ReturnTab / ReturnChecklist, ReturnConfirmDialog |
| MF-23 | Accueil / appareils client | C propriétaire | /portal ; /portal/devices ; /portal/repair-cases (variantes) | portal | PortalHome / OwnDeviceList, OwnCaseList |
| MF-24 | Suivi client | C propriétaire | /portal/repair-cases/:caseId | portal | PortalCase / StateSummary, OwnQuoteSummary, OwnPaymentList |
| MF-25 | Accord diagnostic | C propriétaire | /portal/repair-cases/:caseId/diagnostic-consent | portal | ConsentPage / DiagnosticTerms, ConsentForm |
| MF-26 | Décision devis | C propriétaire | /portal/repair-cases/:caseId/quotes/:versionId | portal | QuoteDecisionPage / QuoteReadOnly, DecisionConfirmDialog |
| MF-27 | Documents | G,R,C propriétaire selon document | /portal/repair-cases/:caseId/documents ; /app/repair-cases/:caseId/documents | documents | DocumentsPage / DocumentList, PrintableDocumentLink |

## Arbre logique (non exécutable)
- BrowserRouter > Routes > Route element. Racine `/` : résolution après /me (G dashboard, R dossiers, T my-cases, S stock/parts, C portal, non vérifié verify-email, anonyme login).
- PublicLayout : login/register. VerifyLayout : verify-email, session client actif non vérifié ; si jeton, confirmation POST explicite ; aucune mutation GET. Token jamais Redux, URL nettoyée dès lecture en mémoire selon 4.7.
- RequireSession > RequireInternal > InternalLayout (Outlet) > app/* ; RoleGate par enfant, workspace parent charge GetRepairCase via useParams(caseId). Les onglets autorisés sont des routes enfants avec Outlet ; finance/corrections imbriquée sans imposer deux chargements identiques. Pas d'onglets G/R exposés au T par simple maquette. Les variantes /app/devices et /app/stock/movements réutilisent MF-06/18, à dessiner. /app/stock/reservations inclut demandes, pas de page séparée nécessaire. /app/my-cases et /app/repair-cases partagent le composant, pas le cache d'une autre session.
- RequireSession > RequireVerifiedClient > PortalLayout > portal/* ; accès propriétaire imposé par chaque requête ; sous-routes de dossier. Documents restent contextualisés par dossier faute d'index global ; navigation portail "Mes documents" conduit à une sélection de dossier. Le lien client vers version utilise données soumises de ListOwnSubmittedVersions, jamais GetQuoteVersion (G/R).
- 403 (rôle incompatible), 404 (hors périmètre/absent, message générique), `path="*"` global et enfant. Pas de redirection automatique d'un 404 confidentiel vers détail. Retour post-login limité à URL relative autorisée (pas de redirection ouverte).
- F5 : Apache fallback uniquement GET/HEAD SPA, API/auth prioritaire ; GET /login React, POST /login Laravel. Aucun fallback JSON vers HTML. Deep links et back/forward préservent critères. Lazy loading par feature candidat, Suspense écran distinct de chargement des données.
- Dialogues création/édition, annulation, abandon, affectation, mouvements et paiement ne sont pas des nouvelles routes ; fermeture/back ne relance pas mutation. Refresh relit serveur, pas de restauration des confirmations physiques.

MF-17/18 : dialogue de suppression conditionnelle prévu FE-11, uniquement G/S ; backend vérifie toute dépendance et compteurs. Variante graphique à concevoir, pas de nouveau gabarit.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
