# Diagramme de contexte — v0.7

Référentiel métier : [v0.7](../02-requirements/00-decisions-regles-metier.md), D01–D31. Le système étudié est RepairWorkshop dans son ensemble (application web), indépendamment des composants internes React, Laravel et base de données.

```mermaid
flowchart TB
 G[Gérant] <-->|Configuration, annulation, abandon et pilotage| RW[RepairWorkshop]
 R[Réceptionniste] <-->|Dossiers, annulation avant travaux, devis, encaissements, restitution| RW
 T[Technicien] <-->|Diagnostic, pièces, travaux et tests| RW
 S[Gestionnaire de stock] <-->|Réservations et mouvements| RW
 C[Client] <-->|Accords, suivi et documents| RW
 V[Visiteur] <-->|Inscription et vérification| RW
 RW <-.->|E-mails et résultat éventuel| M[Service de messagerie envisagé]
```

| Acteur | Entrées | Sorties |
|---|---|---|
| Gérant | Paramètres, utilisateurs, tarifs, décisions | Statistiques, dossiers et données de gestion |
| Réceptionniste | Fiches, appareils, devis, paiements | Dossiers, montants dus, reçus |
| Technicien | Diagnostic, besoins, tests | Dossiers affectés, accord devis, disponibilité |
| Gestionnaire de stock | Entrées, sorties, retours, réservations | Demandes, disponibilités, alertes |
| Client | Accord diagnostic, acceptation/refus | Suivi, devis, montants, reçus |
| Visiteur | Données d'inscription | Confirmation, vérification e-mail |
| Messagerie externe envisagée | Résultat éventuel d'envoi | Demandes d'envoi |

## Frontière

Interne : comptes, administration, réception, diagnostic, devis, interventions, stock (réservation, sortie, CUMP), finance (espèces intégrales, corrections), restitution, espace client et pilotage. Externe/hors MVP : paiement en ligne, carte/virement, acomptes, comptabilité générale, TVA automatique, multi-ateliers, application native, multi-rôles et rattachement historique. Le fournisseur est partie prenante mais pas acteur direct faute de compte/interface prévue. La messagerie externe est une hypothèse d'intégration, pas un fournisseur choisi.

Ce diagramme de contexte est une vue fonctionnelle en boîte noire, pas un diagramme d'architecture ni un diagramme de cas d'utilisation normatif.

D25 : compte client vérifié obligatoire avant tout nouveau dossier. D26 : accord diagnostic numérique du propriétaire. D24/D31 : annulation et abandon distincts de restitution ; seuls rôles autorisés selon phase.
