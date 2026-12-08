# DET-06 — ReservationStock

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Une réservation par référence créée dans un lot atomique complet. États dérivés du restant, des sorties et des libérations ; aucune nouvelle réservation partielle, aucun code de stockage imposé.

![DET-06](DET-06.svg)

[Source PlantUML](DET-06.puml) · [SVG](DET-06.svg)

## États

| État | Signification |
| --- | --- |
| ACTIVE | Initiale > 0, restant = initiale, aucune sortie/libération. |
| ENTAMEE | 0 < restant < initiale après sortie ou libération admissible ; ne signifie pas réservation partielle initiale. |
| SOLDEE_SORTIES | Restant = 0, toute quantité initiale sortie. |
| SOLDEE_LIBERATION | Restant = 0, toute quantité initiale libérée. |
| SOLDEE_MIXTE | Restant = 0, sortie > 0 et libération > 0. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-06-T01 | I | ACTIVE | reserverLotComplet | version en vigueur acceptée, tous besoins restants disponibles, quantité > 0, lot sans doublon | Créer toutes réservations dans transaction ; appliquer durée configurable ; physique/CUMP inchangés | RG21,RG22,RG42,RG50,RG68 | T27,T29,T50 |
| DET-06-T02 | ACTIVE | ENTAMEE | sortirOuLibererPartie | sortie effective liée admissible OU libération de non-sorti inutile, 0 < q < restant ; si sortie, réserve valide | Sortie : diminuer physique et réservé, coût figé ; libération : réservé seul ; tracer | RG21,RG22,RG23,RG51,RG53,RG85 | T13,T41,T51,T97,T98 |
| DET-06-T03 | ENTAMEE | ENTAMEE | sortirOuLibererPartie | mêmes gardes, 0 < q < restant ; si sortie, réserve valide | Tracer variation cohérente ; recalculer restant | RG21,RG22,RG23,RG51,RG85 | T13,T41,T51,T97,T98 |
| DET-06-T04 | ACTIVE | SOLDEE_SORTIES | sortirTout | remise effective admissible, q = restant ; réserve valide | Diminuer physique et réservé ; tracer coût historique | RG22,RG23,RG42,RG53,RG85 | T13,T51,T97,T98 |
| DET-06-T05 | ACTIVE | SOLDEE_LIBERATION | libererTout | événement autorisé, restant devenu inutile | Diminuer réservé seul, tracer libération | RG21,RG51 | T41,T49,T57 |
| DET-06-T06 | ENTAMEE | SOLDEE_SORTIES | solderParSortie | sortie admissible q = restant, total libéré = 0 ; réserve valide | Tracer dernière sortie, restant 0 | RG22,RG23,RG42,RG85 | T13,T51,T97,T98 |
| DET-06-T07 | ENTAMEE | SOLDEE_LIBERATION | solderParLiberation | libération autorisée q = restant, total sorti = 0 | Tracer dernière libération, restant 0 | RG21,RG51 | T41,T49 |
| DET-06-T08 | ENTAMEE | SOLDEE_MIXTE | solder | sortie ou libération admissible q = restant ; sorties et libérations cumulées > 0 après mouvement ; si sortie, réserve valide | Tracer opération, restant 0, préserver sorties historiques | RG21,RG22,RG51,RG85 | T13,T41,T49,T97,T98 |
| DET-06-T09 | ENTAMEE | ENTAMEE | retourOuPerte | sortie d'origine valide, cumul retour + perte ≤ sortie | Retour : physique augmente au coût historique ; perte : pas de deuxième décrément ; réservé inchangé | RG52,RG53,RG70,RG71 | T42,T53,T66,T67 |
| DET-06-T10 | SOLDEE_SORTIES | SOLDEE_SORTIES | retourOuPerte | mêmes gardes, opération autorisée | Tracer retour/perte, pas de réouverture ni réserve automatique | RG52,RG70,RG71 | T42,T66,T67 |
| DET-06-T11 | SOLDEE_MIXTE | SOLDEE_MIXTE | retourOuPerte | mêmes gardes, opération autorisée | Tracer retour/perte, pas de réouverture ni réserve automatique | RG52,RG70,RG71 | T42,T66,T67 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| Lot incomplet → créer certaines nouvelles réservations | Aucune nouvelle réserve ; accord conservé, attente pièces. | RG50,RG68 | T50 |
| Sortie supérieure au restant ou au physique | Refus, aucune écriture partielle. | RG21,RG22 | T02,T51 |
| Libération supérieure au restant ou réserve encore utile | Refus ; ne pas inverser sorties historiques. | RG51 | T41,T49 |
| SOLDEE_* → ACTIVE par retour | Interdit ; nouvelle réserve éventuelle via lot distinct autorisé. | RG52,RG68 | T42,T66 |
| Perte après sortie → second décrément physique | Interdit ; lien obligatoire, cumul borné. | RG70,RG71 | T66,T67 |
| Réservation → variation CUMP ou physique | Interdit ; seuls mouvements physiques appropriés agissent. | RG42,RG53 | T27,T43 |
| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D44/RG85 : durée configurable distincte du devis ; réserve requise non valide interdit sortie/démarrage. Expiration, renouvellement, libération et relance automatique à préciser en phase 4 ; aucune réserve partielle ni perte d'accord. | RG85 | T97,T98 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-15,CU-17,CU-20,CU-21,CU-22,CU-24,CU-26,CU-33,CU-41,CU-42 |
| EF | EF-12,EF-13,EF-18,EF-19,EF-38,EF-39,EF-40,EF-46 |
| DA | DA-04,DA-05,DA-06,DA-07,DA-10 |
| DS | DS-05,DS-06,DS-07,DS-08,DS-12,DS-13,DS-14 |
| DEC | D04,D11,D19,D24,D28,D30,D31,D35,D38,D44 |
| CLASSES | ReservationStock,EvenementReservation,Piece,MouvementStock,VersionDevis,Intervention |

## Conventions et questions ouvertes — v0.11

D44/RG85 : durée configurable distincte du devis ; réserve requise non valide interdit sortie/démarrage. Expiration, renouvellement, libération et relance automatique à préciser en phase 4 ; aucune réserve partielle ni perte d'accord.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
