# DET-07 — SituationFinanciere

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Projection financière du dossier et cycle de la situation créée. NON_FINALISE représente l’absence de l’objet (D36), pas un enregistrement avec montant NULL.

![DET-07](DET-07.svg)

[Source PlantUML](DET-07.puml) · [SVG](DET-07.svg)

## États

| État | Signification |
| --- | --- |
| NON_FINALISE | Aucune instance SituationFinanciere ; aucun solde exigible calculé. |
| NON_FACTURABLE | Situation créée avec montant final 0 ; aucun paiement. |
| A_REGLER | Situation finalisée, dette exigible positive. |
| REGLE | Dette éteinte par encaissement intégral valide. |
| DETTE_ABANDONNEE | Dette éteinte par abandon intégral explicitement motivé lors d'un remboursement réel. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-07-T01 | I | NON_FINALISE | ouvrirDossier | réception admissible | Ne pas créer SituationFinanciere | RG77 | T80 |
| DET-07-T02 | NON_FINALISE | NON_FACTURABLE | finaliserMontant | issue connue, acteur autorisé, frais admissibles, montant calculé = 0 | Créer situation unique atomiquement, date et montant zéro ; aucun paiement | RG48,RG59,RG77 | T36,T73,T81 |
| DET-07-T03 | NON_FINALISE | A_REGLER | finaliserMontant | issue connue, acteur autorisé, montant admissible > 0, plafond respecté | Créer situation unique et montant/date ; dette initiale positive | RG30,RG40,RG47,RG67,RG77 | T24,T35,T62,T63,T81,T82 |
| DET-07-T04 | NON_FINALISE | NON_FINALISE | refuserFinalisation | issue inconnue OU frais non admissibles OU dépassement | Aucune situation créée ; afficher motif ; corriger conformément | RG47,RG77 | T25,T35,T62,T80 |
| DET-07-T05 | A_REGLER | REGLE | encaisser | gérant/réception, espèces réellement reçues, montant exact du solde > 0, aucun paiement valide ; recontrôler montant courant et concurrence rectification | Créer paiement unique ; recalculer net et solde | RG27,RG28,RG29,RG30,RG31,RG45,RG84 | T03,T04,T19,T30,T38,T93,T94,T95,T96 |
| DET-07-T06 | REGLE | A_REGLER | annulerErreur | gérant, original sans correction, argent jamais reçu, motif | Tracer correction intégrale fictive, exclure encaissement, maintenir dette | RG33,RG60,RG61,RG69 | T39,T40 |
| DET-07-T07 | REGLE | A_REGLER | rembourserMaintien | gérant, original sans correction, remise réelle intégrale, motif et maintien | Tracer remboursement ; net diminue ; dette rétablie | RG33,RG60,RG61,RG69 | T40,T54,T65 |
| DET-07-T08 | REGLE | DETTE_ABANDONNEE | rembourserAbandon | gérant, original sans correction, espèces rendues intégralement, abandon intégral motivé | Tracer remboursement et décision ; net et dette recalculés | RG33,RG60,RG61,RG69 | T64,T65 |
| DET-07-T09 | NON_FACTURABLE | NON_FACTURABLE | relireOuRejouer | demande identique de finalisation déjà confirmée | Retourner situation existante, aucun doublon | RG77 | T81 |
| DET-07-T10 | A_REGLER | A_REGLER | relireOuRejouer | demande identique de finalisation déjà confirmée | Retourner situation existante, sans modifier historique | RG77 | T81 |
| DET-07-T11 | REGLE | REGLE | restituer | conditions techniques et de remise satisfaites, acteur autorisé | Restitution distincte ; aucune mutation financière | RG32,RG38,RG46 | T20,T65 |
| DET-07-T12 | NON_FACTURABLE | NON_FACTURABLE | restituer | mêmes conditions applicables | Restitution distincte, aucun paiement zéro | RG48,RG59 | T36,T73 |
| DET-07-T13 | DETTE_ABANDONNEE | DETTE_ABANDONNEE | restituer | mêmes conditions applicables, solde zéro | Restitution distincte, historique de dette préservé | RG48,RG61,RG69 | T64,T65 |
| DET-07-T14 | REGLE | REGLE | relireOuRejouer | demande identique de finalisation déjà confirmée | Retourner situation existante, pas de duplication | RG77 | T81 |
| DET-07-T15 | DETTE_ABANDONNEE | DETTE_ABANDONNEE | relireOuRejouer | demande identique de finalisation déjà confirmée | Retourner situation existante, pas de duplication | RG77 | T81 |

| DET-07-T16 | NON_FACTURABLE | A_REGLER | rectifierMontant | gérant actif, motif/preuves, aucun paiement historique ni restitution/clôture, recalcul admissible positif | Même situation ; tracer ancien/nouveau, date/auteur/preuves ; recalculer solde | RG84 | T93,T94,T95,T96 |
| DET-07-T17 | A_REGLER | NON_FACTURABLE | rectifierMontant | mêmes gardes, montant admissible zéro | Même situation ; tracer rectification ; solde zéro | RG84 | T94,T95,T96 |
| DET-07-T18 | A_REGLER | A_REGLER | rectifierMontant | mêmes gardes, montant admissible positif | Tracer rectification et recalculer solde | RG84 | T93,T94,T95 |
| DET-07-T19 | NON_FACTURABLE | NON_FACTURABLE | rectifierMontant | mêmes gardes, montant admissible zéro, correction justifiée | Tracer preuve ; aucune seconde situation ni paiement | RG84 | T94,T96 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| NON_FINALISE → paiement ou restitution | Refus ; absence n'est pas zéro. | RG77 | T80 |
| NON_FINALISE → création malgré frais non justifiés/plafond dépassé | Refus ; aucune situation créée. | RG47,RG67 | T25,T35,T62 |
| NON_FACTURABLE → paiement de 0 ou positif | Refus ; aucune dette exigible. | RG28,RG59 | T36,T81 |
| A_REGLER → REGLE par acompte/carte/virement | Refus ; espèces intégrales uniquement. | RG29,RG45 | T03,T38 |
| REGLE → second paiement valide | Refus, y compris concurrence. | RG31 | T04,T30 |
| DETTE_ABANDONNEE → paiement sans dette | Refus ; aucune dette exigible. | RG60,RG69 | T64 |
| Correction → modification rétroactive du montant final payé ou réouverture dossier | Interdit ; net/solde dérivés seulement. | RG13,RG69,RG77 | T65 |

| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D43/RG84 : rectification motivée par gérant, avant tout paiement historique et restitution/clôture, même situation, ancien/nouveau montant, date, auteur et preuves ; recalcul conforme à issue/plafond, concurrence recontrôlée. | RG84 | T93,T94,T95,T96 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-28,CU-29,CU-30,CU-31,CU-32,CU-33,CU-36,CU-42 |
| EF | EF-21,EF-22,EF-23,EF-25,EF-33,EF-34,EF-35,EF-43,EF-45 |
| DA | DA-08,DA-09,DA-10 |
| DS | DS-09,DS-10,DS-11,DS-12,DS-14,DS-15 |
| DEC | D06,D07,D08,D13,D15,D16,D17,D18,D22,D27,D29,D32,D36,D37,D38,D43 |
| CLASSES | SituationFinanciere,FraisReel,Diagnostic,VersionDevis,Paiement,CorrectionPaiement,Restitution,DossierReparation |

## Conventions et questions ouvertes — v0.11

D43/RG84 : rectification motivée par gérant, avant tout paiement historique et restitution/clôture, même situation, ancien/nouveau montant, date, auteur et preuves ; recalcul conforme à issue/plafond, concurrence recontrôlée.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
