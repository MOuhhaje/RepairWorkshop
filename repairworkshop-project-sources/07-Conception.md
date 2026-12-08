# RepairWorkshop — 07-Conception

Git commit: `d33fc6d9be4135cebc8e4e9c4604f85e2df85416`

Original source content, grouped for project import. Relative links in the original text refer to the original repository paths.

## Original file: `docs/conception.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/conception.md)

# Gestion d’un atelier de réparation

**Document de conception — Version 0.2 — 7 décembre 2026**

## 1. Contexte et problématique du projet

Les ateliers de réparation d'appareils électroniques de petite et moyenne taille utilisent souvent des méthodes manuelles et des outils non centralisés pour gérer leurs clients, leurs appareils, leurs interventions techniques, leurs devis et leurs pièces de rechange.

Cette organisation rend difficile le suivi de l'avancement des réparations, la coordination des techniciens, le calcul précis des coûts et la conservation de l'historique des interventions.

Ces difficultés peuvent entraîner des pertes d'informations, des retards de réparation, des erreurs financières, une diminution de la productivité et une insatisfaction des clients.

Il est donc nécessaire de mettre en place un système de gestion centralisé permettant d'améliorer la traçabilité, la fiabilité et l'efficacité des opérations de l'atelier.

### 1.1 Problématique

Comment centraliser et optimiser la gestion des activités d'un atelier de réparation afin d'assurer un suivi efficace des interventions, une meilleure maîtrise des coûts et une amélioration de la qualité du service client ?

## 2. Acteurs et utilisateurs

Utilisateurs internes validés : gérant, réceptionniste, technicien et gestionnaire de stock. Le client dispose également d’un espace authentifié. Le fournisseur est une partie prenante externe ; son accès au système reste à définir.

## 3. Décisions fonctionnelles validées

| ID | Décision | Choix validé |
| --- | --- | --- |
| D01 | Domaine | Tous les appareils électroniques. |
| D02 | Rôles internes | Gérant, réceptionniste, technicien et gestionnaire de stock. |
| D03 | Autorisation de réparation | L’acceptation préalable du client est obligatoire avant toute réparation. |
| D04 | Pièces de rechange | Gestion du stock de pièces de rechange. |
| D05 | Espace client | Espace client avec authentification. |
| D06 | Paiement | Paiement intégral uniquement ; les paiements partiels ne sont pas autorisés. Cette décision remplace le choix antérieur. |

## 4. Organisation et points à confirmer

Niveau visé : intermédiaire. Travail individuel souhaité, sous réserve de l’autorisation du formateur. Les permissions détaillées, les exigences, les autres règles métier, le périmètre précis et les choix techniques restent à définir.

