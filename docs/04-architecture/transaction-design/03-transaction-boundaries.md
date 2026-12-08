# 25 TX — TR-06
| TX | Workflow | Modules | Écritures/gardes BK | Verrous selon ordre global |
| --- | --- | --- | --- | --- |
| TX01 | RegisterClient | Identity, Reception | compte + fiche neuve ; pas de lien historique | email unique/compte |
| TX02 | VerifyEmail | Identity | preuve valide, mise à jour vérification | compte puis jeton |
| TX02-A | SetAccountActivity | Identity | G seul, changement + trace | garde admin puis comptes/génération |
| TX03 | OpenRepairCase | Dossiers, Reception, Identity | dossier unique actif + statut initial | acteur/propriétaire, appareil, dossier |
| TX04 | AssignTechnician | Dossiers, Identity | unique, immuable ; acteur et T actifs | acteur/T, dossier, affectation |
| TX05 | AcceptDiagnosticTerms | Diagnostic, Dossiers, Identity | preuve numérique et snapshot tarif | acteur C, tarif, dossier, accord |
| TX06 | Start/CompleteDiagnostic, AppendInvestigation | Diagnostic, Dossiers, Audit | diagnostic unique ; journal D32 sans écraser | acteur T, dossier, diagnostic |
| TX07 | CreateQuoteDraft / ApplyQuoteDiscount | Quotes, Diagnostic | devis logique + version initiale + lignes | acteur, dossier, devis/versions |
| TX08 | SubmitQuote | Quotes, Settings, Dossiers | figer contenu et échéance ; état et trace | acteur, paramètres, dossier, version |
| TX09 | AcceptQuote / RejectQuote | Quotes, Stock, Dossiers | décision unique + résultat ; insuffisance normale conserve accord, aucune nouvelle réserve partielle | acteur C, paramètres, dossier/version, pièces/réserves |
| TX10 | ReviseQuote | Quotes, Stock, Interventions, Dossiers | ancienne version remplacée, nouvelle créée, suspendre concerné, libérer restant | acteur, dossier/version, interventions, pièces/réserves |
| TX11 | ReserveRemainingParts / RetryReservations | Stock, Quotes, Dossiers, Settings | toutes références ou aucune nouvelle réserve | acteur si humain, paramètres, dossier/version, pièces/réserves |
| TX12 | RecordStockMovement / ReleaseReservations | Stock, Interventions, Dossiers | mouvement + compteurs + historique ; libération peut faire partie TX parent | acteur si humain, dossier si lié, intervention, pièce, réserve/origine |
| TX13 | PlanIntervention | Interventions, Quotes, Dossiers | plan avant sortie ; pas début effectif | acteur T, dossier/version, intervention |
| TX14 | StartIntervention / ResumeIntervention | Interventions, Dossiers, Quotes, Stock | recontrôle accord, validité, affectation, début vs annulation | acteur T, dossier/version, intervention, pièces/réserves |
| TX15 | RecordTechnicalTest / DetermineTechnicalOutcome | Interventions, Dossiers | résultats et issue ; catalogue requis non fixé | acteur T, dossier/intervention/tests |
| TX16-F | FinishWithoutRepair | Dossiers, Diagnostic, Quotes, Interventions, Stock | fin explicite avant début ; pas de paiement/fermeture implicite | acteur, dossier, interventions, pièces/réserves |
| TX16 | FinalizeAmount | Finance, Dossiers, Diagnostic, Quotes, Stock | situation unique même zéro ; issue connue, plafond, frais | acteur, dossier, sources/frais, situation |
| TX16-R | RectifyAmount | Finance, Dossiers | G seul, aucun paiement historique ni restitution ; journal + même situation | acteur G, dossier, sources/frais, situation/paiements |
| TX17 | RecordCashPayment | Finance, Dossiers | solde exact >0 et unique paiement valide | acteur, dossier, situation/paiements |
| TX18 | CorrectPayment / RecordFullRefund | Finance | correction intégrale + invalide_le ; dette dérivée | acteur G, dossier, situation/paiement/correction |
| TX19 | CancelRepairCase | Dossiers, Interventions, Stock | relecture premier début et acteur ; préserver résultat ; libérer restant inutile | acteur, dossier/intervention, pièces/réserves |
| TX20 | SignalAbandon | Dossiers | signalement et trace | acteur, dossier/signalement |
| TX21 | DecideAbandon | Dossiers, Stock | G seul ; pas de clôture automatique | acteur G, dossier/signalement, pièces/réserves |
| TX22 | ReturnDevice | Dossiers, Finance, Stock, Interventions | restitution + clôture atomiques, solde nul et issue connue | acteur, dossier/interventions, pièces/réserves, situation/paiements |
TX09 prévalide toutes références avant écriture réserve ; insuffisance normale commit décision/preuve/ATTENTE_PIECES ; panne rollback entier. TX12 dans TX10/16-F/19/21/22 sans commit indépendant. E94 réglage, E93 suppression, frais réels, comptes internes et CRUD ont TX locales si nécessaire, pas de nouveau TX numéroté. E94 verrou singleton et trace du changement. Aucun geste humain dans transaction.
