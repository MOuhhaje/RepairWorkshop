# Associations — v0.11

La multiplicité à gauche indique combien d’instances A sont liées à une instance B, et inversement. Exemple Client (1) — Appareil (0..*) : chaque appareil possède un seul client ; un client peut n’avoir aucun ou plusieurs appareils. Composition : losange plein au tout A. Ne pas déduire de suppression en cascade.

| ID | A | M(A) | Relation | M(B) | B | Type |
| --- | --- | --- | --- | --- | --- | --- |
| AS-01 | Utilisateur | 0..1 | compte / fiche | 0..1 | Client | Association |
| AS-02 | Client | 1 | possède | 0..* | Appareil | Association |
| AS-03 | CategorieAppareil | 1 | classe | 0..* | Appareil | Association |
| AS-04 | Appareil | 1 | historique | 0..* | DossierReparation | Association |
| AS-05 | Utilisateur | 1 | réceptionné par | 0..* | DossierReparation | Association |
| AS-06 | DossierReparation | 1 | affectation unique | 0..1 | AffectationTechnicien | Composition |
| AS-07 | Utilisateur | 1 | technicien | 0..* | AffectationTechnicien | Association |
| AS-08 | Utilisateur | 1 | auteur | 0..* | AffectationTechnicien | Association |
| AS-09 | DossierReparation | 1 | journal | 1..* | HistoriqueStatut | Composition |
| AS-10 | Utilisateur | 0..1 | initiateur | 0..* | HistoriqueStatut | Association |
| AS-11 | DossierReparation | 1 | annulation | 0..1 | Annulation | Composition |
| AS-12 | Utilisateur | 1 | auteur | 0..* | Annulation | Association |
| AS-13 | DossierReparation | 1 | signalements / décisions | 0..* | Abandon | Composition |
| AS-14 | Utilisateur | 1 | signalé par | 0..* | Abandon | Association |
| AS-15 | Utilisateur | 0..1 | décidé par | 0..* | Abandon | Association |
| AS-16 | DossierReparation | 1 | restitution | 0..1 | Restitution | Composition |
| AS-17 | Utilisateur | 1 | remis par | 0..* | Restitution | Association |
| AS-18 | CategorieAppareil | 1 | tarif courant | 0..1 | TarifDiagnostic | Association |
| AS-19 | Utilisateur | 1 | dernière modification | 0..* | TarifDiagnostic | Association |
| AS-20 | DossierReparation | 1 | preuve acceptée | 0..1 | AccordDiagnostic | Composition |
| AS-21 | Utilisateur | 1 | client signataire | 0..* | AccordDiagnostic | Association |
| AS-22 | DossierReparation | 1 | diagnostic | 0..1 | Diagnostic | Composition |
| AS-23 | AccordDiagnostic | 1 | autorise | 0..1 | Diagnostic | Association |
| AS-24 | Utilisateur | 1 | technicien responsable | 0..* | Diagnostic | Association |
| AS-25 | DossierReparation | 1 | devis logique | 0..1 | Devis | Composition |
| AS-26 | Devis | 1 | versions | 1..* | VersionDevis | Composition |
| AS-27 | Devis | 0..1 | en vigueur | 1 | VersionDevis | Association |
| AS-28 | Utilisateur | 1 | créateur | 0..* | VersionDevis | Association |
| AS-29 | Utilisateur | 0..1 | gérant remise | 0..* | VersionDevis | Association |
| AS-30 | VersionDevis | 1 | lignes | 0..* | LigneDevis | Composition |
| AS-31 | Piece | 0..1 | référence si pièce | 0..* | LigneDevis | Association |
| AS-32 | VersionDevis | 1 | décision | 0..1 | DecisionDevis | Composition |
| AS-33 | Utilisateur | 1 | client décideur | 0..* | DecisionDevis | Association |
| AS-34 | DossierReparation | 1 | travaux | 0..* | Intervention | Composition |
| AS-35 | VersionDevis | 1 | autorisation historique | 0..* | Intervention | Association |
| AS-36 | AffectationTechnicien | 1 | affectation responsable | 0..* | Intervention | Association |
| AS-37 | Intervention | 1 | tests | 0..* | TestTechnique | Composition |
| AS-38 | Utilisateur | 1 | réalisé par | 0..* | TestTechnique | Association |
| AS-39 | DossierReparation | 1 | besoins | 0..* | DemandePiece | Composition |
| AS-40 | Piece | 1 | référence demandée | 0..* | DemandePiece | Association |
| AS-41 | Utilisateur | 1 | demandeur | 0..* | DemandePiece | Association |
| AS-42 | VersionDevis | 1 | version autorisante | 0..* | ReservationStock | Association |
| AS-43 | DossierReparation | 1 | réservations | 0..* | ReservationStock | Association |
| AS-44 | Piece | 1 | référence réservée | 0..* | ReservationStock | Association |
| AS-45 | ReservationStock | 1 | journal | 1..* | EvenementReservation | Composition |
| AS-46 | Utilisateur | 0..1 | initiateur | 0..* | EvenementReservation | Association |
| AS-47 | Piece | 1 | mouvements | 0..* | MouvementStock | Association |
| AS-48 | Utilisateur | 1 | responsable | 0..* | MouvementStock | Association |
| AS-49 | ReservationStock | 0..1 | sorties liées | 0..* | MouvementStock | Association |
| AS-50 | Intervention | 0..1 | sortie pour travaux | 0..* | MouvementStock | Association |
| AS-51 | DossierReparation | 0..1 | dossier concerné | 0..* | MouvementStock | Association |
| AS-52 | MouvementStock | 0..1 | sortie origine / retours et pertes | 0..* | MouvementStock | Association |
| AS-53 | DossierReparation | 1 | frais hors diagnostic | 0..* | FraisReel | Composition |
| AS-54 | VersionDevis | 1 | autorisation historique | 0..* | FraisReel | Association |
| AS-55 | MouvementStock | 0..1 | sortie justificative | 0..* | FraisReel | Association |
| AS-56 | Utilisateur | 1 | saisi par | 0..* | FraisReel | Association |
| AS-57 | DossierReparation | 1 | situation finalisée | 0..1 | SituationFinanciere | Composition |
| AS-58 | VersionDevis | 0..1 | base de finalisation | 0..1 | SituationFinanciere | Association |
| AS-59 | SituationFinanciere | 1 | encaissements | 0..* | Paiement | Composition |
| AS-60 | Utilisateur | 1 | encaissé par | 0..* | Paiement | Association |
| AS-61 | Paiement | 1 | correction | 0..1 | CorrectionPaiement | Composition |
| AS-62 | Utilisateur | 1 | gérant auteur | 0..* | CorrectionPaiement | Association |
| AS-63 | SituationFinanciere | 1 | journal des rectifications | 0..* | RectificationMontant | Composition |
| AS-64 | Utilisateur | 1 | gérant auteur | 0..* | RectificationMontant | Association |

Dépendance non associative : VersionDevis → ParametresAtelier (lecture de la durée au moment de soumission ; pas de lien historique nécessaire car échéance figée). Les liens à Utilisateur représentent des rôles d’association ; le rôle autorisé est vérifié au moment de l’événement.

D33 : affectation non remplaçable ; D36 : situation absente jusqu'à finalisation réussie, puis unique. Les 62 liens sont conservés. D35 : toutes interventions d'un dossier partagent cette affectation.

64 associations dont 20 compositions. Les deux nouveaux liens sont des choix de modélisation pour la preuve D43, pas des contraintes SQL fixées.
