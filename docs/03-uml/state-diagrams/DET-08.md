# DET-08 — Paiement

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Cycle d’un enregistrement de paiement historique individuel, état dérivé de CorrectionPaiement ; un nouvel encaissement après correction est une nouvelle instance.

![DET-08](DET-08.svg)

[Source PlantUML](DET-08.puml) · [SVG](DET-08.svg)

## États

| État | Signification |
| --- | --- |
| VALIDE | Paiement enregistré, sans correction ; considéré valide jusqu'à preuve d'erreur ou remboursement. |
| ANNULE_ERREUR | Encaissement fictif corrigé ; aucune remise physique d'espèces ; dette maintenue. |
| REMBOURSE | Remboursement réel intégral tracé ; dette maintenue ou abandonnée selon décision. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-08-T01 | I | VALIDE | enregistrerPaiement | gérant/réception, situation créée, dette positive, espèces reçues exactement, aucun paiement valide ; recontrôler montant courant et concurrence rectification | Créer paiement, auteur/date et reçu ; transaction atomique | RG27,RG28,RG29,RG30,RG31,RG45,RG77,RG84 | T03,T04,T19,T30,T38,T80,T94,T95 |
| DET-08-T02 | VALIDE | ANNULE_ERREUR | annulerErreur | gérant, motif, argent jamais reçu, aucune correction antérieure | Créer CorrectionPaiement intégrale, exclure net, dette maintenue ; original conservé | RG33,RG60,RG61,RG69 | T39,T54 |
| DET-08-T03 | VALIDE | REMBOURSE | rembourser | gérant, motif, aucune correction antérieure, remise réelle intégrale, décision de dette explicite | Créer CorrectionPaiement intégrale, recalculer net et dette ; préserver original et clôture | RG33,RG60,RG61,RG69 | T40,T54,T64,T65 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| Paiement absent → VALIDE sans situation, dette positive ou argent réel | Refus ; la création d'un fictif est une anomalie à corriger, jamais un parcours autorisé. | RG30,RG45,RG77 | T03,T19,T80 |
| VALIDE → correction par réceptionniste ou sans motif | Refus ; gérant seul. | RG33,RG69 | T39 |
| VALIDE → ANNULE_ERREUR avec espèces réellement encaissées | Refus ; utiliser remboursement réel si admissible. | RG60 | T39,T40 |
| VALIDE → REMBOURSE partiellement | Refus ; intégralité requise. | RG33,RG60 | T40 |
| ANNULE_ERREUR ou REMBOURSE → VALIDE ou autre correction | Interdit ; original et correction immuables, nouvelle instance seulement si dette exigible. | RG31,RG33,RG60,RG69 | T04,T40,T54 |
| Remboursement → réouverture dossier ou annulation restitution | Interdit ; finance indépendante. | RG13,RG69 | T65 |

| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D43/RG84 : dès premier paiement historique, même corrigé, rectification montant interdite. Encaissement recontrôle montant courant ; correction de paiement distincte. | RG84 | T94,T95 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-30,CU-31,CU-32,CU-35 |
| EF | EF-21,EF-22,EF-28,EF-43 |
| DA | DA-08,DA-09 |
| DS | DS-10,DS-11 |
| DEC | D06,D13,D18,D22,D29,D36,D43 |
| CLASSES | Paiement,CorrectionPaiement,SituationFinanciere,DossierReparation |

## Conventions et questions ouvertes — v0.11

D43/RG84 : dès premier paiement historique, même corrigé, rectification montant interdite. Encaissement recontrôle montant courant ; correction de paiement distincte.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
