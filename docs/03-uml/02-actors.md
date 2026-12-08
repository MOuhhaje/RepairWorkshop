# Acteurs UML — v0.11

| ID | Acteur | Objectif et limites |
|---|---|---|
| ACT01 | Gérant | Administration, supervision, tarifs, remises, utilisateurs, finances et statistiques. Annule avant/après travaux, décide abandon ; ne décide pas à la place du client. |
| ACT02 | Réceptionniste | Clients, appareils, dossiers, affectation, devis, paiement et restitution. Annule avant travaux seulement ; signale abandon sans décider ; pas de remise ni correction paiement. |
| ACT03 | Technicien | Diagnostics après accord numérique, besoins en pièces, réparations et tests. Uniquement dossiers affectés. |
| ACT04 | Gestionnaire de stock | Pièces, réservations, mouvements, retours et disponibilité. Pas d'accès général aux données financières. |
| ACT05 | Client | Accord, décision sur devis et lecture de ses propres ressources ; compte vérifié pour espace métier. |
| ACT06 | Visiteur | Inscription autonome ; aucun rôle métier ni données privées avant authentification/vérification. |
| ACT07 | Service de messagerie (envisagé) | Acheminement de vérification obligatoire et notifications facultatives. |

5 rôles métier, 6 acteurs humains concrets, 1 acteur technique envisagé. Acteurs abstraits proposés : utilisateur inscrit et personnel. Généralisation conceptuelle : les quatre rôles internes spécialisent Personnel, qui spécialise Utilisateur inscrit ; Client spécialise Utilisateur inscrit. La vue DCU-01 factorise directement les cinq rôles vers Utilisateur inscrit pour lisibilité. Aucun cumul de rôles (D23). Le terme inscrit permet aussi de représenter l'ouverture d'une session avant authentification ; les préconditions des cas protégés exigent authentification et vérification si applicable. Le visiteur et la messagerie ne spécialisent pas cet acteur.

```mermaid
flowchart BT
 G[Gérant] --> P[Personnel abstrait]
 R[Réceptionniste] --> P
 T[Technicien] --> P
 S[Gestionnaire stock] --> P
 P --> U[Utilisateur inscrit abstrait]
 C[Client] --> U
```

Les flèches de cette vue synthétique représentent des spécialisations vers le parent. La notation UML formelle (triangle vide) est utilisée dans DCU-01.

Voir [matrice des permissions v0.11](../02-requirements/08-business-policies.md). EF-02 : contrôle transversal côté serveur, jamais un contournement via un cas inclus. Les comportements automatiques déclenchés par un cas autorisé ne confèrent pas au déclencheur le droit d'exécuter directement l'opération interne.

D25/D26 : client propriétaire actif vérifié obligatoire pour nouveau dossier ; accord diagnostic et devis par le client seul. Les associations de personnel à CU-11 et CU-41 représentent uniquement communication/signalement, jamais décision.


D32–D38 : catalogue CU-01–42 et EF-01–46 inchangés en identifiants ; affectation initiale unique, diagnostic/devis logiques uniques, interventions multiples même technicien, situation créée à finalisation, INTERROMPU, détails tarifaires ouverts. Voir [modèle de classes](class-diagrams/README.md).

D39 : gérant seul active/désactive comptes clients et internes. D40 : gérant/réceptionniste constate fin explicite avant travaux ; CU-42 après début selon D24. D43 : gérant seul rectifie avant tout paiement historique et restitution/clôture. D44 : relance automatique, modalités ouvertes ; acteur système ne reçoit aucun droit humain supplémentaire.
