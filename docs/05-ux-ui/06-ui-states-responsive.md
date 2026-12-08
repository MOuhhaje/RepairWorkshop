# 5.5 — Contrat UI et responsive (proposition v0.4)

Sources : [ENF-10–14](../02-requirements/02-non-functional-requirements.md), CT-16, CT-18, [invariants](../03-uml/state-diagrams/02-invariants-et-arbitrages.md), [D38-A–F](../04-architecture/backend-design/06-arbitrages-D38.md). Pas de contrat API ni de props définitives.

## Planches représentatives

![Mobile : connexion, dossiers, devis](wireframes/WF-mobile-exemples.svg)

![Quatre états de liste](wireframes/WF-etats-liste.svg)

Trois variantes mobiles (360 px), quatre états d'une liste, exemples statiques uniquement ; les variantes des 27 écrans ne sont pas toutes dessinées. Ni test de navigateur ni contrôle clavier exécuté.

## États communs

| État | Comportement |
|---|---|
| Loading | Skeleton sur listes/détails ; conserver emplacement ; annoncer attente ; aucune donnée fictive |
| Error | Message lisible, retry de lecture ; conserver filtres ; distinguer erreur métier et indisponibilité réseau |
| Empty initial | Expliquer absence de données ; action de création seulement si autorisée |
| Empty filtered | Conserver critères et proposer réinitialisation ; ne pas conclure à absence globale |
| Filled | Données réelles, actions contextualisées et libellés accessibles |
| Mutation pending | Empêcher double soumission ; ne pas déclarer succès avant réponse |
| Refus métier | Motif et correction possible ; préserver saisie non sensible ; aucun changement optimiste irréversible |
| Conflit / réponse incertaine | Relire l'état autorisé, rapprocher le fait physique (espèces, sortie, restitution) avant réessai |
| Session / accès | Session expirée : reconnexion ; 403/404 selon futur contrat ; pas de fuite de ressource |

Auth WF-01–03 : formulaire prêt, attente, erreur, résultat/session/vérification ; pas de faux tableau vide. Détails : vide pour sous-liste, absence ressource distincte. Les quatre états requis s'appliquent aux écrans qui chargent des données.

## Responsive

| Largeur cible | Règle proposée |
|---|---|
| 360 px | Menu repliable, colonne unique, cartes de liste, champs pleine largeur, actions 44 px, pas de défilement global horizontal |
| 768 px | Navigation repliable, grille 1–2 colonnes, tableau défilable localement si nécessaire |
| 1440 px | Sidebar + contenu, cartes KPI en grille, tableaux, panneau contextuel |

Portail client prioritaire mobile ; devis lisible avant décision, actions distinctes, document imprimable indépendant de l'écran. Ne pas masquer les contraintes ni remplacer un libellé par la seule couleur. Focus visible, ordre clavier logique, labels, messages associés, retour focus après dialogue, contraste WCAG AA à tester ; annoncer erreur/succès sans dépendre uniquement du visuel.

## Variantes critiques restant à dessiner

| Famille | Écrans | Variantes |
|---|---|---|
| Auth | 01–03 | Lien invalide/expiré, compte inactif, session expirée |
| CRUD | 05–06,10,17 | Création/modification, suppression interdite, activation/désactivation G |
| Dossier | 07–09,12 | Recherche sans résultat, client non vérifié, affectation, annulation/fin/abandon, G/T |
| Technique | 13–16 | Diagnostic sans accord, devis figé/révision, garde démarrage, tests requis |
| Stock | 18–19 | Lot complet/insuffisant, réserve invalide, mouvement et retour/perte |
| Finance | 20–22 | Non finalisé, zéro, frais/plafond, rectification et correction, restitution refusée |
| Portail | 23–27 | Vide, décisions confirmées/expirées, document absent et reçu corrigé |

Les données restent fictives, les contrôles serveur sont obligatoires, les composants et stratégie de chargement définitifs relèvent de 4.5–4.7. [Revue UX](04-ux-validation.md).
