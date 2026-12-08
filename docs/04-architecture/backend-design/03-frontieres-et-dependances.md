# Frontières et dépendances — v0.15
Source : [matrice DS v0.14](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/03-uml/sequence-diagrams/01-traceability-matrix.md) : TX01–22 et TX02-A/TX16-F/TX16-R (compléments). Aucun nouvel identifiant TX, ces frontières restent logiques et leur découpage technique 4.8.
| TX | Propriétaire (workflow/action candidat) | Modules participants | Écritures / gardes essentielles |
| --- | --- | --- | --- |
| TX01 | RegisterClient | Identity, Reception | compte + fiche neuve ; pas de lien historique |
| TX02 | VerifyEmail | Identity | preuve valide, mise à jour vérification |
| TX02-A | SetAccountActivity | Identity | G seul, changement + trace |
| TX03 | OpenRepairCase | Dossiers, Reception, Identity | dossier unique actif + statut initial |
| TX04 | AssignTechnician | Dossiers, Identity | unique, immuable ; acteur et T actifs |
| TX05 | AcceptDiagnosticTerms | Diagnostic, Dossiers, Identity | preuve numérique et snapshot tarif |
| TX06 | Start/CompleteDiagnostic, AppendInvestigation | Diagnostic, Dossiers, Audit | diagnostic unique ; journal D32 sans écraser |
| TX07 | CreateQuoteDraft / ApplyQuoteDiscount | Quotes, Diagnostic | devis logique + version initiale + lignes |
| TX08 | SubmitQuote | Quotes, Settings, Dossiers | figer contenu et échéance ; état et trace |
| TX09 | AcceptQuote / RejectQuote | Quotes, Stock, Dossiers | décision unique + résultat ; insuffisance normale conserve accord, aucune nouvelle réserve partielle |
| TX10 | ReviseQuote | Quotes, Stock, Interventions, Dossiers | ancienne version remplacée, nouvelle créée, suspendre concerné, libérer restant |
| TX11 | ReserveRemainingParts / RetryReservations | Stock, Quotes, Dossiers, Settings | toutes références ou aucune nouvelle réserve |
| TX12 | RecordStockMovement / ReleaseReservations | Stock, Interventions, Dossiers | mouvement + compteurs + historique ; libération peut faire partie TX parent |
| TX13 | PlanIntervention | Interventions, Quotes, Dossiers | plan avant sortie ; pas début effectif |
| TX14 | StartIntervention / ResumeIntervention | Interventions, Dossiers, Quotes, Stock | recontrôle accord, validité, affectation, début vs annulation |
| TX15 | RecordTechnicalTest / DetermineTechnicalOutcome | Interventions, Dossiers | résultats et issue ; catalogue requis non fixé |
| TX16-F | FinishWithoutRepair | Dossiers, Diagnostic, Quotes, Interventions, Stock | fin explicite avant début ; pas de paiement/fermeture implicite |
| TX16 | FinalizeAmount | Finance, Dossiers, Diagnostic, Quotes, Stock | situation unique même zéro ; issue connue, plafond, frais |
| TX16-R | RectifyAmount | Finance, Dossiers | G seul, aucun paiement historique ni restitution ; journal + même situation |
| TX17 | RecordCashPayment | Finance, Dossiers | solde exact >0 et unique paiement valide |
| TX18 | CorrectPayment / RecordFullRefund | Finance | correction intégrale + invalide_le ; dette dérivée |
| TX19 | CancelRepairCase | Dossiers, Interventions, Stock | relecture premier début et acteur ; préserver résultat ; libérer restant inutile |
| TX20 | SignalAbandon | Dossiers | signalement et trace |
| TX21 | DecideAbandon | Dossiers, Stock | G seul ; pas de clôture automatique |
| TX22 | ReturnDevice | Dossiers, Finance, Stock, Interventions | restitution + clôture atomiques, solde nul et issue connue |

Une seule unité de travail MySQL pour chaque mutation atomique. Pas de verrou pendant interaction humaine ; confirmation réelle des gestes avant enregistrement ; aucun retry aveugle d'espèces ou sortie réelle. Une insuffisance stock attendue est un résultat métier et non une erreur technique. TX09 : accord et résultat initial cohérents ; TX11 réessai de lot ; choix savepoint, ordre des verrous, isolation, reprises, outbox, idempotence, timeouts à valider 4.8. Le système peut confirmer uniquement après commit ; relecture gardes dans transaction (compte actif, rôle, appartenance, version, paiement historique, etc.). Aucun événement asynchrone ne réalise les écritures obligatoires de la transaction. Rejet/rollback laisse les données antérieures cohérentes. D43 : verrouiller le même parent stable pour rectification/encaissement/restitution (ordre exact ouvert).

## Contrats de modules
| Module | Contrats publics candidats (commandes et lectures) | Interdiction |
| --- | --- | --- |
| Identity | AccountStatusReader, ClientAccountRegistrar, AccountActivityWriter | Pas de rôle fourni par DTO public |
| Reception | DeviceOwnershipReader, ClientProfileWriter | Pas de changement de propriétaire implicite |
| Dossiers | CaseContextReader, CaseTransitionWriter, AssignmentReader | Pas de transition générique non gardée |
| Diagnostic | DiagnosticSnapshotReader, DiagnosticWriter | Pas de double tarif ni modification preuve |
| Quotes | QuoteAuthorizationReader, AcceptedQuoteReader, QuoteVersionWriter | Pas de modification contenu soumis |
| Stock | StockAvailabilityReader, ReservationWriter, StockMovementWriter, ConsumptionReader | Pas d’écriture directe des compteurs ailleurs |
| Interventions | InterventionContextReader, InterventionWriter, TestOutcomeReader | Pas de réouverture terminale |
| Finance | FinancialStatusReader, ExpenseWriter, FinancialWriter | Pas de rectification post-paiement, pas de dette arbitraire |
| Settings | WorkshopSettingsReader, SettingsWriter | Pas de modification historique |

Les contrats sont des frontières conceptuelles : interface PHP seulement lorsqu'un découplage réel le justifie. Les modèles et leurs relations peuvent référencer les modèles d'autres modules pour lecture, sans autoriser les mutations inter-modules ni dépendance des règles à des workflows. Les workflows injectent des contrats et ne sont jamais appelés par les modules. ReadModels/Reporting/Documents interrogent les projections autorisées ; Export facultatif ; notifications en aval. Shared contient types de valeur, horloge, erreurs, audit, sans dépendance vers les features métier ; l'implémentation de l'audit et son accès ORM peut être un adaptateur de composition, pas un contrat de domaine qui connaît les classes cibles. Les dépendances de données (FK) peuvent être bidirectionnelles ; le graphe des appels métier doit rester acyclique. Aucun appel HTTP interne.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

## Consolidation v0.19 — TR-01–16 / D44-A–F
[Conception transactionnelle](../transaction-design/README.md) : 25 TX préservées, READ COMMITTED/verrous explicites, clés d'intention, outbox, rapprochement et révocation par génération. 48h par défaut, lot UTC, expiration/libération et relance chaque minute. Seuls compléments API : E30/E39/E48/E49/E54/E64/E68/E69/E70/E72 avec Idempotency-Key et E94. Paramètres candidats et autres arbitrages ouverts. Aucun code/test.
