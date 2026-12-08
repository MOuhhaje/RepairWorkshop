# Catalogue des opérations REST — v0.19

Base [v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355). Les chemins sont complets, pas de DELETE générique ; exceptions CU05 pour fiche strictement sans compte, historique ni dépendance et CU23/FE-11 pour pièce inutilisée, sans historique ni dépendance, compteurs nuls. Codes API-E stables dans ce dossier ; priorité CU M/S/C. Les rôles sont des restrictions, jamais une garantie d’autorisation. Les requêtes sans corps ne transmettent aucun attribut autoritaire.

| ID | Méthode | URI | CU | Rôles | Opération | Entrée | Sortie / HTTP | Garde | Priorité |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| API-E01 | GET | `/sanctum/csrf-cookie` | 01 | PUBLIC | InitializeCsrf | — | — / 204 | Route infrastructure AT-12, pas un CU autonome. | M |
| API-E02 | POST | `/login` | 01 | PUBLIC | Authenticate | Login | Compte / 200 | Compte actif ; non vérifié limité au parcours de vérification. | M |
| API-E03 | POST | `/logout` | 01 | AUTH | EndSession | — | — / 204 | Invalider session ; même compte non vérifié. | M |
| API-E04 | GET | `/api/v1/me` | 01 | AUTH | GetSession | — | Compte / 200 | Session active, aucune permission métier supplémentaire. | M |
| API-E05 | POST | `/api/v1/auth/registrations` | 02 | PUBLIC | RegisterClient | Inscription | Compte / 201 | CLIENT imposé ; nouvelle fiche, aucun rattachement. | M |
| API-E06 | POST | `/api/v1/auth/email-verification` | 03 | C_NV | VerifyEmail | Verification | Compte / 200 | Compte actif, jeton lié, authentique, temporaire ; format 4.7. | M |
| API-E07 | POST | `/api/v1/auth/email-verification/resend` | 03 | C_NV | ResendVerificationEmail | — | — / 202 | Renvoi candidat, politique 4.7 ; acceptation du traitement ne garantit pas livraison. | M |
| API-E08 | GET | `/api/v1/users` | 04 | G | ListAccounts | — | Compte[] / 200 | G seul ; données minimales. | M |
| API-E09 | POST | `/api/v1/users` | 04 | G | CreateInternalAccount | CompteInterne | Compte / 201 | Rôle interne unique, email unique. | M |
| API-E10 | GET | `/api/v1/users/{user}` | 04 | G | GetAccount | — | Compte / 200 |  | M |
| API-E11 | PATCH | `/api/v1/users/{user}` | 04 | G | UpdateInternalProfile | ProfilInterne | Compte / 200 | Nom/prénom seuls ; changement email/rôle ouvert ; compte interne uniquement. | M |
| API-E12 | PATCH | `/api/v1/users/{user}/activity` | 04 | G | SetAccountActivity | Activite | Compte / 200 | D39 ; révocation et dernier gérant 4.7. | M |
| API-E13 | GET | `/api/v1/clients` | 05 | GR | ListClients | — | Client[] / 200 | Pas de liaison historique. | M |
| API-E14 | POST | `/api/v1/clients` | 05 | GR | CreateClient | ClientInput | Client / 201 | Fiche administrative sans compte, ne permet pas ouverture dossier sans propriétaire vérifié ; aucun rattachement. | M |
| API-E15 | GET | `/api/v1/clients/{client}` | 05 | GR | GetClient | — | Client / 200 |  | M |
| API-E16 | PATCH | `/api/v1/clients/{client}` | 05 | GR | UpdateClient | ClientPatch | Client / 200 | Coordonnées de fiche, jamais modification du compte associé ni rattachement. | M |
| API-E17 | GET | `/api/v1/device-categories` | 06,10 | GR | ListCategories | — | Categorie[] / 200 | Lecture de référence pour réception/tarifs. | M |
| API-E18 | GET | `/api/v1/devices` | 06 | GR | ListDevices | — | Appareil[] / 200 | Périmètre autorisé. | M |
| API-E19 | POST | `/api/v1/devices` | 06 | GR | CreateDevice | AppareilInput | Appareil / 201 | Client existant, propriété vérifiée à ouverture dossier. | M |
| API-E20 | GET | `/api/v1/devices/{device}` | 06 | GR | GetDevice | — | Appareil / 200 |  | M |
| API-E21 | PATCH | `/api/v1/devices/{device}` | 06 | GR | UpdateDevice | AppareilPatch | Appareil / 200 | Pas de transfert propriétaire ; garde historique catégorie ouverte. | M |
| API-E22 | GET | `/api/v1/repair-cases` | 08,37 | GRT | ListRepairCases | — | Dossier[] / 200 | T uniquement affectés ; filtres avant pagination. | M |
| API-E23 | POST | `/api/v1/repair-cases` | 07 | GR | OpenRepairCase | DossierInput | Dossier / 201 | D25/RG08 ; un actif/appareil, compte actif vérifié. | M |
| API-E24 | GET | `/api/v1/repair-cases/{repair_case}` | 08 | GRT | GetRepairCase | — | Dossier / 200 | T affecté ; projection minimale sans finance. | M |
| API-E25 | POST | `/api/v1/repair-cases/{repair_case}/assignment` | 09 | GR | AssignTechnician | AffectationInput | Affectation / 201 | Technicien actif, affectation unique D33. | M |
| API-E26 | GET | `/api/v1/device-categories/{category}/diagnostic-tariff` | 10 | G | GetDiagnosticTariff | — | Tarif / 200 |  | M |
| API-E27 | PUT | `/api/v1/device-categories/{category}/diagnostic-tariff` | 10 | G | SetDiagnosticTariff | TarifInput | Tarif / 200 | Montant positif ; snapshots inchangés. | M |
| API-E28 | GET | `/api/v1/repair-cases/{repair_case}/diagnostic-terms` | 11 | GR | ReadDiagnosticTermsStaff | — | ConditionsDiagnostic / 200 | Communication uniquement. | M |
| API-E29 | GET | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-terms` | 11 | C | ReadDiagnosticTerms | — | ConditionsDiagnostic / 200 | Propriétaire vérifié. | M |
| API-E30 | POST | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | 11 | C | AcceptDiagnosticTerms | Consentement | Accord / 201 | D26, recontrôler montant/conditions présentés ; auteur serveur. | M |
| API-E31 | GET | `/api/v1/repair-cases/{repair_case}/diagnostic` | 12 | T | GetDiagnostic | — | Diagnostic / 200 | Affecté ; droits lecture personnel autres ouverts. | M |
| API-E32 | POST | `/api/v1/repair-cases/{repair_case}/diagnostic` | 12 | T | StartDiagnostic | — | Diagnostic / 201 | Accord préalable, diagnostic unique. | M |
| API-E33 | POST | `/api/v1/diagnostics/{diagnostic}/completion` | 12 | T | CompleteDiagnostic | DiagnosticConclusion | Diagnostic / 200 | Affecté, constats historiques préservés. | M |
| API-E34 | POST | `/api/v1/diagnostics/{diagnostic}/investigations` | 12 | T | AppendInvestigation | Investigation | InvestigationResult / 201 | Journal générique append-only, pas de deuxième tarif. | M |
| API-E35 | GET | `/api/v1/repair-cases/{repair_case}/quotes` | 13,14,17 | GR | GetQuote | — | Devis / 200 |  | M |
| API-E36 | POST | `/api/v1/repair-cases/{repair_case}/quotes` | 13 | GR | CreateQuoteDraft | BrouillonInput | Devis / 201 | Devis logique unique, diagnostic snapshot serveur. | M |
| API-E37 | PUT | `/api/v1/quote-versions/{version}/lines` | 13 | GR | UpdateQuoteDraft | BrouillonInput | Version / 200 | Remplacement complet des lignes du brouillon ; remise existante doit rester admissible. | M |
| API-E38 | POST | `/api/v1/quote-versions/{version}/submission` | 14 | GR | SubmitQuote | — | Version / 200 | Brouillon en vigueur ; fige contenu et échéance. | M |
| API-E39 | POST | `/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision` | 15,16 | C | DecideQuote | DecisionInput | DecisionResult / 201 | AcceptQuote/RejectQuote ; version soumise courante, avant échéance, propriétaire ; insuffisance stock = succès avec ATTENTE_PIECES. | M |
| API-E40 | POST | `/api/v1/quotes/{quote}/versions` | 17 | GR | ReviseQuote | RevisionInput | Version / 201 | Remplacement atomique D41 ; suspendre travaux concernés, libérer restant. | M |
| API-E41 | GET | `/api/v1/workshop-settings` | 18 | G | GetWorkshopSettings | — | Settings / 200 |  | M |
| API-E42 | PATCH | `/api/v1/workshop-settings/quote-validity` | 18 | G | SetQuoteValidity | ValiditeInput | Settings / 200 | Aucune modification historique ; durée réserve D44 ouverte. | M |
| API-E94 | PATCH | `/api/v1/workshop-settings/reservation-duration` | 21 (support) | G | SetReservationDuration | ReservationDurationInput | Settings / 200 | D44-A/F ; positif en secondes, nouveaux lots uniquement, trace. | M |
| API-E43 | PUT | `/api/v1/quote-versions/{version}/discount` | 19 | G | ApplyQuoteDiscount | RemiseInput | Version / 200 | Brouillon uniquement ; sinon créer nouvelle version. Hors diagnostic, plafond sous-total. | M |
| API-E44 | GET | `/api/v1/parts/catalog` | 20 | T | ListPartsForRequest | — | PieceLimitée[] / 200 | Projection minimale ; demandes seulement sur dossier affecté. | M |
| API-E45 | POST | `/api/v1/repair-cases/{repair_case}/part-requests` | 20 | T | RequestParts | DemandeInput | Demande / 201 | T affecté ; pas de sortie. | M |
| API-E46 | GET | `/api/v1/part-requests` | 21 | GS | ListPartRequests | — | Demande[] / 200 | Données logistiques nécessaires seulement. | M |
| API-E47 | GET | `/api/v1/stock-reservations` | 21 | GS | ListReservations | — | Reservation[] / 200 | Données logistiques seulement. | M |
| API-E48 | POST | `/api/v1/repair-cases/{repair_case}/stock-reservations` | 21 | GS | ReserveRemainingParts | ReserveInput | ReservationResult / 200 | Lot complet ou aucun ; résultat insuffisant normal, D44 revalidation. | M |
| API-E49 | POST | `/api/v1/stock-reservations/{reservation}/releases` | 22 | GS | ReleaseReservations | LiberationInput | Reservation / 200 | Restant non sorti, motif et état compatibles. | M |
| API-E50 | GET | `/api/v1/parts` | 23 | GS | ListParts | — | Piece[] / 200 | Stock et coûts réservés personnel habilité. | M |
| API-E51 | POST | `/api/v1/parts` | 23 | GS | CreatePart | PieceInput | Piece / 201 | Référence unique ; stock initial serveur zéro. | M |
| API-E52 | GET | `/api/v1/parts/{part}` | 23 | GS | GetPart | — | Piece / 200 |  | M |
| API-E53 | PATCH | `/api/v1/parts/{part}` | 23 | GS | UpdatePart | PiecePatch | Piece / 200 | Pas de mutation directe stock/CUMP/référence historique. | M |
| API-E93 | DELETE | `/api/v1/parts/{part}` | 23 | GS | DeleteUnusedPart | — | — / 204 | Gérant/gestionnaire stock actifs. CU-23 / FE-11 : uniquement référence sans historique ni dépendance (mouvements, réservations, demandes, lignes de devis, frais ou autres liens), stock physique et réservé nuls. Vérification et suppression atomiques, RESTRICT, aucune cascade ; refus 409 si garde non satisfaite. | M |
| API-E54 | POST | `/api/v1/stock-movements` | 24 | GS | RecordStockMovement | MouvementInput | Mouvement / 201 | TX12 ; coûts serveur, quantités, réserve, origine et dossier cohérents. | M |
| API-E55 | GET | `/api/v1/alerts/low-stock` | 25 | GS | ListLowStock | — | Piece[] / 200 | Seuil disponible candidat ; priorité S. | S |
| API-E56 | GET | `/api/v1/repair-cases/{repair_case}/interventions` | 26 | T | ListInterventions | — | Intervention[] / 200 | T affecté. | M |
| API-E57 | POST | `/api/v1/repair-cases/{repair_case}/interventions` | 26 | T | PlanIntervention | PlanInput | Intervention / 201 | Version acceptée et affectation unique ; ne démarre pas travaux. | M |
| API-E58 | POST | `/api/v1/interventions/{intervention}/start` | 26 | T | StartIntervention | — | Intervention / 200 | T affecté ; PLANIFIEE ; accord/réserve valides. | M |
| API-E59 | POST | `/api/v1/interventions/{intervention}/suspension` | 26 | T | SuspendIntervention | Motif | Intervention / 200 | T affecté ; EN_COURS ; trace. | M |
| API-E60 | POST | `/api/v1/interventions/{intervention}/resume` | 26 | T | ResumeIntervention | — | Intervention / 200 | T affecté ; SUSPENDUE admissible ; mêmes autorisation et affectation. | M |
| API-E61 | POST | `/api/v1/interventions/{intervention}/completion` | 26 | T | CompleteIntervention | InterventionFin | Intervention / 200 | T affecté ; Non terminale selon DET-06 ; résultat technique séparé. | M |
| API-E62 | POST | `/api/v1/interventions/{intervention}/tests` | 27 | T | RecordTechnicalTest | TestInput | Test / 201 | Catalogue requis ouvert ; résultat test ≠ issue dossier. | M |
| API-E63 | POST | `/api/v1/repair-cases/{repair_case}/technical-outcome` | 27 | T | DetermineTechnicalOutcome | IssueInput | Dossier / 200 | Succès après validation tests requis ; état admissible. | M |
| API-E64 | POST | `/api/v1/repair-cases/{repair_case}/actual-expenses` | 28 | GR | RecordActualExpense | FraisInput | Frais / 201 | D27/D30/D38 : coût et taux calculés/contrôlés, justificatifs, pas de doublon. | M |
| API-E65 | GET | `/api/v1/repair-cases/{repair_case}/actual-expenses` | 28 | GR | ListActualExpenses | — | Frais[] / 200 | Lecture GR. | M |
| API-E66 | POST | `/api/v1/repair-cases/{repair_case}/finish-without-repair` | 29 | GR | FinishWithoutRepair | Motif | Dossier / 200 | D40 ; avant premier début ; distinct de CU42 et CU33. | M |
| API-E67 | POST | `/api/v1/repair-cases/{repair_case}/financial-situation` | 29 | GR | FinalizeAmount | — | Finance / 201 | Issue connue, plafond D27, D36 ; zéro admis, aucune entrée montant. | M |
| API-E68 | POST | `/api/v1/financial-situations/{financial_situation}/amount-rectifications` | 29 | G | RectifyAmount | RectificationInput | Rectification / 201 | D43 avant tout paiement historique et restitution/clôture ; recalcul même situation. | M |
| API-E69 | POST | `/api/v1/financial-situations/{financial_situation}/payments` | 30 | GR | RecordCashPayment | PaiementInput | Paiement / 201 | Espèces exactes >0, reçu unique ; aucun retry aveugle. | M |
| API-E70 | POST | `/api/v1/payments/{payment}/correction` | 31 | G | CorrectPayment | CorrectionInput | Correction / 201 | Annulation fictive vs remboursement intégral ; dette explicite ; original préservé. | M |
| API-E71 | GET | `/api/v1/repair-cases/{repair_case}/financial-history` | 32 | GR | GetFinancialHistory | — | FinanceHistorique / 200 | Correction distincte rectification ; aucune preuve privée brute. | M |
| API-E72 | POST | `/api/v1/repair-cases/{repair_case}/return` | 33 | GR | ReturnDevice | RestitutionInput | Restitution / 201 | Issue connue, solde nul, tests si succès, libération et clôture atomiques ; geste réel. | M |
| API-E73 | GET | `/api/v1/portal/repair-cases` | 34 | C | ListOwnCases | — | DossierClient[] / 200 | Compte vérifié, propriétaire seulement. | M |
| API-E74 | GET | `/api/v1/portal/repair-cases/{repair_case}` | 34 | C | GetClientPortal | — | PortailDetail / 200 | Aucun brouillon ni données de coût/tech privé. | M |
| API-E75 | GET | `/api/v1/portal/repair-cases/{repair_case}/quotes` | 34,35 | C | ListOwnSubmittedVersions | — | Version[] / 200 | Versions effectivement soumises, propriétaire ; historique immuable. | M |
| API-E76 | GET | `/api/v1/quote-versions/{version}/document` | 35 | DOC | GetPrintableQuote | — | HTML / 200 | G/R ou C propriétaire vérifié ; autres droits fins ouverts et refus par défaut ; soumis uniquement. | M |
| API-E77 | GET | `/api/v1/payments/{payment}/receipt` | 35 | DOC | GetReceipt | — | HTML / 200 | G/R ou C propriétaire vérifié ; reçu corrigé marqué comme tel. | M |
| API-E78 | GET | `/api/v1/dashboard` | 36 | G | GetDashboard | — | Dashboard / 200 | KPI candidats ; périodes/population O12 ouvertes. | M |
| API-E79 | GET | `/api/v1/repair-cases/{repair_case}/status-history` | 38 | GR | GetCaseHistory | — | HistoriqueStatut[] / 200 | Droits fins T ouverts ; GR minimum. | S |
| API-E80 | GET | `/api/v1/stock-movements` | 38 | GS | GetStockHistory | — | Mouvement[] / 200 | Historique stock seul. | S |
| API-E81 | GET | `/api/v1/exports/repair-cases` | 40 | G | ExportAuthorizedData | — | CSV / 200 | Facultatif, périmètre G ; limites et format CSV facultatif, aucune exportation privée brute. | C |
| API-E82 | POST | `/api/v1/repair-cases/{repair_case}/abandonment-reports` | 41 | GR | SignalAbandon | Motif | Abandon / 201 | G/R signalent selon matrice ; pas de clôture automatique. | S |
| API-E83 | POST | `/api/v1/repair-cases/{repair_case}/pending-abandonment/decision` | 41 | G | DecideAbandon | AbandonDecision | Abandon / 200 | Cible logique signalement courant unique à vérifier ; ambiguïté = conflit, pas de sélection BIGINT. | S |
| API-E84 | POST | `/api/v1/repair-cases/{repair_case}/cancellation` | 42 | GR | CancelRepairCase | Motif | Annulation / 201 | G/R avant début, G seul après ; jamais après succès/clôture. | M |
| API-E85 | DELETE | `/api/v1/clients/{client}` | 05 | GR | DeleteUnlinkedClient | — | — / 204 | CU05 : uniquement fiche sans compte lié, sans historique et sans dépendance ; refus atomique sinon. Aucune cascade. | M |
| API-E86 | GET | `/api/v1/assignable-technicians` | 09 | GR | ListAssignableTechnicians | — | TechnicienRef[] / 200 | Techniciens actifs ; disponible signifie admissible à affectation, pas disponibilité horaire. | M |
| API-E87 | GET | `/api/v1/quotes/{quote}/versions` | 13,17,35 | GR | ListQuoteVersions | — | Version[] / 200 | Historique personnel autorisé, brouillon courant compris. | M |
| API-E88 | GET | `/api/v1/quote-versions/{version}` | 13,17,35 | GR | GetQuoteVersion | — | Version / 200 | Version historique ou brouillon, personnel autorisé seulement. | M |
| API-E89 | GET | `/api/v1/portal/profile` | 34 | C | GetOwnProfile | — | ProfilClient / 200 | Fiche propre uniquement. | M |
| API-E90 | GET | `/api/v1/portal/devices` | 34 | C | ListOwnDevices | — | AppareilClient[] / 200 | Appareils propres uniquement. | M |
| API-E91 | GET | `/api/v1/portal/repair-cases/{repair_case}/payments` | 34,35 | C | ListOwnPayments | — | PaiementClient[] / 200 | Paiements historiques propres ; invalidation explicite, aucun coût ou preuve interne. | M |
| API-E92 | GET | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` | 34,11 | C | GetOwnDiagnosticConsent | — | Accord / 200 | Accord propre s’il existe, 404 sinon. | M |

## Légende
| Code | Périmètre |
| --- | --- |
| PUBLIC | Visiteur (CSRF anonyme) |
| AUTH | Compte actif authentifié (C non vérifié limité) |
| C_NV | Client actif authentifié, parcours vérification |
| G | Gérant actif |
| GR | Gérant/réceptionniste actifs |
| GRT | Gérant/réceptionniste ou technicien affecté |
| C | Client actif vérifié propriétaire |
| T | Technicien actif affecté (catalogue minimal si hors dossier) |
| GS | Gérant/gestionnaire stock actifs |
| DOC | G/R ou client actif vérifié propriétaire ; autres droits ouverts |

CU39 : notification différée facultative, pas de route publique de déclenchement ; NotifyAuthorizedRecipient après commit. CU21/22 relance automatique via workflow/job interne, pas de compte HTTP système. CU17 création de version et CU19 remise sur brouillon, puis soumission et accord distincts. Les points ouverts sont listés dans 06-arbitrages.md.

## Correspondance de nomenclature (API-02)

Les anciens chemins sont retirés du contrat, sans alias de compatibilité ni redirection.

| Brouillon français | v0.16 anglais |
| --- | --- |
| `/api/v1/auth/inscriptions` | `/api/v1/auth/registrations` |
| `/api/v1/auth/verification-email` | `/api/v1/auth/email-verification` |
| `/api/v1/auth/verification-email/renvoi` | `/api/v1/auth/email-verification/resend` |
| `/api/v1/utilisateurs` | `/api/v1/users` |
| `/api/v1/utilisateurs/{utilisateur}` | `/api/v1/users/{user}` |
| `/api/v1/utilisateurs/{utilisateur}/activite` | `/api/v1/users/{user}/activity` |
| `/api/v1/categories-appareil` | `/api/v1/device-categories` |
| `/api/v1/appareils` | `/api/v1/devices` |
| `/api/v1/appareils/{appareil}` | `/api/v1/devices/{device}` |
| `/api/v1/dossiers` | `/api/v1/repair-cases` |
| `/api/v1/dossiers/{dossier}` | `/api/v1/repair-cases/{repair_case}` |
| `/api/v1/dossiers/{dossier}/affectation` | `/api/v1/repair-cases/{repair_case}/assignment` |
| `/api/v1/categories-appareil/{categorie}/tarif-diagnostic` | `/api/v1/device-categories/{category}/diagnostic-tariff` |
| `/api/v1/dossiers/{dossier}/conditions-diagnostic` | `/api/v1/repair-cases/{repair_case}/diagnostic-terms` |
| `/api/v1/portail/dossiers/{dossier}/conditions-diagnostic` | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-terms` |
| `/api/v1/portail/dossiers/{dossier}/accord-diagnostic` | `/api/v1/portal/repair-cases/{repair_case}/diagnostic-consent` |
| `/api/v1/dossiers/{dossier}/diagnostic` | `/api/v1/repair-cases/{repair_case}/diagnostic` |
| `/api/v1/diagnostics/{diagnostic}/conclusion` | `/api/v1/diagnostics/{diagnostic}/completion` |
| `/api/v1/dossiers/{dossier}/devis` | `/api/v1/repair-cases/{repair_case}/quotes` |
| `/api/v1/versions-devis/{version}/lignes` | `/api/v1/quote-versions/{version}/lines` |
| `/api/v1/versions-devis/{version}/soumission` | `/api/v1/quote-versions/{version}/submission` |
| `/api/v1/portail/dossiers/{dossier}/versions-devis/{version}/decision` | `/api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision` |
| `/api/v1/devis/{devis}/versions` | `/api/v1/quotes/{quote}/versions` |
| `/api/v1/parametres-atelier` | `/api/v1/workshop-settings` |
| `/api/v1/parametres-atelier/validite-devis` | `/api/v1/workshop-settings/quote-validity` |
| `/api/v1/versions-devis/{version}/remise` | `/api/v1/quote-versions/{version}/discount` |
| `/api/v1/pieces/catalogue` | `/api/v1/parts/catalog` |
| `/api/v1/dossiers/{dossier}/demandes-piece` | `/api/v1/repair-cases/{repair_case}/part-requests` |
| `/api/v1/demandes-piece` | `/api/v1/part-requests` |
| `/api/v1/reservations-stock` | `/api/v1/stock-reservations` |
| `/api/v1/dossiers/{dossier}/reservations-stock` | `/api/v1/repair-cases/{repair_case}/stock-reservations` |
| `/api/v1/reservations-stock/{reservation}/liberations` | `/api/v1/stock-reservations/{reservation}/releases` |
| `/api/v1/pieces` | `/api/v1/parts` |
| `/api/v1/pieces/{piece}` | `/api/v1/parts/{part}` |
| `/api/v1/mouvements-stock` | `/api/v1/stock-movements` |
| `/api/v1/alertes/stock-faible` | `/api/v1/alerts/low-stock` |
| `/api/v1/dossiers/{dossier}/interventions` | `/api/v1/repair-cases/{repair_case}/interventions` |
| `/api/v1/interventions/{intervention}/demarrage` | `/api/v1/interventions/{intervention}/start` |
| `/api/v1/interventions/{intervention}/reprise` | `/api/v1/interventions/{intervention}/resume` |
| `/api/v1/interventions/{intervention}/terminaison` | `/api/v1/interventions/{intervention}/completion` |
| `/api/v1/dossiers/{dossier}/resultat-technique` | `/api/v1/repair-cases/{repair_case}/technical-outcome` |
| `/api/v1/dossiers/{dossier}/frais-reels` | `/api/v1/repair-cases/{repair_case}/actual-expenses` |
| `/api/v1/dossiers/{dossier}/fin-sans-travaux` | `/api/v1/repair-cases/{repair_case}/finish-without-repair` |
| `/api/v1/dossiers/{dossier}/situation-financiere` | `/api/v1/repair-cases/{repair_case}/financial-situation` |
| `/api/v1/situations-financieres/{situation}/rectifications` | `/api/v1/financial-situations/{financial_situation}/amount-rectifications` |
| `/api/v1/situations-financieres/{situation}/paiements` | `/api/v1/financial-situations/{financial_situation}/payments` |
| `/api/v1/paiements/{paiement}/correction` | `/api/v1/payments/{payment}/correction` |
| `/api/v1/dossiers/{dossier}/historique-financier` | `/api/v1/repair-cases/{repair_case}/financial-history` |
| `/api/v1/dossiers/{dossier}/restitution` | `/api/v1/repair-cases/{repair_case}/return` |
| `/api/v1/portail/dossiers` | `/api/v1/portal/repair-cases` |
| `/api/v1/portail/dossiers/{dossier}` | `/api/v1/portal/repair-cases/{repair_case}` |
| `/api/v1/portail/dossiers/{dossier}/devis` | `/api/v1/portal/repair-cases/{repair_case}/quotes` |
| `/api/v1/versions-devis/{version}/document` | `/api/v1/quote-versions/{version}/document` |
| `/api/v1/paiements/{paiement}/recu` | `/api/v1/payments/{payment}/receipt` |
| `/api/v1/tableau-de-bord` | `/api/v1/dashboard` |
| `/api/v1/dossiers/{dossier}/historique-statut` | `/api/v1/repair-cases/{repair_case}/status-history` |
| `/api/v1/exports/dossiers` | `/api/v1/exports/repair-cases` |
| `/api/v1/dossiers/{dossier}/abandons` | `/api/v1/repair-cases/{repair_case}/abandonment-reports` |
| `/api/v1/dossiers/{dossier}/abandon-en-attente/decision` | `/api/v1/repair-cases/{repair_case}/pending-abandonment/decision` |
| `/api/v1/dossiers/{dossier}/annulation` | `/api/v1/repair-cases/{repair_case}/cancellation` |
| `/api/v1/techniciens-disponibles` | `/api/v1/assignable-technicians` |
| `/api/v1/versions-devis/{version}` | `/api/v1/quote-versions/{version}` |
| `/api/v1/portail/profil` | `/api/v1/portal/profile` |
| `/api/v1/portail/appareils` | `/api/v1/portal/devices` |
| `/api/v1/portail/dossiers/{dossier}/paiements` | `/api/v1/portal/repair-cases/{repair_case}/payments` |

TR-10 : Idempotency-Key obligatoire uniquement E30, E39, E48, E49, E54, E64, E68, E69, E70, E72 ; [sémantique](../transaction-design/06-idempotency.md). E42 reste limité à la validité des devis ; sa mention historique D44 ouverte est précisée par E94.
