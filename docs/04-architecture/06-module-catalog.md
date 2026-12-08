# Catalogue des modules — AG-03 / AG-04

Chaque classe et énumération métier a un propriétaire logique unique ; chaque CU a un propriétaire principal, sans exclure la coordination. Aucun nouveau modèle métier.
| ID | Module | Classes | Énumérations | CU | Responsabilité |
| --- | --- | --- | --- | --- | --- |
| MOD-01 | Identity | Utilisateur | Role | CU-01, CU-02, CU-03, CU-04 | Comptes, rôle unique, activation, preuve e-mail ; aucun rattachement historique. |
| MOD-02 | Reception | Client, CategorieAppareil, Appareil | — | CU-05, CU-06 | Fiches clients et appareils, propriété et historique. |
| MOD-03 | Dossiers | DossierReparation, AffectationTechnicien, HistoriqueStatut, Annulation, Abandon, Restitution | Avancement, ResultatTechnique, OrigineAction, DecisionAbandon | CU-07, CU-08, CU-09, CU-33, CU-41, CU-42 | Cycle de vie, technicien unique, fin explicite avant travaux, annulation, abandon et restitution ; CU-29 coordonné avec Finance. |
| MOD-04 | Diagnostic | TarifDiagnostic, AccordDiagnostic, Diagnostic | — | CU-10, CU-11, CU-12 | Tarif historique, accord propriétaire et diagnostic unique. |
| MOD-05 | Quotes | Devis, VersionDevis, LigneDevis, DecisionDevis | ChoixDevis, EtatVersionDevis, TypeLigneDevis | CU-13, CU-14, CU-15, CU-16, CU-17, CU-19 | Versions, décision unique, remise, immutabilité. |
| MOD-06 | Stock | Piece, DemandePiece, ReservationStock, EvenementReservation, MouvementStock | TypeEvenementReservation, TypeMouvementStock | CU-20, CU-21, CU-22, CU-23, CU-24, CU-25 | Réservations complètes, mouvements, coût historique, validité et relance. |
| MOD-07 | Interventions | Intervention, TestTechnique | EtatIntervention, ResultatTest | CU-26, CU-27 | Planification distincte du début, tentatives et tests requis. |
| MOD-08 | Finance | FraisReel, SituationFinanciere, Paiement, CorrectionPaiement, RectificationMontant | NatureFrais, EtatFinancier, ModePaiement, TypeCorrection, DecisionDette | CU-28, CU-29, CU-30, CU-31, CU-32 | Montant final, espèces, dette, rectification et correction distinctes. |
| MOD-09 | Settings | ParametresAtelier | — | CU-18 | Paramètres atelier, durée devis, support D44 ; détails ouverts. |

## Composants transversaux
| Composant | CU | Responsabilité |
| --- | --- | --- |
| ReadModels | CU-34 | Espace client, projections autorisées |
| Documents | CU-35 | Consultation/impression devis et reçus selon droits |
| Reporting | CU-36, CU-37, CU-38 | KPI, recherche et historiques |
| Notifications | CU-39 | Notifications métier facultatives ; vérification e-mail obligatoire reste Identity |
| Export | CU-40 | Export autorisé facultatif |

Contrats publics : Identity fournit identité/activité/rôle ; Reception propriété et appareil ; Dossiers état et affectation ; Diagnostic accord et tarif historique ; Quotes autorisation et versions ; Stock disponibilité et mouvements ; Interventions tentatives/tests ; Finance dette et paiement ; Settings paramètres. Les workflows coordonnent, les modules possèdent leurs écritures. OrigineAction est rattachée à Dossiers pour le catalogue ; mutualisation dans Shared à étudier. Les droits et priorités restent ceux des [spécifications](../03-uml/use-case-specifications/README.md).

Contrôle : 30 classes, 17 énumérations, 42 CU attribués une fois ; neuf modules et cinq composants transversaux. Pas de classes techniques comptées.
