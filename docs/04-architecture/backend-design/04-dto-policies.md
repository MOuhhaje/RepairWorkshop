# DTO, validation et Policies — v0.15
Sources : [permissions](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/02-requirements/08-business-policies.md), [CU](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/03-uml/03-use-case-catalog.md). DTO de commande immuable, données normalisées ; Form Request valide la forme, Policy vérifie droit et périmètre, workflow relit les gardes sous transaction. Les DTO ne transportent pas des modèles complets et ne sont pas les contrats JSON publics définis en v0.16 (voir [API REST](../api-design/README.md)). L'acteur, la date serveur, le rôle et l'identifiant interne sont résolus côté serveur. Pas de mass assignment de rôle, propriétaire, état, coût, dette, montant final, date de preuve, champs générés. Les DTO internes distinguent les faits vérifiés des entrées déclarées.
| DTO candidat | Données métier (indicatives) | Résolution serveur / contrôle |
| --- | --- | --- |
| ActorContext | acteur interne, origine, opération | Actif et droits au moment de commande ; système explicite, pas usurpation G |
| OpenRepairCaseData | appareil public, motif | propriétaire vérifié, appareil, référence serveur |
| AssignTechnicianData | dossier public, technicien public | acteur G/R, affectation inexistante, T actif |
| DiagnosticConsentData | dossier public, référence conditions/tarif présenté | valeur présentée recontrôlée, signataire réel, UTC |
| InvestigationData | diagnostic public, constats, conclusion facultative | technicien unique, journal type/cible contrôlés |
| QuoteDraftData | dossier public, lignes et prix proposés | tarif snapshot, remise uniquement par G |
| QuoteDecisionData | version publique, choix | propriétaire, contenu figé, échéance serveur |
| DiscountData | version, montant fixe MAD hors diagnostic (D38-D) | G seul, calcul serveur, nouvelle version si soumise |
| PartRequestData | dossier, pièce, quantité | affectation et garde état |
| ReservationRequest | dossier/version | besoins restants calculés, pas quantités autoritaires du client |
| StockMovementData | type, pièce, quantité, références, coût entrée si applicable, motif | sortie coût CUMP serveur, origine retour/perte, acteur |
| InterventionCommandData | dossier, version/intervention, observations | technicien, état, accord et réserve recontrôlés |
| TechnicalTestData | intervention, libellé, résultat, observations | catalogue requis et acteur, pas succès client |
| ActualExpenseData | dossier, autorisation, nature, preuve, quantité nette ou minutes effectives et référence du taux autorisé | montant exact calculé/vérifié, coûts historiques |
| FinalizeAmountData | dossier | issue et montant calculés serveur ; pas de montant libre |
| RectifyAmountData | situation/dossier, motif, preuves, nouvelle base proposée | G, absence paiement historique, recalcul, même situation |
| CashPaymentData | situation, montant réellement reçu, confirmation geste | solde exact serveur, date/auteur/reçu serveur |
| PaymentCorrectionData | paiement, type, motif, décision dette, preuve du geste si réel | montant original intégral, G et unicité |
| FinishWithoutRepairData | dossier, motif | G/R avant début ; issue conservée |
| CancelRepairCaseData | dossier, motif | D24 ; début réel recontrôlé |
| ReturnDeviceData | dossier, confirmation remise | issue/solde/tests, auteur et date |
| FilterData | recherche, statut, technicien, pagination candidate | query autorisée avant filtres, limite à préciser |


## Catalogue des Policies (noms et méthodes candidats)
| Policy / Gate | Méthodes principales | Acteurs et périmètre |
| --- | --- | --- |
| UtilisateurPolicy | createInternal, setActivity | G uniquement ; pas de bypass global |
| ClientPolicy / AppareilPolicy | view, create, update | G/R dans périmètre ; C données propres via portail ; transfert non décidé |
| DossierPolicy | view, create, assign, finishWithoutRepair, cancel, signalAbandon, decideAbandon, returnDevice | G/R create/assign/fin avant début/restitution ; T lecture affectée ; G seul annulation après début/décision abandon |
| DiagnosticPolicy | communicateTerms, acceptTerms, record, appendInvestigation | G/R communiquent, C propriétaire vérifié accepte, T affecté réalise |
| TarifDiagnosticPolicy / ParametresAtelierPolicy | update | G seul ; durée réserve détails ouverts |
| VersionDevisPolicy | draft, submit, revise, decide, discount | G/R établissement ; C propriétaire décide ; G remise |
| PiecePolicy / StockPolicy | manage, reserve, release, recordMovement, viewLowStock | G/S ; système pour opérations automatiques explicitement prévues ; pas accès finance privé |
| DemandePiecePolicy | create | T affecté |
| InterventionPolicy | plan, start, suspend, resume, complete, recordTest | T affecté ; changements automatiques via workflow autorisé |
| FinancePolicy | recordExpense, finalize, rectify, recordCash, correctPayment, viewHistory | G/R frais, finaliser, encaisser, lecture ; G seul rectifier/corriger/rembourser |
| PortalPolicy / DocumentsPolicy | viewOwn, viewQuote, viewReceipt | C vérifié propriétaire ; personnel selon droits de lecture à préciser |
| ReportingGate / ExportGate | dashboard, search, history, export | G global/export ; personnel limité par périmètre ; C portail seulement |
| JournalTechniquePolicy | viewAuthorized | Droits fins ouverts ; aucune API générique d’écriture/suppression |

Une Policy n'est pas une transaction. Éviter Gate::before qui accorderait tous les droits au gérant (ne peut signer à la place du client). Vérification d'état active et ressources y compris requêtes asynchrones ; refus par défaut ; actor system non humain explicitement borné aux opérations prévues. Codes d'erreur métier stables et exceptions typées ; contrat HTTP validé en v0.16 ; preuves et sécurité résiduelles 4.7–4.8. Référence : https://laravel.com/docs/13.x/authorization.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

API-01–12 : [contrats OpenAPI](../api-design/openapi.yaml) et [matrice permissions](../api-design/04-traceabilite.md) ; aucune mutation des permissions métier.
