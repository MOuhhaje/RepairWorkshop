# Décisions métier, acteurs et processus

> **Instantané v0.3 :** les décisions D07–D14 et les règles en vigueur sont consolidées dans [le référentiel v0.4](../02-requirements/00-decisions-regles-metier.md). Les [arbitrages ouverts actuels](../02-requirements/07-mvp-scope.md) remplacent les anciennes questions résolues ci-dessous.

## Décisions validées

| ID | Choix |
|---|---|
| D01 | Tous les appareils électroniques. |
| D02 | Gérant, réceptionniste, technicien et gestionnaire de stock. |
| D03 | Acceptation du devis par le client obligatoire avant réparation. |
| D04 | Gestion du stock de pièces. |
| D05 | Espace client authentifié. |
| D06 | Paiement intégral en une seule fois ; aucun acompte ni paiement partiel. Cette décision remplace le choix antérieur. |

## Acteurs et responsabilités proposées

| Acteur | Responsabilités |
|---|---|
| Gérant | Administration, supervision, personnel, statistiques. |
| Réceptionniste | Clients, appareils, dossiers, devis, paiements et restitution. |
| Technicien | Diagnostics, demandes de pièces, interventions et tests. |
| Gestionnaire de stock | Pièces, approvisionnement, entrées, sorties et disponibilités. |
| Client | Consultation de ses données, suivi, acceptation/refus des devis et consultation du paiement. |
| Fournisseur | Partie prenante externe ; fournit des pièces. Aucun compte fournisseur prévu à ce stade. |

Le gérant est le décideur principal ; les trois autres employés sont des utilisateurs opérationnels. Le client est un bénéficiaire et un acteur authentifié. La classification pouvoir/intérêt précise reste hypothétique.

## Matrice de permissions proposée

| Opération | Gérant | Réception | Technicien | Stock | Client |
|---|:---:|:---:|:---:|:---:|:---:|
| Gérer les utilisateurs | ✓ | — | — | — | — |
| Gérer clients et appareils | ✓ | ✓ | — | — | — |
| Créer un dossier | ✓ | ✓ | — | — | — |
| Affecter un technicien | ✓ | ✓ | — | — | — |
| Diagnostiquer | — | — | ✓ | — | — |
| Établir un devis | ✓ | ✓ | — | — | — |
| Accepter/refuser son devis | — | — | — | — | ✓ |
| Réparer | — | — | ✓ | — | — |
| Demander des pièces | — | — | ✓ | — | — |
| Gérer pièces et mouvements | ✓ | — | — | ✓ | — |
| Valider les tests | — | — | ✓ | — | — |
| Enregistrer un paiement | ✓ | ✓ | — | — | — |
| Restituer un appareil | ✓ | ✓ | — | — | — |
| Consulter ses réparations | — | — | — | — | ✓ |
| Consulter les statistiques globales | ✓ | — | — | — | — |

Les lectures nécessaires à chaque rôle et le périmètre des dossiers affectés seront précisés en phase 2.

## Processus cible (TO-BE)

```mermaid
flowchart TD
 A[Réception et création du dossier] --> B[Affectation du technicien]
 B --> C[Diagnostic]
 C --> D[Établissement et soumission du devis]
 D --> E{Décision du client}
 E -->|Refus| F[Révision ou annulation]
 F -->|Révision| D
 E -->|Acceptation| G{Pièces disponibles ou non nécessaires ?}
 G -->|Non| H[Attente des pièces]
 H --> G
 G -->|Oui| I[Réparation]
 I --> J[Tests techniques]
 J -->|Échec| K[Reprise ou traitement de l'échec]
 K -->|Reprise| I
 J -->|Succès| L[Paiement intégral]
 L --> M{Paiement confirmé ?}
 M -->|Non| N[Attente du paiement]
 N --> L
 M -->|Oui| O[Restitution et clôture]
```

Scénario nominal : réceptionniste ouvre le dossier, gérant/réceptionniste affecte, technicien diagnostique, gérant/réceptionniste établit le devis, client accepte, gestionnaire de stock traite les pièces, technicien répare et teste, réceptionniste enregistre le paiement et restitue l'appareil. Le client suit son dossier dans son espace.

## Cycles de vie proposés

```mermaid
stateDiagram-v2
 [*] --> RECEIVED
 RECEIVED --> DIAGNOSING
 DIAGNOSING --> AWAITING_APPROVAL
 AWAITING_APPROVAL --> APPROVED
 AWAITING_APPROVAL --> REJECTED
 REJECTED --> AWAITING_APPROVAL: nouveau devis
 REJECTED --> CANCELLED
 APPROVED --> WAITING_PARTS
 WAITING_PARTS --> IN_PROGRESS
 APPROVED --> IN_PROGRESS
 IN_PROGRESS --> TESTING
 TESTING --> IN_PROGRESS: reprise
 TESTING --> FAILED
 TESTING --> REPAIRED
 REPAIRED --> DELIVERED: paiement intégral confirmé
 DELIVERED --> [*]
```

Les transitions d'annulation et de retour en attente d'acceptation après modification du devis restent à préciser. Les statuts FAILED et CANCELLED ne définissent pas à eux seuls les conditions de restitution.

- Devis : DRAFT → SUBMITTED → ACCEPTED ou REJECTED ; un devis accepté peut être REPLACED par une nouvelle version soumise à approbation.
- Paiement : UNPAID → PAID ; annulation tracée possible selon des conditions à préciser. Aucun statut PARTIALLY_PAID.
- Le statut de paiement est indépendant de celui de la réparation.

Voir [les règles de gestion](03-regles-gestion.md).
