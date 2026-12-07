# Phase 1 — Contexte, problématique et objectifs

Version 0.3 — 7 décembre 2026. Atelier fictif : aucune enquête réelle ni mesure de référence ne sont disponibles.

## Identification

| Élément | Description |
|---|---|
| Sujet | Gestion d’un atelier de réparation d’appareils électroniques |
| Nom proposé | RepairFlow (nom non validé ; dépôt RepairWorkshop) |
| Type | Application web de gestion |
| Cible | Atelier de petite ou moyenne taille |
| Cadre | OFPPT M204 / C12, DDWFS, 2e année |
| Méthode proposée | Agile / Scrum, à adapter à l'organisation réelle |

## Contexte et AS-IS

L'atelier réceptionne des smartphones, ordinateurs, tablettes, imprimantes et autres appareils électroniques. Il identifie les clients et les pannes, diagnostique, établit les devis, répare, teste puis restitue les appareils. L'existant supposé repose sur des registres papier, des tableurs et des appels téléphoniques, avec échanges informels entre employés.

Flux actuel supposé : dépôt → enregistrement manuel → diagnostic → devis manuel → appel au client → acceptation ou refus → réparation et tests → calcul du coût final → paiement et restitution. En cas de refus, révision du devis ou annulation et retour de l'appareil.

| ID | Difficulté supposée | Conséquence possible | Priorité proposée |
|---|---|---|---|
| P01 | Informations dispersées | Perte et duplication | Haute |
| P02 | Absence de suivi centralisé | Statut des réparations difficile à connaître | Haute |
| P03 | Calcul manuel des coûts | Erreurs de devis et pertes financières | Haute |
| P04 | Stock mal suivi | Ruptures et retards | Haute |
| P05 | Coordination informelle | Charge de travail déséquilibrée | Moyenne |
| P06 | Historique peu fiable | Difficulté à consulter les interventions précédentes | Moyenne |
| P07 | Absence d'indicateurs | Décisions difficiles | Moyenne |
| P08 | Communication inefficace | Insatisfaction des clients | Moyenne |

Causes racines supposées : processus manuels, informations décentralisées et absence de workflows structurés. Problème central : gestion inefficace des opérations et informations de réparation. Effets : retards, erreurs financières, insatisfaction.

## Problématique

Comment centraliser et optimiser les activités d'un atelier de réparation d'appareils électroniques afin d'améliorer la traçabilité des interventions, la gestion des ressources, la maîtrise des coûts et la qualité du service client ?

## Vision

Concevoir une application web centralisant les clients, appareils, diagnostics, interventions, devis, pièces et paiements, depuis la réception jusqu'à la restitution, avec un espace client permettant de suivre ses réparations et de décider de l'acceptation de ses devis.

## Objectif général

Améliorer l'efficacité opérationnelle par la centralisation, la structuration et l'automatisation des processus de gestion.

| ID | Objectif spécifique |
|---|---|
| OBJ01 | Centraliser les informations métier. |
| OBJ02 | Assurer la traçabilité des réparations. |
| OBJ03 | Optimiser la coordination du personnel. |
| OBJ04 | Automatiser le calcul des devis. |
| OBJ05 | Maîtriser le stock de pièces de rechange. |
| OBJ06 | Sécuriser la gestion des paiements. |
| OBJ07 | Améliorer la communication avec les clients. |
| OBJ08 | Faciliter la prise de décision grâce aux statistiques. |
| OBJ09 | Réduire les erreurs et tâches manuelles. |

## Situation cible

| AS-IS | TO-BE |
|---|---|
| Données dispersées | Informations centralisées |
| Suivi manuel | Cycle de réparation structuré |
| Affectation informelle | Responsabilités traçables |
| Calcul manuel | Devis calculés |
| Stock manuel | Mouvements et quantités suivis |
| Historique difficile à consulter | Historique accessible |
| Rapports manuels | Indicateurs calculés |
| Accès non contrôlés | Authentification et permissions |

Les objectifs chiffrés nécessitent des données initiales ; aucun gain financier ou temporel réel n'est affirmé.
