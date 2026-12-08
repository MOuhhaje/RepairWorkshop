# Invariants inter-machines — v0.11

## Dimensions du dossier

- `Avancement` : les 13 codes de DET-02 ; `PARCOURS` est un composite UML uniquement.
- `ResultatTechnique` : NON_DETERMINE au départ ; NON_REALISE avant travaux en cas de fin autorisée sans issue établie ; SUCCES seulement avec tests requis validés ; ECHEC seulement sur échec technique définitif établi ; INTERROMPU uniquement si annulation après début sans conclusion technique. Préserver tout résultat établi lors d’une annulation admissible ; SUCCES et CLOTURE interdisent l’annulation. Aucun résultat technique n’est déduit d’un paiement, d’un abandon ou de la clôture.
- Situation financière : absence = NON_FINALISE en projection, non zéro. Création unique seulement à la finalisation réussie. Voir DET-07.
- Restitution : l’existence de Restitution signifie remise historique effective ; correction financière ne supprime ni ne réouvre. Abandon signalé/décidé est un objet séparé, pas un code de statut. Annulation est un événement définitif distinct de restitution.

## Synchronisations critiques (une validation cohérente par commande)

| Événement | DET synchronisés | Invariant / résultat | Séquence / TX | Tests existants |
|---|---|---|---|---|
| Ouvrir dossier | 01,02,03,07 | Client actif vérifié ; un actif par appareil ; aucune situation ni diagnostic réalisé | DS-02 / TX03 | T11,T60,T80 |
| Affecter | 01,02,05 | Un technicien actif initial unique, aucune substitution | DS-02 / TX04 | T75,T76,T85 |
| Accord / diagnostic | 01,02,03 | Propriétaire seul, preuve horodatée, diagnostic unique | DS-03 / TX05–06 | T34,T61,T70,T74 |
| Soumission / décision | 02,04,06 | Une décision/version ; accord conservé si manque ; aucune nouvelle réserve partielle | DS-04–05 / TX08–09 | T44,T50,T56,T77 |
| Révision | 02,04,05,06 | Conserver accord/plafond, suspendre travaux concernés, libérer restant inutile au remplacement | DS-06 / TX10 | T26,T49,T62,T79 |
| Sortie | 05,06 | Intervention planifiée/active, sortie ≤ restant et physique ; aucun début implicite | DS-07 / TX12 | T13,T51,T78 |
| Démarrage vs annulation | 02,05,06 | Recontrôler rôle/phase atomiquement ; si annulation gagnante, aucun démarrage | DS-08,DS-12 / TX14,TX19 | T57,T58,T69,T82 |
| Tests | 02,05 | SUCCES seulement si tests requis validés ; un test échoué n'est pas nécessairement ECHEC | DS-08 / TX15 | T08,T31 |
| Finaliser | 02,03,04,06,07 | Issue connue, diagnostic une fois, frais autorisés sous dernier plafond ; situation créée une fois, zéro distinct d'absence | DS-09 / TX16 | T62,T63,T80,T81,T82 |
| Encaisser | 07,08 | Dette positive et montant exact, espèces ; une seule instance valide | DS-10 / TX17 | T03,T04,T19,T30 |
| Corriger | 02,07,08 | Original conservé ; correction unique ; net/dette dérivés ; pas de réouverture | DS-11 / TX18 | T39,T40,T54,T64,T65 |
| Abandon | 02,06 | Signalement distinct de décision du gérant ; libération seulement si inutile ; reste ouvert | DS-13 / TX20–21 | T52,T68 |
| Restituer | 02,06,07,08 | Situation créée, solde nul, issue connue et tests si succès ; trace remise unique et clôture | DS-14 / TX22 | T05,T20,T36,T68,T80 |

Les numéros TX reprennent les frontières proposées en v0.10, pas des choix SQL. Une action physique n'est pas annulée par rollback informatique. Précontrôle avant remise des pièces, espèces ou appareil, recontrôle à l'écriture ; en cas de conflit/réponse incertaine, rapprocher état et fait réel avant réessai. Pas de transaction pendant l'attente humaine.

## Résultats techniques : événements et gardes

| Avant | Événement | Garde | Après |
|---|---|---|---|
| NON_DETERMINE | succès | Tests nécessaires validés, dossier admissible | SUCCES |
| NON_DETERMINE | échec définitif | Échec technique établi, dossier admissible | ECHEC |
| NON_DETERMINE | fin autorisée sans travaux / annulation | Aucun début effectif, aucune conclusion contradictoire ; D24 si annulation | NON_REALISE |
| NON_DETERMINE | annulation | Début effectif historique présent, gérant autorisé, aucune conclusion définitive | INTERROMPU |
| ECHEC | annulation admissible | Garde D24 satisfaite | ECHEC conservé |
| SUCCES | annulation | Toujours interdite | SUCCES inchangé |
| Toute issue connue | paiement, correction, abandon, restitution | Gardes propres à l'événement | Issue inchangée |

## Projections et invariants numériques

- Réserve restante = initiale − sorties liées − libérations ; physique ≥ réservé ≥ 0, disponible = physique − réservé. Une réserve entamée n'est pas un lot partiel à la création. Consommation présumée d'une sortie = quantité sortie − retours liés − pertes liées ; retour réel réintègre physique, perte après sortie ne le diminue pas une seconde fois. Le CUMP historique est conservé ; précision et arrondis ouverts D38.
- Total du devis selon RG15 ; remise gérant, aucune modification directe d'une version acceptée. Dernier accepté = dernière décision d'acceptation historique, même si la version est remplacée. Sans devis accepté : diagnostic réalisé et accepté seul. Les frais non conformes ou dépassant le plafond bloquent la finalisation.
- encaisseNet = somme des paiements non annulés pour erreur fictive − remboursements réels. soldeExigible = montantFinal − encaisseNet − detteAbandonnee. Avant création, le solde est non déterminé. Pour situation créée, 0 ≤ encaisseNet + detteAbandonnee ≤ montantFinal. Au plus un paiement valide et une correction par paiement ; zéro sans paiement ; nouvelle perception seulement si dette exigible.
- Dossier annulé reste ouvert jusqu'à restitution autorisée ; dossier clôturé ne peut pas reprendre. Le résultat historique et la restitution ne dépendent pas de la situation financière actuelle : ils dépendent des conditions au moment de la restitution.


## Consolidation D39–D45

- DET-01 : D39/RG80 : gérant seul active/désactive comptes clients et internes. Compte inactif ne vérifie pas son e-mail ; réactivation conserve preuve si adresse inchangée. Historique, affectation et dette préservés.
- DET-02 : D40/RG81 : fin explicite par gérant/réceptionniste avant premier début effectif après refus/expiration ou réparation non pertinente ; NON_REALISE si aucune issue établie. Après début, arrêt définitif via CU-42/D24. D42 : nouvelle intervention après terminaison. D44 : réserve requise valide et tous tests requis validés.
- DET-03 : D40/RG81 : fin explicite du dossier interdit accord, début ou finalisation ultérieure incompatible ; diagnostic seulement commencé non facturable. D39 : client et technicien actifs.
- DET-04 : D41/RG82 : contenu figé dès soumission ; remplacement atomique dès création effective de nouvelle version en vigueur ; décision strictement avant échéance serveur. Accord historique conservé ; fin explicite bloque nouvelle décision.
- DET-05 : D42/RG83 : TERMINEE et ARRETEE non réouvrables ; tests sur terminée sans rouvrir travaux ; nouvelle intervention pour reprise admissible, même technicien. Reprise suspendue sous gardes. D44 : réserve requise valide.
- DET-06 : D44/RG85 : durée configurable distincte du devis ; réserve requise non valide interdit sortie/démarrage. Expiration, renouvellement, libération et relance automatique à préciser en phase 4 ; aucune réserve partielle ni perte d'accord.
- DET-07 : D43/RG84 : rectification motivée par gérant, avant tout paiement historique et restitution/clôture, même situation, ancien/nouveau montant, date, auteur et preuves ; recalcul conforme à issue/plafond, concurrence recontrôlée.
- DET-08 : D43/RG84 : dès premier paiement historique, même corrigé, rectification montant interdite. Encaissement recontrôle montant courant ; correction de paiement distincte.

Fin explicite D40 synchronise DET-02/03/04/05/06. Rectification D43 synchronise DET-07/08/02 (TX16-R proposée, recontrôle TX17/TX22). Expiration et relance D44 synchronisent DET-06/02/05 ; ne pas imposer de déclencheur technique. D42 : nouvelle tentative distincte.

## Arbitrages ouverts

D38/D45/O10–O12 : CUMP, arrondis, remises, barèmes, SGBD MySQL 8.4 LTS et mode Sanctum SPA validés ; contrats API, détails auth, verrous, idempotence, preuve, rapprochement physique, protection dernier gérant, changement d'adresse/renvoi, durée et point de départ réservations, expiration/renouvellement/libération/relance automatique, catalogue de tests par catégorie, abandon exceptionnel, droits de lecture, planification et qualité. Aucun test exécuté.

## Suite architecture v0.12

[AT-01–AT-16](../../04-architecture/01-technology-decisions.md) · [Implications MySQL](../../04-architecture/02-mysql-design-implications.md) · [Arbitrages résiduels](../../04-architecture/04-open-architecture-decisions.md). Les invariants sont inchangés, les modalités de transactions et de relance D44 restent ouvertes.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](../04-architecture/backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.
