# Traçabilité du modèle de classes — v0.11

Correspondances de conception, pas preuve de couverture d’implémentation. Les services/lectures sont des responsabilités proposées, pas des classes persistantes imposées. Voir la [matrice EF ↔ CU](https://github.com/MOuhhaje/RepairWorkshop/blob/b3bf5034a01d84dabeb8c5d3d1f6db1e6a7f8dde/docs/03-uml/04-traceability-matrix.md) et la [matrice des activités](https://github.com/MOuhhaje/RepairWorkshop/blob/b3bf5034a01d84dabeb8c5d3d1f6db1e6a7f8dde/docs/03-uml/activity-diagrams/01-traceability-matrix.md). EF-02 transversal.

## CU → objets et responsabilités

| CU | Classes métier concernées | Responsabilité / lecture | DA associé |
| --- | --- | --- | --- |
| CU-01 | Utilisateur | ServiceAuthentification | — |
| CU-02 | Utilisateur, Client | ServiceInscription | DA-01 |
| CU-03 | Utilisateur | ServiceVerificationEmail | DA-01 |
| CU-04 | Utilisateur | ServiceAdministration | — |
| CU-05 | Client | ServiceReception | DA-02 |
| CU-06 | Appareil, CategorieAppareil, Client | ServiceReception | DA-02 |
| CU-07 | DossierReparation, Appareil, Client, Utilisateur, HistoriqueStatut | ServiceReception | DA-02 |
| CU-08 | DossierReparation, AffectationTechnicien | LectureDossiers | DA-02 (contexte) |
| CU-09 | AffectationTechnicien, Utilisateur, DossierReparation | ServiceReception | DA-02 |
| CU-10 | TarifDiagnostic, CategorieAppareil | ServiceDiagnostic | DA-03 |
| CU-11 | AccordDiagnostic, TarifDiagnostic, Utilisateur, DossierReparation | ServiceDiagnostic | DA-03 |
| CU-12 | Diagnostic, AccordDiagnostic, DossierReparation | ServiceDiagnostic | DA-03 |
| CU-13 | Devis, VersionDevis, LigneDevis, Diagnostic | ServiceDevis | DA-04 |
| CU-14 | VersionDevis, ParametresAtelier | ServiceDevis | DA-04/05 |
| CU-15 | VersionDevis, DecisionDevis, ReservationStock, DossierReparation | ServiceDevis / ServiceStock | DA-04/05/06 |
| CU-16 | DecisionDevis, VersionDevis | ServiceDevis | DA-04/05 |
| CU-17 | Devis, VersionDevis, DecisionDevis, Intervention, ReservationStock | ServiceDevis / ServiceStock | DA-05 |
| CU-18 | ParametresAtelier | ServiceDevis | DA-04/05 |
| CU-19 | VersionDevis, Utilisateur | ServiceDevis | DA-04/05 |
| CU-20 | DemandePiece, Piece, DossierReparation | ServiceStock | DA-06 |
| CU-21 | ReservationStock, EvenementReservation, Piece, VersionDevis | ServiceStock | DA-06 |
| CU-22 | ReservationStock, EvenementReservation | ServiceStock | DA-05/06/10 |
| CU-23 | Piece | ServiceStock | DA-06 (référence) |
| CU-24 | MouvementStock, Piece, ReservationStock, Intervention | ServiceStock | DA-06 |
| CU-25 | Piece | LectureAlertes | — |
| CU-26 | Intervention, VersionDevis, AffectationTechnicien, MouvementStock, DossierReparation | ServiceIntervention | DA-07 |
| CU-27 | TestTechnique, Intervention, DossierReparation | ServiceIntervention | DA-07 |
| CU-28 | FraisReel, Diagnostic, MouvementStock, VersionDevis | ServiceFinance | DA-08 |
| CU-29 | SituationFinanciere, Diagnostic, FraisReel, VersionDevis, DossierReparation, RectificationMontant | ServiceFinance | DA-08 |
| CU-30 | Paiement, SituationFinanciere | ServiceFinance | DA-08 |
| CU-31 | CorrectionPaiement, Paiement, SituationFinanciere | ServiceFinance | DA-09 |
| CU-32 | CorrectionPaiement, Paiement, SituationFinanciere, RectificationMontant | LectureFinance | DA-09 |
| CU-33 | Restitution, DossierReparation, SituationFinanciere, TestTechnique, ReservationStock | ServiceCloture | DA-10 |
| CU-34 | Client, Appareil, DossierReparation, Devis, SituationFinanciere | LectureEspaceClient | — |
| CU-35 | VersionDevis, LigneDevis, Paiement, CorrectionPaiement | ServiceDocuments (projection) | DA-08 (reçu) |
| CU-36 | DossierReparation, SituationFinanciere, Paiement, CorrectionPaiement | LectureKPI | — |
| CU-37 | DossierReparation, AffectationTechnicien, Appareil | LectureDossiers / filtres URL | — |
| CU-38 | HistoriqueStatut, MouvementStock, EvenementReservation | LectureHistorique | — |
| CU-39 | Utilisateur, DossierReparation, VersionDevis, Restitution | ServiceNotifications facultatif | — |
| CU-40 | DossierReparation, Client, Piece, SituationFinanciere | ServiceExport (projection) | — |
| CU-41 | Abandon, DossierReparation, ReservationStock | ServiceCloture | DA-10 |
| CU-42 | Annulation, DossierReparation, Intervention, ReservationStock, SituationFinanciere | ServiceCloture | DA-10 |

## Décisions D01–D45 → modèle

| Décision | Classes ou contrainte |
| --- | --- |
| D01 | CategorieAppareil, Appareil |
| D02 | Utilisateur.Role (quatre rôles internes) |
| D03 | VersionDevis, DecisionDevis, Intervention |
| D04 | Piece, MouvementStock |
| D05 | Utilisateur, Client ; LectureEspaceClient |
| D06 | SituationFinanciere, Paiement |
| D07 | AccordDiagnostic, Diagnostic |
| D08 | FraisReel, SituationFinanciere |
| D09 | Devis, VersionDevis, DecisionDevis |
| D10 | AffectationTechnicien |
| D11 | MouvementStock, ReservationStock |
| D12 | Utilisateur, Client ; ServiceInscription |
| D13 | Paiement ; ServiceFinance |
| D14 | Contrainte d’architecture API Laravel ; hors classes métier |
| D15 | TarifDiagnostic, AccordDiagnostic, Diagnostic, VersionDevis |
| D16 | FraisReel, SituationFinanciere, VersionDevis |
| D17 | Restitution, SituationFinanciere |
| D18 | Paiement, CorrectionPaiement, Utilisateur |
| D19 | Piece, ReservationStock, MouvementStock |
| D20 | Utilisateur — Client (liaison optionnelle, jamais historique) |
| D21 | Devis, VersionDevis, DecisionDevis, ParametresAtelier |
| D22 | MontantMAD, VersionDevis, Paiement ; projection document |
| D23 | Role, Utilisateur ; politique d’autorisation |
| D24 | Annulation, Intervention, DossierReparation |
| D25 | Utilisateur, Client, Appareil, DossierReparation |
| D26 | AccordDiagnostic, Utilisateur |
| D27 | Devis, DecisionDevis, FraisReel, SituationFinanciere |
| D28 | ReservationStock, EvenementReservation, Piece |
| D29 | CorrectionPaiement, SituationFinanciere, Paiement, Restitution |
| D30 | MouvementStock (consommation dérivée), FraisReel |
| D31 | Abandon, Restitution, Utilisateur |
| D32 | Diagnostic, AccordDiagnostic ; CI-04 |
| D33 | AffectationTechnicien, Utilisateur ; CI-02 |
| D34 | Devis, VersionDevis, DecisionDevis ; CI-05/06 |
| D35 | Intervention, AffectationTechnicien, VersionDevis, MouvementStock ; CI-09 |
| D36 | SituationFinanciere, DossierReparation ; CI-11/15 |
| D37 | ResultatTechnique, Annulation, HistoriqueStatut ; CI-13 |
| D38 | MontantMAD, Decimal, Piece, VersionDevis, FraisReel ; CI-05/08/10, arbitrage différé |
| D39 | Utilisateur ; CI-01/16 |
| D40 | DossierReparation, HistoriqueStatut ; CI-03 |
| D41 | VersionDevis, DecisionDevis, ReservationStock ; CI-06 |
| D42 | Intervention, TestTechnique ; CI-09 |
| D43 | SituationFinanciere, RectificationMontant, Paiement ; CI-10/11/15 |
| D44 | ReservationStock, ParametresAtelier, TestTechnique ; CI-07/09 |
| D45 | Tous domaines ; arbitrages ouverts |

## DA → vue

| DA | Vues |
| --- | --- |
| DA-01 | DCL-01 |
| DA-02 | DCL-01 |
| DA-03 | DCL-02 |
| DA-04 | DCL-03, DCL-05 |
| DA-05 | DCL-03, DCL-04, DCL-05 |
| DA-06 | DCL-05 |
| DA-07 | DCL-04, DCL-05 |
| DA-08 | DCL-06 |
| DA-09 | DCL-06 |
| DA-10 | DCL-07, DCL-05, DCL-06 |

Les contrôles CI-01–CI-16 détaillent les règles principales ; les contraintes académiques et ENF restent dans le référentiel.

## Tests complémentaires

| Décision | CU | DA | EF | Tests |
|---|---|---|---|---|
| D32 | CU-12 | DA-03 | EF-09, EF-32 | T74 |
| D33 | CU-09, CU-26 | DA-02, DA-07 | EF-07, EF-08, EF-14 | T75–76, T85 |
| D34 | CU-13, CU-15–17 | DA-04–05 | EF-10, EF-12–13 | T77 |
| D35 | CU-24, CU-26 | DA-06–07 | EF-14, EF-18 | T78–79 |
| D36 | CU-29–30, CU-33 | DA-08, DA-10 | EF-34, EF-21, EF-35 | T80–81 |
| D37 | CU-42, CU-33, CU-36 | DA-10 | EF-45, EF-15, EF-25 | T82–83 |
| D38 | CU-19, CU-24, CU-28 | DA-04, DA-06, DA-08 | EF-40, EF-42, EF-33 | T84 |

## Tests D39–D45

| Décision | CU | Tests |
|---|---|---|
| D39 | CU-03, CU-04 | T86 |
| D40 | CU-12, CU-16, CU-29, CU-33, CU-42 | T87–88 |
| D41 | CU-14–19 | T89–91 |
| D42 | CU-26, CU-27 | T92 |
| D43 | CU-29, CU-30, CU-32, CU-33 | T93–96 |
| D44 | CU-21, CU-22, CU-24, CU-26, CU-27 | T97–99 |
| D45 | CU-19, CU-24, CU-29 | T100 |

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](../04-architecture/backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.
