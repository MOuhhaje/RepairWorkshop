# Catalogue des cas d'utilisation — v0.11

42 cas : 37 M, 3 S, 2 C. CU-01–41 conservés ; CU-42 ajouté à DCU-02. AUX-01–19 conservés, AUX-20 contrôle l'annulation ; les AUX sont des comportements auxiliaires, pas de nouveaux objectifs utilisateur.

## 01 — Authentification et administration

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-01 | Ouvrir et fermer une session | Tous les utilisateurs inscrits | M |
| CU-02 | S'inscrire | Visiteur | M |
| CU-03 | Vérifier son adresse e-mail | Client inscrit | M |
| CU-04 | Gérer les comptes internes et l'activation des comptes clients | Gérant | M |

## 02 — Clients, appareils, réception et annulation

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-05 | Gérer les fiches clients | Gérant, réceptionniste | M |
| CU-06 | Gérer les appareils | Gérant, réceptionniste | M |
| CU-07 | Ouvrir un dossier de réparation | Gérant, réceptionniste | M |
| CU-08 | Consulter les dossiers de réparation | Gérant, réceptionniste, technicien affecté | M |
| CU-09 | Affecter un technicien | Gérant, réceptionniste | M |
| CU-42 | Annuler un dossier de réparation | Gérant et réceptionniste avant travaux ; gérant seul après démarrage | M |

## 03 — Diagnostics et tarification

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-10 | Configurer les tarifs du diagnostic | Gérant | M |
| CU-11 | Enregistrer l'accord préalable au diagnostic | Client vérifié propriétaire ; gérant/réceptionniste pour communication seulement | M |
| CU-12 | Réaliser et enregistrer un diagnostic | Technicien affecté | M |

## 04 — Gestion des devis

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-13 | Établir un devis | Gérant, réceptionniste | M |
| CU-14 | Soumettre un devis | Gérant, réceptionniste | M |
| CU-15 | Accepter un devis | Client | M |
| CU-16 | Refuser un devis | Client | M |
| CU-17 | Réviser un devis | Gérant, réceptionniste | M |
| CU-18 | Configurer la durée de validité des devis | Gérant | M |
| CU-19 | Appliquer une remise | Gérant | M |

## 05 — Stock et réservations

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-20 | Demander des pièces de rechange | Technicien | M |
| CU-21 | Traiter les réservations de pièces | Gérant, gestionnaire de stock ; déclenchement automatique | M |
| CU-22 | Libérer des réservations | Gérant, gestionnaire de stock ; déclenchement automatique | M |
| CU-23 | Gérer les références des pièces | Gérant, gestionnaire de stock | M |
| CU-24 | Enregistrer un mouvement de stock | Gérant, gestionnaire de stock | M |
| CU-25 | Consulter les alertes de stock faible | Gérant, gestionnaire de stock | S |

## 06 — Interventions techniques

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-26 | Réaliser et suivre une intervention | Technicien affecté | M |
| CU-27 | Effectuer et enregistrer les tests techniques | Technicien affecté | M |

## 07 — Gestion financière et restitution

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-28 | Enregistrer les frais réellement engagés | Gérant, réceptionniste | M |
| CU-29 | Finaliser ou rectifier le montant dû | Gérant/réceptionniste (finalisation) ; gérant seul (rectification) | M |
| CU-30 | Enregistrer un paiement intégral en espèces | Gérant, réceptionniste | M |
| CU-31 | Corriger un paiement ou enregistrer un remboursement intégral | Gérant | M |
| CU-32 | Consulter l'historique des corrections financières | Gérant, réceptionniste en lecture | M |
| CU-33 | Restituer un appareil et clôturer son dossier | Gérant, réceptionniste | M |

## 08 — Espace client et pilotage

| ID | Cas d'utilisation | Acteurs | Priorité |
| --- | --- | --- | --- |
| CU-34 | Consulter son espace client | Client vérifié | M |
| CU-35 | Consulter et imprimer les devis et reçus | Personnel autorisé, client propriétaire | M |
| CU-36 | Consulter le tableau de bord | Gérant | M |
| CU-37 | Rechercher et filtrer les dossiers | Personnel autorisé | M |
| CU-38 | Consulter les historiques | Personnel autorisé | S |
| CU-39 | Recevoir des notifications métier | Destinataires autorisés, service de messagerie envisagé | C |
| CU-40 | Exporter les données | Gérant | C |
| CU-41 | Traiter un dossier abandonné | Gérant (décision), réceptionniste (signalement seulement) | S |

## Contraintes générales

EF-02 transversal ; rôle, ressource et phase vérifiés côté serveur. CU-07 requiert compte client vérifié, CU-11 accord numérique propriétaire uniquement, CU-42 permissions selon démarrage. CU-41 décision gérant, signalement réceptionniste, restitution CU-33. D30 : pas de CU de consommation séparée ; calcul présumé dans CU-24. Voir [spécifications](use-case-specifications/README.md).


D32–D38 : catalogue CU-01–42 et EF-01–46 inchangés en identifiants ; affectation initiale unique, diagnostic/devis logiques uniques, interventions multiples même technicien, situation créée à finalisation, INTERROMPU, détails tarifaires ouverts. Voir [modèle de classes](class-diagrams/README.md).


D39–D45 : 42 CU inchangés en identifiants ; CU-04 étendu à activation/désactivation des clients ; CU-29 étendu à fin explicite préalable avant travaux et rectification distincte par gérant. Voir [spécifications](use-case-specifications/README.md) et [DET](state-diagrams/README.md).
