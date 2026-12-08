# DET-05 — Intervention

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Les cinq valeurs EtatIntervention du modèle ; une intervention planifiée ne signifie pas début effectif. Les interventions multiples partagent une seule affectation.

![DET-05](DET-05.svg)

[Source PlantUML](DET-05.puml) · [SVG](DET-05.svg)

## États

| État | Signification |
| --- | --- |
| PLANIFIEE | Version acceptée applicable, intervention prévue, debutLe absent ; sorties possibles sous gardes. |
| EN_COURS | Travaux effectivement commencés. |
| SUSPENDUE | Travaux temporairement bloqués ; début historique conservé s'il existe. |
| TERMINEE | Travaux de cette intervention terminés, tests séparés ; ne signifie pas SUCCES du dossier. |
| ARRETEE | Intervention définitivement arrêtée ; historique conservé. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-05-T01 | I | PLANIFIEE | planifier | dossier admissible, version acceptée, technicien unique actif affecté | Créer intervention liée à dossier/version/affectation ; aucun debutLe | RG09,RG11,RG74,RG76 | T78,T79,T85 |
| DET-05-T02 | PLANIFIEE | PLANIFIEE | sortirPieces | stock autorisé, réservation valide, remise réelle admissible ; réserve valide selon D44 | Tracer sortie liée ; debutLe reste absent | RG22,RG23,RG76,RG83,RG85,RG86 | T13,T78,T92,T97,T99 |
| DET-05-T03 | PLANIFIEE | EN_COURS | demarrer | technicien unique actif, diagnostic réalisé, accord applicable, pièces requises, dossier non annulé/clos ; réserve requise valide | Fixer début effectif ; journaliser avancement ; contrôle concurrent annulation | RG09,RG11,RG23,RG63,RG74,RG76,RG83,RG85,RG86 | T01,T69,T78,T85,T92,T97,T99 |
| DET-05-T04 | PLANIFIEE | SUSPENDUE | bloquer | autorisation devenue inapplicable ou technicien indisponible ; dossier ouvert | Bloquer démarrage, conserver absence de début | RG18,RG74,RG76 | T26,T85 |
| DET-05-T05 | EN_COURS | EN_COURS | enregistrerTravaux | même technicien actif, travaux toujours autorisés | Tracer observations et opérations ; pas de consommation séparée | RG23,RG70,RG74,RG76 | T66,T79 |
| DET-05-T06 | EN_COURS | SUSPENDUE | suspendre | nouveau besoin hors accord ou indisponibilité ou obstacle admissible | Arrêter travaux concernés ; préserver debutLe et sorties | RG18,RG37,RG74,RG76 | T26,T85 |
| DET-05-T07 | SUSPENDUE | EN_COURS | reprendre | même version encore applicable, même technicien actif, accord et pièces requis, dossier admissible ; réserve requise valide | Reprendre même intervention suspendue ; préserver premier début, jamais rouvrir terminée | RG11,RG74,RG76,RG83,RG85,RG86 | T26,T78,T85,T92,T97,T99 |
| DET-05-T08 | SUSPENDUE | PLANIFIEE | retablirAvantDebut | debutLe absent, même version et affectation, reprise de planification autorisée | Rendre planifiable sans début implicite | RG23,RG74,RG76 | T78,T85 |
| DET-05-T09 | EN_COURS | TERMINEE | terminerTravaux | travaux de cette intervention effectivement terminés, technicien unique actif | Dater fin ; tests nécessaires contrôlés séparément | RG12,RG36,RG76 | T08,T79 |
| DET-05-T10 | PLANIFIEE | ARRETEE | arreter | annulation admissible OU intervention remplacée devenue inutile | Tracer arrêt et libérer non-sorti inutile selon événement ; conserver sorties | RG35,RG51,RG64,RG76 | T57,T79 |
| DET-05-T11 | EN_COURS | ARRETEE | arreter | annulation autorisée gérant après début ou fin de travaux concernés autorisée | Tracer arrêt et historique ; résultat dossier selon D37 | RG63,RG64,RG78 | T58,T82 |
| DET-05-T12 | SUSPENDUE | ARRETEE | arreter | annulation admissible OU nouvelle autorisation nécessite autre intervention | Conserver ancienne intervention et coûts ; nouvelle intervention séparée seulement si autorisée | RG18,RG64,RG76,RG78 | T26,T79,T82 |
| DET-05-T13 | TERMINEE | TERMINEE | enregistrerTest | dossier admissible, technicien unique actif, tests autorisés | Tracer TestTechnique ; reprise des travaux éventuelle dans une nouvelle intervention | RG12,RG36,RG76,RG83,RG85,RG86 | T08,T31,T92,T97,T99 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| PLANIFIEE → EN_COURS sans autorisation/diagnostic/pièces nécessaires | Refus ; aucune date de début créée. | RG09,RG11,RG37 | T01,T78 |
| Sortie → début effectif implicite | Interdit ; planifiée peut recevoir pièces. | RG23,RG76 | T78 |
| ARRETEE → EN_COURS ou PLANIFIEE | Refus ; pas de reprise de l'ancienne intervention arrêtée. | RG35,RG76 | T59 |
| SUSPENDUE → reprise sous version devenue inapplicable | Refus ; nouvelle autorisation et intervention si nécessaire. | RG18,RG76 | T26,T79 |
| Intervention → changement technicien | Refus ; affectation unique dossier. | RG74,RG76 | T75,T85 |
| TERMINEE → SUCCES automatique | Refus ; tests nécessaires validés requis. | RG12 | T08 |

| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D42/RG83 : TERMINEE et ARRETEE non réouvrables ; tests sur terminée sans rouvrir travaux ; nouvelle intervention pour reprise admissible, même technicien. Reprise suspendue sous gardes. D44 : réserve requise valide. | RG83,RG85,RG86 | T92,T97,T99 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-09,CU-17,CU-24,CU-26,CU-27,CU-42 |
| EF | EF-07,EF-13,EF-14,EF-15,EF-16,EF-18,EF-45,EF-46 |
| DA | DA-05,DA-06,DA-07,DA-10 |
| DS | DS-06,DS-07,DS-08,DS-12 |
| DEC | D03,D09,D10,D24,D28,D30,D33,D35,D37,D42,D44 |
| CLASSES | Intervention,AffectationTechnicien,VersionDevis,TestTechnique,DossierReparation,MouvementStock |

## Conventions et questions ouvertes — v0.11

D42/RG83 : TERMINEE et ARRETEE non réouvrables ; tests sur terminée sans rouvrir travaux ; nouvelle intervention pour reprise admissible, même technicien. Reprise suspendue sous gardes. D44 : réserve requise valide.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
