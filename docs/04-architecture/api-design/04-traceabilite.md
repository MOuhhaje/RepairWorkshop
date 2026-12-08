# Matrice CU → API → backend → TX → EF → tests

Source : [catalogue backend v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355/docs/04-architecture/backend-design/02-catalogue-actions-workflows.md). EF-02 et CA correspondants transversaux ; les liens sont des contributions, aucun test exécuté. CU39 couvert par mécanisme interne, non endpoint.

| CU | Module | Opération backend | Endpoints | TX | EF | Tests | Priorité |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CU-01 | Identity | Authenticate / EndSession | API-E01, API-E02, API-E03, API-E04 | — | EF-01 | T09,T10 | M |
| CU-02 | Identity/Reception | RegisterClient | API-E05 | TX01 | EF-31 | T60 | M |
| CU-03 | Identity | VerifyEmail | API-E06, API-E07 | TX02 | EF-31 | T46,T60 | M |
| CU-04 | Identity | CreateInternalAccount / SetAccountActivity | API-E08, API-E09, API-E10, API-E11, API-E12 | TX02-A | EF-03 | T86 | M |
| CU-05 | Reception | ManageClient | API-E13, API-E14, API-E15, API-E16, API-E85 | — | EF-04 | T60 | M |
| CU-06 | Reception | ManageDevice | API-E17, API-E18, API-E19, API-E20, API-E21 | — | EF-05 | T11,T60 | M |
| CU-07 | Dossiers | OpenRepairCase | API-E23 | TX03 | EF-06 | T11,T60,T80 | M |
| CU-08 | Dossiers | ListRepairCases / GetRepairCase | API-E22, API-E24 | lecture | EF-06/08 | T47 | M |
| CU-09 | Dossiers | AssignTechnician | API-E25, API-E86 | TX04 | EF-07 | T75,T76,T85 | M |
| CU-10 | Diagnostic | SetDiagnosticTariff | API-E17, API-E26, API-E27 | — | EF-36 | T70 | M |
| CU-11 | Diagnostic | AcceptDiagnosticTerms / ReadDiagnosticTerms | API-E28, API-E29, API-E30, API-E92 | TX05 | EF-32/37 | T61,T70 | M |
| CU-12 | Diagnostic | StartDiagnostic / CompleteDiagnostic / AppendInvestigation | API-E31, API-E32, API-E33, API-E34 | TX06 | EF-09/15/32 | T74,T85 | M |
| CU-13 | Quotes | CreateQuoteDraft | API-E35, API-E36, API-E37, API-E87, API-E88 | TX07 | EF-10/32 | T12,T77 | M |
| CU-14 | Quotes | SubmitQuote | API-E35, API-E38 | TX08 | EF-11/15/41 | T44,T89 | M |
| CU-15 | Quotes/Stock | AcceptQuote | API-E39 | TX09 | EF-12/15/38/41 | T50,T91 | M |
| CU-16 | Quotes | RejectQuote | API-E39 | TX09 | EF-12/15 | T77,T91 | M |
| CU-17 | Quotes/Stock/Interventions | ReviseQuote | API-E35, API-E40, API-E87, API-E88 | TX10 | EF-13/15/39 | T49,T90 | M |
| CU-18 | Settings | SetQuoteValidity | API-E41, API-E42 | — | EF-41 | T44 | M |
| CU-19 | Quotes | ApplyQuoteDiscount | API-E43 | TX07/TX10 | EF-42 | T45,T89 | M |
| CU-20 | Stock | RequestParts | API-E44, API-E45 | — | EF-19 | T27,T78 | M |
| CU-21 | Stock | ReserveRemainingParts / RetryReservations | API-E46, API-E47, API-E48 | TX11 | EF-19/38 | T29,T50,T98 | M |
| CU-22 | Stock | ReleaseReservations | API-E49 | TX12 ou parent | EF-39 | T49,T57 | M |
| CU-23 | Stock | ManagePart | API-E50, API-E51, API-E52, API-E53, API-E93 | — | EF-17 | À spécifier (FET-11 UI) | M |
| CU-24 | Stock | ReceiveParts / IssueParts / ReturnParts / RecordLoss / AdjustStock | API-E54 | TX12 | EF-18/40/46 | T13,T32,T43,T51,T53,T66,T67 | M |
| CU-25 | Stock/Reporting | ListLowStock | API-E55 | lecture | EF-20 | T18 | S |
| CU-26 | Interventions | Plan / Start / Suspend / Resume / CompleteIntervention | API-E56, API-E57, API-E58, API-E59, API-E60, API-E61 | TX13/TX14 | EF-14/15/46 | T69,T78,T79,T92,T97 | M |
| CU-27 | Interventions | RecordTechnicalTest / DetermineTechnicalOutcome | API-E62, API-E63 | TX15 | EF-15/16 | T08,T99 | M |
| CU-28 | Finance | RecordActualExpense | API-E64, API-E65 | — | EF-33 | T55,T62,T63,T71 | M |
| CU-29 | Finance/Dossiers | FinishWithoutRepair / FinalizeAmount / RectifyAmount | API-E66, API-E67, API-E68 | TX16-F/TX16/TX16-R | EF-34/15/35/43 | T72,T73,T80,T81,T87,T88,T93,T94,T95,T96 | M |
| CU-30 | Finance | RecordCashPayment | API-E69 | TX17 | EF-21 | T30,T54,T95 | M |
| CU-31 | Finance | CorrectPayment / RecordFullRefund | API-E70 | TX18 | EF-22/43 | T54,T64,T65 | M |
| CU-32 | Finance | GetFinancialHistory | API-E71 | lecture | EF-43 | T64,T65 | M |
| CU-33 | Dossiers/Finance | ReturnDevice | API-E72 | TX22 | EF-15/23/35/39 | T65,T81,T95,T99 | M |
| CU-34 | ReadModels | GetClientPortal | API-E73, API-E74, API-E75, API-E89, API-E90, API-E91, API-E92 | lecture | EF-24 | T47,T60 | M |
| CU-35 | Documents | GetPrintableQuote / GetReceipt | API-E75, API-E76, API-E77, API-E87, API-E88, API-E91 | lecture | EF-28 | T48,T64 | M |
| CU-36 | Reporting | GetDashboard | API-E78 | lecture | EF-25 | T18 | M |
| CU-37 | Reporting | SearchRepairCases | API-E22 | lecture | EF-26 | T14,T47 | M |
| CU-38 | Reporting | GetHistory | API-E79, API-E80 | lecture | EF-27 | T47 | S |
| CU-39 | Notifications | NotifyAuthorizedRecipient | Interne : événement/job | après commit | EF-29 | — | C |
| CU-40 | Export | ExportAuthorizedData | API-E81 | lecture/job optionnel | EF-30 | — | C |
| CU-41 | Dossiers/Stock | SignalAbandon / DecideAbandon | API-E82, API-E83 | TX20/TX21 | EF-44/39 | T52,T68 | S |
| CU-42 | Dossiers/Stock/Interventions | CancelRepairCase | API-E84 | TX19 | EF-15/34/35/39/45 | T57,T58,T59,T69,T82,T83 | M |

## Matrice permissions par opération
| ID | G | R | T | S | C | Public | Garde |
| --- | --- | --- | --- | --- | --- | --- | --- |
| API-E01 | — | — | — | — | — | ✓ | Route infrastructure AT-12, pas un CU autonome. |
| API-E02 | — | — | — | — | — | ✓ | Compte actif ; non vérifié limité au parcours de vérification. |
| API-E03 | ✓ | ✓ | ✓ | ✓ | ✓ | — | Invalider session ; même compte non vérifié. |
| API-E04 | ✓ | ✓ | ✓ | ✓ | ✓ | — | Session active, aucune permission métier supplémentaire. |
| API-E05 | — | — | — | — | — | ✓ | CLIENT imposé ; nouvelle fiche, aucun rattachement. |
| API-E06 | — | — | — | — | ✓ | — | Compte actif, jeton lié, authentique, temporaire ; format 4.7. |
| API-E07 | — | — | — | — | ✓ | — | Renvoi candidat, politique 4.7 ; acceptation du traitement ne garantit pas livraison. |
| API-E08 | ✓ | — | — | — | — | — | G seul ; données minimales. |
| API-E09 | ✓ | — | — | — | — | — | Rôle interne unique, email unique. |
| API-E10 | ✓ | — | — | — | — | — |  |
| API-E11 | ✓ | — | — | — | — | — | Nom/prénom seuls ; changement email/rôle ouvert ; compte interne uniquement. |
| API-E12 | ✓ | — | — | — | — | — | D39 ; révocation et dernier gérant 4.7. |
| API-E13 | ✓ | ✓ | — | — | — | — | Pas de liaison historique. |
| API-E14 | ✓ | ✓ | — | — | — | — | Fiche administrative sans compte, ne permet pas ouverture dossier sans propriétaire vérifié ; aucun rattachement. |
| API-E15 | ✓ | ✓ | — | — | — | — |  |
| API-E16 | ✓ | ✓ | — | — | — | — | Coordonnées de fiche, jamais modification du compte associé ni rattachement. |
| API-E17 | ✓ | ✓ | — | — | — | — | Lecture de référence pour réception/tarifs. |
| API-E18 | ✓ | ✓ | — | — | — | — | Périmètre autorisé. |
| API-E19 | ✓ | ✓ | — | — | — | — | Client existant, propriété vérifiée à ouverture dossier. |
| API-E20 | ✓ | ✓ | — | — | — | — |  |
| API-E21 | ✓ | ✓ | — | — | — | — | Pas de transfert propriétaire ; garde historique catégorie ouverte. |
| API-E22 | ✓ | ✓ | ✓ | — | — | — | T uniquement affectés ; filtres avant pagination. |
| API-E23 | ✓ | ✓ | — | — | — | — | D25/RG08 ; un actif/appareil, compte actif vérifié. |
| API-E24 | ✓ | ✓ | ✓ | — | — | — | T affecté ; projection minimale sans finance. |
| API-E25 | ✓ | ✓ | — | — | — | — | Technicien actif, affectation unique D33. |
| API-E26 | ✓ | — | — | — | — | — |  |
| API-E27 | ✓ | — | — | — | — | — | Montant positif ; snapshots inchangés. |
| API-E28 | ✓ | ✓ | — | — | — | — | Communication uniquement. |
| API-E29 | — | — | — | — | ✓ | — | Propriétaire vérifié. |
| API-E30 | — | — | — | — | ✓ | — | D26, recontrôler montant/conditions présentés ; auteur serveur. |
| API-E31 | — | — | ✓ | — | — | — | Affecté ; droits lecture personnel autres ouverts. |
| API-E32 | — | — | ✓ | — | — | — | Accord préalable, diagnostic unique. |
| API-E33 | — | — | ✓ | — | — | — | Affecté, constats historiques préservés. |
| API-E34 | — | — | ✓ | — | — | — | Journal générique append-only, pas de deuxième tarif. |
| API-E35 | ✓ | ✓ | — | — | — | — |  |
| API-E36 | ✓ | ✓ | — | — | — | — | Devis logique unique, diagnostic snapshot serveur. |
| API-E37 | ✓ | ✓ | — | — | — | — | Remplacement complet des lignes du brouillon ; remise existante doit rester admissible. |
| API-E38 | ✓ | ✓ | — | — | — | — | Brouillon en vigueur ; fige contenu et échéance. |
| API-E39 | — | — | — | — | ✓ | — | AcceptQuote/RejectQuote ; version soumise courante, avant échéance, propriétaire ; insuffisance stock = succès avec ATTENTE_PIECES. |
| API-E40 | ✓ | ✓ | — | — | — | — | Remplacement atomique D41 ; suspendre travaux concernés, libérer restant. |
| API-E41 | ✓ | — | — | — | — | — |  |
| API-E42 | ✓ | — | — | — | — | — | Aucune modification historique ; durée réserve D44 ouverte. |
| API-E43 | ✓ | — | — | — | — | — | Brouillon uniquement ; sinon créer nouvelle version. Hors diagnostic, plafond sous-total. |
| API-E44 | — | — | ✓ | — | — | — | Projection minimale ; demandes seulement sur dossier affecté. |
| API-E45 | — | — | ✓ | — | — | — | T affecté ; pas de sortie. |
| API-E46 | ✓ | — | — | ✓ | — | — | Données logistiques nécessaires seulement. |
| API-E47 | ✓ | — | — | ✓ | — | — | Données logistiques seulement. |
| API-E48 | ✓ | — | — | ✓ | — | — | Lot complet ou aucun ; résultat insuffisant normal, D44 revalidation. |
| API-E49 | ✓ | — | — | ✓ | — | — | Restant non sorti, motif et état compatibles. |
| API-E50 | ✓ | — | — | ✓ | — | — | Stock et coûts réservés personnel habilité. |
| API-E51 | ✓ | — | — | ✓ | — | — | Référence unique ; stock initial serveur zéro. |
| API-E52 | ✓ | — | — | ✓ | — | — |  |
| API-E53 | ✓ | — | — | ✓ | — | — | Pas de mutation directe stock/CUMP/référence historique. |
| API-E93 | ✓ | — | — | ✓ | — | — | Gérant/gestionnaire stock actifs. CU-23 / FE-11 : uniquement référence sans historique ni dépendance (mouvements, réservations, demandes, lignes de devis, frais ou autres liens), stock physique et réservé nuls. Vérification et suppression atomiques, RESTRICT, aucune cascade ; refus 409 si garde non satisfaite. |
| API-E54 | ✓ | — | — | ✓ | — | — | TX12 ; coûts serveur, quantités, réserve, origine et dossier cohérents. |
| API-E55 | ✓ | — | — | ✓ | — | — | Seuil disponible candidat ; priorité S. |
| API-E56 | — | — | ✓ | — | — | — | T affecté. |
| API-E57 | — | — | ✓ | — | — | — | Version acceptée et affectation unique ; ne démarre pas travaux. |
| API-E58 | — | — | ✓ | — | — | — | T affecté ; PLANIFIEE ; accord/réserve valides. |
| API-E59 | — | — | ✓ | — | — | — | T affecté ; EN_COURS ; trace. |
| API-E60 | — | — | ✓ | — | — | — | T affecté ; SUSPENDUE admissible ; mêmes autorisation et affectation. |
| API-E61 | — | — | ✓ | — | — | — | T affecté ; Non terminale selon DET-06 ; résultat technique séparé. |
| API-E62 | — | — | ✓ | — | — | — | Catalogue requis ouvert ; résultat test ≠ issue dossier. |
| API-E63 | — | — | ✓ | — | — | — | Succès après validation tests requis ; état admissible. |
| API-E64 | ✓ | ✓ | — | — | — | — | D27/D30/D38 : coût et taux calculés/contrôlés, justificatifs, pas de doublon. |
| API-E65 | ✓ | ✓ | — | — | — | — | Lecture GR. |
| API-E66 | ✓ | ✓ | — | — | — | — | D40 ; avant premier début ; distinct de CU42 et CU33. |
| API-E67 | ✓ | ✓ | — | — | — | — | Issue connue, plafond D27, D36 ; zéro admis, aucune entrée montant. |
| API-E68 | ✓ | — | — | — | — | — | D43 avant tout paiement historique et restitution/clôture ; recalcul même situation. |
| API-E69 | ✓ | ✓ | — | — | — | — | Espèces exactes >0, reçu unique ; aucun retry aveugle. |
| API-E70 | ✓ | — | — | — | — | — | Annulation fictive vs remboursement intégral ; dette explicite ; original préservé. |
| API-E71 | ✓ | ✓ | — | — | — | — | Correction distincte rectification ; aucune preuve privée brute. |
| API-E72 | ✓ | ✓ | — | — | — | — | Issue connue, solde nul, tests si succès, libération et clôture atomiques ; geste réel. |
| API-E73 | — | — | — | — | ✓ | — | Compte vérifié, propriétaire seulement. |
| API-E74 | — | — | — | — | ✓ | — | Aucun brouillon ni données de coût/tech privé. |
| API-E75 | — | — | — | — | ✓ | — | Versions effectivement soumises, propriétaire ; historique immuable. |
| API-E76 | ✓ | ✓ | — | — | ✓ | — | G/R ou C propriétaire vérifié ; autres droits fins ouverts et refus par défaut ; soumis uniquement. |
| API-E77 | ✓ | ✓ | — | — | ✓ | — | G/R ou C propriétaire vérifié ; reçu corrigé marqué comme tel. |
| API-E78 | ✓ | — | — | — | — | — | KPI candidats ; périodes/population O12 ouvertes. |
| API-E79 | ✓ | ✓ | — | — | — | — | Droits fins T ouverts ; GR minimum. |
| API-E80 | ✓ | — | — | ✓ | — | — | Historique stock seul. |
| API-E81 | ✓ | — | — | — | — | — | Facultatif, périmètre G ; limites et format CSV facultatif, aucune exportation privée brute. |
| API-E82 | ✓ | ✓ | — | — | — | — | G/R signalent selon matrice ; pas de clôture automatique. |
| API-E83 | ✓ | — | — | — | — | — | Cible logique signalement courant unique à vérifier ; ambiguïté = conflit, pas de sélection BIGINT. |
| API-E84 | ✓ | ✓ | — | — | — | — | G/R avant début, G seul après ; jamais après succès/clôture. |
| API-E85 | ✓ | ✓ | — | — | — | — | CU05 : uniquement fiche sans compte lié, sans historique et sans dépendance ; refus atomique sinon. Aucune cascade. |
| API-E86 | ✓ | ✓ | — | — | — | — | Techniciens actifs ; disponible signifie admissible à affectation, pas disponibilité horaire. |
| API-E87 | ✓ | ✓ | — | — | — | — | Historique personnel autorisé, brouillon courant compris. |
| API-E88 | ✓ | ✓ | — | — | — | — | Version historique ou brouillon, personnel autorisé seulement. |
| API-E89 | — | — | — | — | ✓ | — | Fiche propre uniquement. |
| API-E90 | — | — | — | — | ✓ | — | Appareils propres uniquement. |
| API-E91 | — | — | — | — | ✓ | — | Paiements historiques propres ; invalidation explicite, aucun coût ou preuve interne. |
| API-E92 | — | — | — | — | ✓ | — | Accord propre s’il existe, 404 sinon. |

AUTH ne donne aucun accès métier. C_NV limité à vérification. DOC : autres droits fins refusés par défaut jusqu’à arbitrage. G ne signe jamais pour C.


FE-11 : API-E93 ↔ CU-23 / EF-17 / CA-17 / RG05, RG26 / CT-03 ; tests serveur à spécifier ; aucun nouveau TX numéroté. Vérification et suppression atomiques, concurrence détaillée en 4.8.

## v0.19 — E94 et TR-10
| API | CU / module | D / RG / EF | TX | Tests | Rôle |
|---|---|---|---|---|---|
| API-E94 | CU-21 support, Settings / MF-11 | D44-A/F, RG85, EF-38/39 | locale | T97/T98 | G seul |
E30, E39, E48, E49, E54, E64, E68, E69, E70, E72 : TR-09/10, API-10, TRT20/21, FET-07, garde de rôle inchangée. E94 complète D44 sans nouveau CU ; CU-18 reste validité devis. 94 opérations / 75 chemins. Aucun test.
