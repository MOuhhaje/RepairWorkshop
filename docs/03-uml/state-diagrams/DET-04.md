# DET-04 — VersionDevis

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Une instance de VersionDevis, état dérivé de ses dates et de DecisionDevis ; le devis logique est unique. Une version remplacée garde sa décision, même acceptée.

![DET-04](DET-04.svg)

[Source PlantUML](DET-04.puml) · [SVG](DET-04.svg)

## États

| État | Signification |
| --- | --- |
| BROUILLON | Version modifiable avant soumission ; aucune décision client. |
| SOUMIS | Version en vigueur, soumise, sans décision et non expirée. |
| ACCEPTE | Décision terminale d'acceptation enregistrée à temps ; contenu immuable. |
| REFUSE | Décision terminale de refus ; aucun accord pour cette version. |
| EXPIRE | Version soumise sans décision et échéance dépassée ; aucune décision rétroactive. |
| REMPLACE | Version historique remplacée ; décision et contenu conservés. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-04-T01 | I | BROUILLON | creerVersion | gérant/réceptionniste, diagnostic réalisé, devis absent ou révision autorisée, numéro unique | Créer devis logique si absent et version ; calculer diagnostic une fois | RG10,RG14,RG15,RG75 | T12,T77 |
| DET-04-T02 | BROUILLON | BROUILLON | modifierBrouillon | version modifiable, lignes valides, remise gérant uniquement | Recalculer total MAD, sans réservation | RG15,RG16,RG55,RG56 | T12,T45 |
| DET-04-T03 | BROUILLON | SOUMIS | soumettre | version en vigueur, données valides, personnel autorisé | Figer contenu commercial, soumission et échéance configurable | RG54,RG75,RG81,RG82 | T44,T56,T77,T87,T89,T90,T91 |
| DET-04-T04 | SOUMIS | ACCEPTE | accepter | propriétaire actif vérifié, version en vigueur, non expirée, sans décision ; avant échéance serveur, dossier sans fin explicite | Tracer décision unique ; lancer réservation complète ; si insuffisance conserver accord | RG17,RG42,RG50,RG54,RG68,RG75,RG81,RG82 | T44,T50,T77,T87,T89,T90,T91 |
| DET-04-T05 | SOUMIS | REFUSE | refuser | propriétaire actif vérifié, version en vigueur, non expirée, sans décision ; avant échéance serveur, dossier sans fin explicite | Tracer décision unique ; aucun nouveau travail autorisé | RG17,RG19,RG54,RG75,RG81,RG82 | T44,T62,T77,T87,T89,T90,T91 |
| DET-04-T06 | SOUMIS | EXPIRE | constaterEcheance | échéance serveur atteinte, sans décision, version non remplacée | État dérivé EXPIRE ; aucune décision ni accord automatique | RG54 | T44 |
| DET-04-T07 | BROUILLON | REMPLACE | remplacer | révision admissible, nouvelle version effective | Remplacer atomiquement dès création effective de nouvelle version en vigueur ; conserver historique | RG14,RG19,RG75,RG81,RG82 | T77,T87,T89,T90,T91 |
| DET-04-T08 | SOUMIS | REMPLACE | remplacer | révision admissible, nouvelle version effective | Remplacer atomiquement dès création effective ; ancienne non décisionnable | RG18,RG19,RG75,RG81,RG82 | T26,T77,T87,T89,T90,T91 |
| DET-04-T09 | ACCEPTE | REMPLACE | remplacer | révision admissible, pas de modification directe d'un payé, nouvelle version effective | Remplacer atomiquement dès création effective ; préserver accord/plafond ; suspendre travaux concernés et libérer non-sorti inutile | RG18,RG19,RG51,RG67,RG75,RG81,RG82 | T07,T26,T49,T62,T79,T87,T89,T90,T91 |
| DET-04-T10 | REFUSE | REMPLACE | remplacer | nouvelle proposition admissible | Remplacement atomique dès création effective ; conserver refus | RG19,RG75,RG81,RG82 | T77,T87,T89,T90,T91 |
| DET-04-T11 | EXPIRE | REMPLACE | remplacer | nouvelle proposition admissible | Remplacement atomique dès création effective ; conserver expiration | RG54,RG75,RG81,RG82 | T44,T77,T87,T89,T90,T91 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| BROUILLON → ACCEPTE directement | Refus ; soumission préalable requise. | RG54,RG75 | T44,T77 |
| SOUMIS expiré ou REMPLACE → ACCEPTE | Refus côté serveur, aucun accord. | RG54,RG75 | T44,T77 |
| ACCEPTE → EXPIRE par seul passage du temps | Interdit ; acceptation acquise reste valable pour travaux convenus. | RG54 | T56 |
| ACCEPTE → BROUILLON ou modification directe | Refus ; révision et nouvel accord obligatoires. | RG18,RG19 | T07,T45 |
| REFUSE → ACCEPTE sur même version ou deuxième décision | Refus ; nouvelle version nécessaire. | RG75 | T77 |
| Un employé ou tiers décide | Refus ; client propriétaire seul. | RG17 | T47 |
| REMPLACE → décision nouvelle ou restauration directe | Interdit ; historique consultable selon droits. | RG19,RG75 | T77 |

| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D41/RG82 : contenu figé dès soumission ; remplacement atomique dès création effective de nouvelle version en vigueur ; décision strictement avant échéance serveur. Accord historique conservé ; fin explicite bloque nouvelle décision. | RG81,RG82 | T87,T89,T90,T91 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-13,CU-14,CU-15,CU-16,CU-17,CU-18,CU-19,CU-21,CU-22 |
| EF | EF-10,EF-11,EF-12,EF-13,EF-15,EF-38,EF-39,EF-41,EF-42 |
| DA | DA-04,DA-05,DA-06 |
| DS | DS-04,DS-05,DS-06,DS-07 |
| DEC | D03,D09,D15,D19,D21,D22,D27,D28,D34,D35,D38,D40,D41 |
| CLASSES | Devis,VersionDevis,DecisionDevis,LigneDevis,ParametresAtelier,ReservationStock |

## Conventions et questions ouvertes — v0.11

D41/RG82 : contenu figé dès soumission ; remplacement atomique dès création effective de nouvelle version en vigueur ; décision strictement avant échéance serveur. Accord historique conservé ; fin explicite bloque nouvelle décision.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
