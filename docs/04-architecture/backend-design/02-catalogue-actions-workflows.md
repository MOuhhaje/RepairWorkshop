# Catalogue Actions, Workflows et lectures — v0.15
Les 42 CU du [catalogue v0.14](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/03-uml/03-use-case-catalog.md) et les compléments normatifs v0.11 sont conservés. Un nom désigne une opération candidate, pas nécessairement un fichier : regrouper les CRUD simples, séparer commandes sensibles. Un workflow orchestre des actions modulaires via contrats publics ; une Action autonome peut posséder sa transaction ; une Action appelée par un workflow n'ouvre pas une transaction indépendante ni ne commit. Les lectures n'entraînent pas de mutations d'état (expiration calculée, pas de write à la consultation). G = gérant, R = réceptionniste, T = technicien, S = stock, C = client.

| CU | Modules / composant | Action / workflow / query | Garde principale (non exhaustive) | TX existante | DS | EF principales | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CU-01 | Identity | Authenticate / EndSession | Compte actif ; accès métier client vérifié | — | DS-01 | EF-01 | T09,T10 |
| CU-02 | Identity + Reception | RegisterClient | Visiteur ; fiche neuve jamais relier ancienne | TX01 | DS-01 | EF-31 | T60 |
| CU-03 | Identity | VerifyEmail | Client inscrit ; preuve serveur | TX02 | DS-01 | EF-31 | T46,T60 |
| CU-04 | Identity | CreateInternalAccount / SetAccountActivity | G seul ; D39, préserver preuve si email inchangé | TX02-A (activité) | DS-01 complément | EF-03 | T86 |
| CU-05 | Reception | ManageClient | G/R ; pas de rattachement historique | — | DS-02 contexte | EF-04 | T60 |
| CU-06 | Reception | ManageDevice | G/R ; conserver propriété historique | — | DS-02 contexte | EF-05 | T11,T60 |
| CU-07 | Dossiers + Identity + Reception | OpenRepairCase | G/R ; propriétaire actif vérifié, un actif/appareil | TX03 | DS-02 | EF-06 | T11,T60,T80 |
| CU-08 | Dossiers / ReadModels | ListRepairCases / GetRepairCase | G/R tous ; T affecté ; C par CU-34 | lecture | DS-15 | EF-06,EF-08 | T47 |
| CU-09 | Dossiers + Identity | AssignTechnician | G/R ; une seule affectation, T actif | TX04 | DS-02 | EF-07 | T75,T76,T85 |
| CU-10 | Diagnostic | SetDiagnosticTariff | G ; catégorie, montant positif | — | DS-03 contexte | EF-36 | T70 |
| CU-11 | Diagnostic + Dossiers + Identity | AcceptDiagnosticTerms / ReadDiagnosticTerms | C propriétaire vérifié signe ; G/R communiquent seulement | TX05 | DS-03 | EF-32,EF-37 | T61,T70 |
| CU-12 | Diagnostic + Dossiers | StartDiagnostic / CompleteDiagnostic / AppendInvestigation | T affecté actif ; accord préalable ; un diagnostic logique | TX06 | DS-03 | EF-09,EF-15,EF-32 | T74,T85 |
| CU-13 | Quotes + Diagnostic | CreateQuoteDraft | G/R ; diagnostic historique inclus une fois | TX07 | DS-04 | EF-10,EF-32 | T12,T77 |
| CU-14 | Quotes + Settings + Dossiers | SubmitQuote | G/R ; fige contenu et échéance | TX08 | DS-04 | EF-11,EF-15,EF-41 | T44,T89 |
| CU-15 | Quotes + Stock + Dossiers | AcceptQuote | C propriétaire vérifié ; version courante soumise, avant échéance | TX09 | DS-05 | EF-12,EF-15,EF-38,EF-41 | T50,T91 |
| CU-16 | Quotes + Dossiers | RejectQuote | C propriétaire ; décision unique avant échéance selon garde | TX09 | DS-05 | EF-12,EF-15 | T77,T91 |
| CU-17 | Quotes + Stock + Interventions + Dossiers | ReviseQuote | G/R ; nouvelle version et accord, suspendre concerné | TX10 | DS-06 | EF-13,EF-15,EF-39 | T49,T90 |
| CU-18 | Settings | SetQuoteValidity | G ; valeur positive, historique figé | — | DS-04 contexte | EF-41 | T44 |
| CU-19 | Quotes | ApplyQuoteDiscount | G ; brouillon seul, sinon nouvelle version | TX07/TX10 selon cas | DS-04/06 | EF-42 | T45,T89 |
| CU-20 | Stock + Dossiers | RequestParts | T affecté ; besoin, pas sortie | — | DS-07 | EF-19 | T27,T78 |
| CU-21 | Stock + Quotes + Dossiers | ReserveRemainingParts / RetryReservations | G/S ou système ; lot complet, accord valide | TX11 | DS-05/07 | EF-19,EF-38 | T29,T50,T98 |
| CU-22 | Stock + Dossiers | ReleaseReservations | G/S ou système ; restant non sorti, motif | TX12 ou transaction du workflow parent | DS-06/07/12/14 | EF-39 | T49,T57 |
| CU-23 | Stock | ManagePart / DeleteUnusedPart | G/S ; référence unique ; suppression uniquement sans historique ni dépendance et compteurs nuls (FE-11/API-E93) | — ; transaction atomique | DS-07 support | EF-17 | À spécifier (T41 concerne libération de réserve) |
| CU-24 | Stock + Interventions + Dossiers | ReceiveParts / IssueParts / ReturnParts / RecordLoss / AdjustStock | G/S ; gardes par mouvement, coût figé, pas double décrément | TX12 | DS-07 | EF-18,EF-40,EF-46 | T13,T32,T43,T51,T53,T66,T67 |
| CU-25 | Stock / Reporting | ListLowStock | G/S ; seuil, priorité S | lecture | DS-15 | EF-20 | T18 |
| CU-26 | Interventions + Quotes + Stock + Dossiers | PlanIntervention / StartIntervention / SuspendIntervention / ResumeIntervention / CompleteIntervention | T affecté ; pas de réouverture terminale, même T, autorisation | TX13,TX14 | DS-08 | EF-14,EF-15,EF-46 | T69,T78,T79,T92,T97 |
| CU-27 | Interventions + Dossiers | RecordTechnicalTest / DetermineTechnicalOutcome | T affecté ; tests requis validés avant succès | TX15 | DS-08 | EF-15,EF-16 | T08,T99 |
| CU-28 | Finance + Quotes + Stock + Diagnostic | RecordActualExpense | G/R ; dépense réelle justifiée, autorisée, non doublée | — | DS-09 | EF-33 | T55,T62,T63,T71 |
| CU-29 | Finance + Dossiers + Diagnostic + Quotes + Stock + Interventions | FinishWithoutRepair / FinalizeAmount / RectifyAmount | G/R fin avant travaux et finalisation ; G seul rectifie, jamais après paiement historique/restitution | TX16-F,TX16,TX16-R | DS-09 | EF-34,EF-15,EF-35,EF-43 | T72,T73,T80,T81,T87,T88,T93,T94,T95,T96 |
| CU-30 | Finance + Dossiers | RecordCashPayment | G/R ; montant exact positif, espèces réellement reçues | TX17 | DS-10 | EF-21 | T30,T54,T95 |
| CU-31 | Finance | CorrectPayment / RecordFullRefund | G seul ; intégral, motif, dette, invalide_le atomique | TX18 | DS-11 | EF-22,EF-43 | T54,T64,T65 |
| CU-32 | Finance / ReadModels | GetFinancialHistory | G/R lecture ; corrections ≠ rectifications | lecture | DS-11/15 | EF-43 | T64,T65 |
| CU-33 | Dossiers + Finance + Stock + Interventions | ReturnDevice | G/R ; issue connue, solde nul, tests si succès | TX22 | DS-14 | EF-15,EF-23,EF-35,EF-39 | T65,T81,T95,T99 |
| CU-34 | ReadModels | GetClientPortal | C vérifié propriétaire seulement | lecture | DS-15 | EF-24 | T47,T60 |
| CU-35 | Documents | GetPrintableQuote / GetReceipt | Personnel autorisé ou propriétaire ; historique valide/corrigé explicite | lecture | DS-10/15 | EF-28 | T48,T64 |
| CU-36 | Reporting | GetDashboard | G ; KPI cohérents, périodes ouvertes | lecture | DS-15 | EF-25 | T18 |
| CU-37 | Reporting | SearchRepairCases | Personnel autorisé selon périmètre | lecture | DS-15 | EF-26 | T14,T47 |
| CU-38 | Reporting | GetHistory | Personnel autorisé selon données ; S stock nécessaire, droits fins ouverts | lecture | DS-15 | EF-27 | T47 |
| CU-39 | Notifications | NotifyAuthorizedRecipient | Facultatif C ; canal/destinataire autorisés | après commit | support | EF-29 | — |
| CU-40 | Export | ExportAuthorizedData | G ; facultatif C, périmètre autorisé | lecture/job optionnel | support | EF-30 | — |
| CU-41 | Dossiers + Stock | SignalAbandon / DecideAbandon | R signale ; G signale/décide selon politique, pas de clôture | TX20,TX21 | DS-13 | EF-44,EF-39 | T52,T68 |
| CU-42 | Dossiers + Interventions + Stock | CancelRepairCase | G/R avant début, G après ; jamais après succès/clôture | TX19 | DS-12 | EF-15,EF-34,EF-35,EF-39,EF-45 | T57,T58,T59,T69,T82,T83 |

EF-02 transverse et CA du même numéro ; renvois de contribution, pas preuve de couverture exécutée. Les priorités du catalogue restent applicables (CU25/38/41 S, CU39/40 C ; autres M). Pour CU41, la politique autorise G/R à signaler et G seul à décider ; catalogue identifie R signalement seulement. Aucun nouvel acteur.

## Services métier proposés
| Service | Module | Entrées → résultat | Règle |
| --- | --- | --- | --- |
| AccountEligibility | Identity | acteur/compte → verdict | Actif, rôle, vérification client, pas de contournement |
| DeviceOwnership | Reception | appareil/propriétaire → verdict | D25 |
| DossierTransitions | Dossiers | état, fait, contexte → transition ou refus | DET-02 ; trace dans même TX |
| DiagnosticEligibility | Diagnostic | accord, tarif, affectation → verdict | D26/D32/D33 |
| QuoteCalculator | Quotes | snapshot lignes, diagnostic, remise → total | D38-A–D validés |
| QuoteAuthorization | Quotes | version + décision + instant → autorisation | D41, historique dernier accepté distinct |
| ReservationPlanner | Stock | besoins restant, réserve, disponibilité → lot ou insuffisance | D28/D44 |
| StockValuation | Stock | quantité et coût → CUMP et historique | D19/D30/D38 |
| ConsumptionProjection | Stock | sortie, retours, pertes → consommation | D30 |
| InterventionTransitions | Interventions | état, affectation, autorisation → verdict | D35/D42 |
| RequiredTestsEvaluator | Interventions | catalogue requis et résultats → verdict | D44, catalogue ouvert |
| ActualExpenseEligibility | Finance | preuves, coût historique, autorisation → admissibilité | D27/D30/D38 |
| FinalAmountCalculator | Finance | issue, accord historique, frais → dette ou refus | D27/D36/D38 |
| FinancialProjection | Finance | situation, paiements et corrections → solde/état | D29/D43 |
| WorkshopSettingsReader | Settings | singleton → paramètres snapshot | BD10, D44 durée ouverte |
| AuditAppender | Shared | fait validé, acteur, cible, payload → trace | BD03, append-only synchrone |


Services de calcul sans I/O si possible ; dépendances via valeurs/DTO. Services d'éligibilité ne remplacent pas Policies ni les relectures sous verrou. Aucune implémentation.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

StockValuation applique D38-C ; QuoteCalculator la remise fixe hors diagnostic ; ActualExpenseEligibility et FinalAmountCalculator appliquent les frais nets, l'arrondi par poste et le plafond historique, sans troncature automatique. RectifyAmount utilise les mêmes règles et conserve la base avant/après.

FE-11 : Action DeleteUnusedPart candidate, Policy G/S, vérification atomique et RESTRICT ; aucun nouveau TX numéroté. [Contrat](../api-design/01-endpoints.md). Aucun code.
