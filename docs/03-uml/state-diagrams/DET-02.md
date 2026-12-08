# DET-02 — DossierReparation

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Avancement existant (13 codes). Le résultat technique, le financement et la restitution ne sont pas des états d’avancement supplémentaires. Le composite PARCOURS représente les états non annulés et non clôturés, pas une valeur persistée.

![DET-02](DET-02.svg)

[Source PlantUML](DET-02.puml) · [SVG](DET-02.svg)

## États

| État | Signification |
| --- | --- |
| RECU | Dossier ouvert, pas de situation financière ; affectation initiale possible. |
| ATTENTE_ACCORD_DIAGNOSTIC | Tarif à accepter ; après accord, attente du début effectif du diagnostic (convention proposée). |
| DIAGNOSTIC | Diagnostic autorisé en cours. |
| ATTENTE_DEVIS | Diagnostic réalisé ; proposition à établir ou réviser. |
| ATTENTE_DECISION | Version soumise ; décision ou expiration attendue. Un refus/une expiration ne clôture pas automatiquement. |
| ATTENTE_PIECES | Accord conservé ; besoins restants non satisfaits. |
| PRET_TRAVAUX | Autorisation et ressources suffisantes pour l'étape ; pas nécessairement démarré. |
| EN_REPARATION | Travaux autorisés effectivement commencés. |
| SUSPENDU | Travaux concernés bloqués ; nouvelle autorisation, ressources ou disponibilité à rétablir. |
| EN_TEST | Travaux terminés pour la tentative ; tests nécessaires à enregistrer. |
| A_RESTITUER | Issue connue, processus technique terminé ; montant peut encore être non finalisé ou dû. |
| ANNULE | Arrêt définitif ; résultat connu ; pas de reprise, pas de restitution implicite. |
| CLOTURE | Restitution historique confirmée ; aucune réouverture technique. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-02-T01 | I | RECU | ouvrirDossier | gérant/réceptionniste, propriétaire actif vérifié, appareil valide, aucun dossier actif | Créer dossier et historique ; résultat NON_DETERMINE, aucune situation financière | RG07,RG08,RG36,RG65,RG77 | T11,T60,T80 |
| DET-02-T02 | RECU | RECU | affecter | gérant/réceptionniste, dossier admissible, technicien actif, aucune affectation OU demande identique déjà satisfaite | Créer affectation unique si absente ; sinon confirmer la même, jamais remplacer | RG09,RG74 | T28,T75,T76 |
| DET-02-T03 | RECU | ATTENTE_ACCORD_DIAGNOSTIC | presenterTarif | tarif valide, dossier ouvert sans issue terminale | Communiquer montant et conditions | RG10,RG39,RG49 | T23,T34 |
| DET-02-T04 | ATTENTE_ACCORD_DIAGNOSTIC | ATTENTE_ACCORD_DIAGNOSTIC | accepterTarif | client propriétaire actif vérifié, montant actuel, accord explicite, absence accord précédent | Figer preuve serveur ; aucun début réparation | RG49,RG66 | T61,T70 |
| DET-02-T05 | ATTENTE_ACCORD_DIAGNOSTIC | DIAGNOSTIC | demarrerDiagnostic | accord numérique préalable, technicien unique actif, dossier admissible | Ouvrir diagnostic logique ; tracer commencement | RG09,RG10,RG73,RG74 | T34,T74,T85 |
| DET-02-T06 | DIAGNOSTIC | DIAGNOSTIC | investiguer | même technicien actif, diagnostic non finalisé | Ajouter constats tracés | RG73,RG74 | T74 |
| DET-02-T07 | DIAGNOSTIC | ATTENTE_DEVIS | finaliserDiagnostic | diagnostic réellement effectué, réparation pertinente, dossier admissible | Tracer réalisation ; tarif dû une seule fois | RG10,RG39,RG73 | T23,T74 |
| DET-02-T08 | DIAGNOSTIC | A_RESTITUER | constaterFinSansTravaux | gérant/réceptionniste, diagnostic réalisé, réparation non pertinente, jamais de début travaux, dossier admissible | Préserver issue établie sinon NON_REALISE ; bloquer décisions/travaux ; libérer non-sorti inutile ; préparer CU-29 | RG39,RG46,RG48,RG73,RG81,RG83,RG85,RG86 | T23,T63,T87,T88,T92,T97,T99 |
| DET-02-T09 | ATTENTE_DEVIS | ATTENTE_DECISION | soumettreDevis | diagnostic réalisé, version valide en vigueur, gérant/réceptionniste | Figer échéance ; rendre visible | RG10,RG14,RG54,RG75 | T44,T77 |
| DET-02-T10 | ATTENTE_DECISION | ATTENTE_PIECES | accepterDevis | client propriétaire actif vérifié, version soumise non expirée, aucune décision, besoin insuffisant | Enregistrer accord ; aucune nouvelle réserve partielle ; attente | RG17,RG42,RG50,RG68,RG75 | T50,T77 |
| DET-02-T11 | ATTENTE_DECISION | PRET_TRAVAUX | accepterDevis | client propriétaire actif vérifié, version soumise non expirée, aucune décision, tous besoins réservables ou aucun | Enregistrer accord et réserve complète ; physique inchangé | RG17,RG42,RG50,RG68 | T27,T50 |
| DET-02-T12 | ATTENTE_DECISION | ATTENTE_DECISION | refuserOuExpirer | refus propriétaire admissible OU échéance serveur atteinte sans décision | Tracer refus ou constater expiration ; bloquer travaux non autorisés ; plafond historique intact | RG17,RG54,RG67,RG75 | T44,T62,T77 |
| DET-02-T13 | ATTENTE_DECISION | ATTENTE_DEVIS | preparerRevision | gérant/réceptionniste, dossier ouvert, version nouvelle admissible, aucune modification directe d'un payé | Conserver décisions ; suspendre travaux concernés ; créer version du même devis ; libérer non-sorti lors remplacement | RG18,RG19,RG51,RG75 | T07,T26,T49,T77 |
| DET-02-T14 | ATTENTE_DECISION | A_RESTITUER | acterRenoncement | gérant/réceptionniste, refus/expiration, jamais de début travaux, dossier admissible | Préserver issue établie sinon NON_REALISE ; bloquer décisions/travaux ; libérer réserves inutiles ; préparer montant | RG35,RG39,RG48,RG67,RG81,RG83,RG85,RG86 | T23,T37,T63,T87,T88,T92,T97,T99 |
| DET-02-T15 | ATTENTE_PIECES | PRET_TRAVAUX | relancerReservation | version acceptée en vigueur, tous besoins restants disponibles | Réserver complètement ; modalités relance automatique phase 4 | RG37,RG50,RG68,RG81,RG83,RG85,RG86 | T29,T50,T87,T88,T92,T97,T99 |
| DET-02-T16 | PRET_TRAVAUX | EN_REPARATION | demarrerOuReprendre | technicien unique actif, diagnostic réalisé, version acceptée applicable, pièces requises sorties ou réservées valides, état admissible | Tracer début effectif si premier ; conserver premier début historique | RG09,RG11,RG23,RG74,RG76,RG81,RG83,RG85,RG86 | T01,T26,T69,T78,T85,T87,T88,T92,T97,T99 |
| DET-02-T17 | EN_REPARATION | EN_TEST | terminerTravaux | travaux autorisés terminés pour tentative, technicien unique actif | Enregistrer fin de travaux ; préparer tests | RG12,RG34,RG76 | T08 |
| DET-02-T18 | EN_TEST | A_RESTITUER | validerSucces | tous tests requis validés, résultat admissible, technicien unique actif | SUCCES ; conserver preuve ; préparer finalisation | RG12,RG36,RG46,RG81,RG83,RG85,RG86 | T08,T20,T87,T88,T92,T97,T99 |
| DET-02-T19 | EN_TEST | A_RESTITUER | constaterEchecDefinitif | échec technique établi, technicien unique actif | ECHEC ; tracer résultat ; préparer frais réels | RG36,RG40,RG46 | T24,T31 |
| DET-02-T20 | EN_TEST | PRET_TRAVAUX | autoriserReprise | test échoué mais reprise autorisée, aucune issue terminale, accord et pièces selon étape | Tracer tentative ; créer nouvelle intervention si précédente terminée, même technicien ; recontrôler démarrage | RG11,RG12,RG74,RG76,RG81,RG83,RG85,RG86 | T01,T08,T79,T87,T88,T92,T97,T99 |
| DET-02-T21 | EN_REPARATION | SUSPENDU | suspendre | nouveau besoin hors accord OU indisponibilité technicien OU obstacle admissible | Arrêter travaux concernés ; préserver premier début et coûts | RG18,RG37,RG74,RG76 | T26,T85 |
| DET-02-T22 | PRET_TRAVAUX | SUSPENDU | bloquerTravaux | autorisation, réserve requise non valide ou technicien indisponible | Bloquer début ; aucune substitution | RG18,RG74 | T26,T85 |
| DET-02-T23 | EN_TEST | SUSPENDU | bloquerTests | technicien indisponible ou nouvelle autorisation nécessaire | Bloquer opérations concernées ; garder résultats existants | RG18,RG74 | T85 |
| DET-02-T24 | SUSPENDU | ATTENTE_DEVIS | reviser | nouvelle autorisation requise, personnel autorisé, dossier non annulé/clos, aucune issue définitive | Version nouvelle ; libérer réserves inutiles lors remplacement ; conserver sorties et plafond | RG18,RG51,RG67,RG75,RG76 | T26,T49,T79 |
| DET-02-T25 | SUSPENDU | ATTENTE_PIECES | attendrePieces | autorisation en vigueur applicable, besoins requis manquants | Conserver accord, aucune réserve partielle | RG37,RG50,RG68 | T50 |
| DET-02-T26 | SUSPENDU | PRET_TRAVAUX | retablirConditions | même technicien actif, autorisation toujours applicable, ressources suffisantes, réserves requises valides, issue non définitive | Autoriser nouvelle demande de début/reprise ; pas de démarrage implicite | RG11,RG74,RG76 | T26,T85 |
| DET-02-T27 | PRET_TRAVAUX | ATTENTE_DEVIS | reviserAvantTravaux | révision admissible, personnel autorisé | Bloquer travaux concernés ; conserver historique et libérer non-sorti lors remplacement | RG18,RG51,RG75 | T26,T49 |
| DET-02-T28 | ATTENTE_PIECES | ATTENTE_DEVIS | reviserEnAttente | révision admissible, personnel autorisé | Conserver historique, créer version nouvelle ; traiter réservations lors remplacement | RG18,RG51,RG75 | T49,T79 |
| DET-02-T29 | PARCOURS | ANNULE | annuler | avant succès/clôture, non déjà annulé, motif ; gérant/réception avant premier début, gérant seul après | Arrêter interventions ; préserver issue établie sinon NON_REALISE avant début ou INTERROMPU après début ; libérer non-sorti inutile ; tracer ; pas de situation créée | RG35,RG51,RG63,RG64,RG77,RG78 | T57,T58,T59,T69,T72,T73,T82,T83 |
| DET-02-T30 | PARCOURS | PARCOURS | signalerOuDeciderAbandon | signalement gérant/réception ; décision motivée gérant seul ; dossier non clos | Tracer événement distinct ; libérer réserves devenues inutiles si décision ; garder état courant (transition interne) | RG62,RG72 | T52,T68 |
| DET-02-T31 | ANNULE | ANNULE | signalerOuDeciderAbandon | mêmes droits ; appareil non restitué | Tracer signalement/décision ; ne pas reprendre ni clôturer | RG62,RG72 | T52,T68 |
| DET-02-T32 | A_RESTITUER | CLOTURE | restituer | gérant/réception, issue connue, situation existante, solde zéro, tests validés si succès, aucune restitution antérieure | Remise réelle confirmée ; libérer réserve inutile ; créer Restitution et historique clôture | RG12,RG32,RG38,RG48,RG77 | T05,T20,T31,T36,T37,T68,T80 |
| DET-02-T33 | ANNULE | CLOTURE | restituer | gérant/réception, issue connue, situation existante, solde nul, aucune restitution antérieure, issue conservée | Tracer restitution/clôture ; préserver annulation et résultat | RG35,RG48,RG64,RG77,RG78 | T36,T73,T82 |
| DET-02-T34 | CLOTURE | CLOTURE | corrigerPaiement | gérant, correction conforme DET-08 | Correction financière indépendante ; conserver clôture, restitution et résultat (transition interne) | RG13,RG69 | T65 |
| DET-02-T35 | ATTENTE_ACCORD_DIAGNOSTIC | ATTENTE_ACCORD_DIAGNOSTIC | affecter | gérant/réceptionniste, dossier admissible, technicien actif, aucune affectation OU demande identique déjà satisfaite | Créer affectation unique si absente ; sinon confirmer la même ; conserver accord éventuel | RG09,RG74 | T75,T76 |
| DET-02-T36 | SUSPENDU | EN_TEST | reprendreTests | travaux de la tentative terminés, même technicien actif, autorisation applicable et tests seuls à reprendre | Reprendre tests sans simuler un nouveau début | RG12,RG34,RG74,RG76 | T08,T85 |
| DET-02-T37 | ATTENTE_ACCORD_DIAGNOSTIC | A_RESTITUER | constaterFinSansTravaux | gérant/réceptionniste, refus diagnostic ou renoncement autorisé, jamais de début, dossier admissible | Préserver issue établie sinon NON_REALISE ; bloquer nouvelles décisions/travaux ; libérer non-sorti inutile ; préparer CU-29 | RG81 | T87,T88 |
| DET-02-T38 | ATTENTE_DEVIS | A_RESTITUER | constaterFinSansTravaux | gérant/réceptionniste, réparation non pertinente ou renoncement autorisé, jamais de début, dossier admissible | Préserver issue établie sinon NON_REALISE ; arrêter planifiées, libérer non-sorti inutile ; préparer CU-29 | RG81 | T87,T88 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| RECU → EN_REPARATION sans accord/diagnostic/pièces | Refus, pas de début effectif. | RG09,RG10,RG11,RG37 | T01,T34 |
| Tout état → SUCCES sans tests requis réussis | Refus ; résultat inchangé. | RG12 | T08 |
| ANNULE → travail ou diagnostic nouveau | Refus définitif ; pas de reprise. | RG35 | T59 |
| SUCCES ou CLOTURE → ANNULE | Refus ; résultat et historique conservés. | RG63 | T59 |
| Après début effectif, réceptionniste → ANNULE | Refus, y compris après pause ou test. | RG63 | T58,T69 |
| A_RESTITUER/ANNULE → CLOTURE sans situation ou dette positive | Refus ; pas de restitution confirmée. | RG32,RG48,RG77 | T05,T37,T80 |
| Signalement/décision d'abandon → CLOTURE automatique | Interdit ; restitution distincte. | RG62,RG72 | T52,T68 |
| Deux affectations différentes sur un dossier | Refus, aucune substitution. | RG74 | T75,T76,T85 |
| CLOTURE → état ouvert après remboursement | Interdit ; finance seulement. | RG13,RG69 | T65 |
| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D40/RG81 : fin explicite par gérant/réceptionniste avant premier début effectif après refus/expiration ou réparation non pertinente ; NON_REALISE si aucune issue établie. Après début, arrêt définitif via CU-42/D24. D42 : nouvelle intervention après terminaison. D44 : réserve requise valide et tous tests requis validés. | RG81,RG83,RG85,RG86 | T87,T88,T92,T97,T99 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-07,CU-09,CU-11,CU-12,CU-14,CU-15,CU-16,CU-17,CU-21,CU-26,CU-27,CU-29,CU-33,CU-41,CU-42 |
| EF | EF-06,EF-07,EF-09,EF-11,EF-12,EF-13,EF-14,EF-15,EF-16,EF-23,EF-34,EF-35,EF-37,EF-38,EF-39,EF-44,EF-45 |
| DA | DA-02,DA-03,DA-04,DA-05,DA-06,DA-07,DA-08,DA-09,DA-10 |
| DS | DS-02,DS-03,DS-04,DS-05,DS-06,DS-07,DS-08,DS-09,DS-11,DS-12,DS-13,DS-14 |
| DEC | D01,D03,D07,D09,D10,D17,D19,D21,D24,D25,D26,D27,D28,D29,D31,D32,D33,D34,D35,D36,D37,D40,D42,D44 |
| CLASSES | DossierReparation,AffectationTechnicien,HistoriqueStatut,Annulation,Abandon,Restitution,Diagnostic,VersionDevis,Intervention,SituationFinanciere |

## Conventions et questions ouvertes — v0.11

D40/RG81 : fin explicite par gérant/réceptionniste avant premier début effectif après refus/expiration ou réparation non pertinente ; NON_REALISE si aucune issue établie. Après début, arrêt définitif via CU-42/D24. D42 : nouvelle intervention après terminaison. D44 : réserve requise valide et tous tests requis validés.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
