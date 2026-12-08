# 5.1 — Architecture de l'information (proposition UX v0.1)

Base : [exigences v0.11](../02-requirements/01-functional-requirements.md), [permissions](../02-requirements/08-business-policies.md), [modules v0.14](../04-architecture/06-module-catalog.md), [domaines BD](../04-architecture/database-design/03-domaines-enumerations.md). Les propositions UX ne changent ni D01–D45 ni les droits métier.

## Principes

- Une SPA ; trois layouts logiques proposés : AuthLayout, StaffLayout, CustomerLayout.
- Quatre rôles internes partagent la structure, pas les droits ni les données ; le rôle unique provient de la session.
- Espace client indépendant, priorité mobile ; aucun accès aux anciennes fiches non liées ni aux autres clients.
- Le dossier est le point de coordination ; diagnostic, devis, interventions, tests, finance et restitution sont des vues contextualisées, pas des CRUD indépendants.
- Libellés français ; dates et montants lisibles (MAD à deux décimales) ; heure de référence et format exact ouverts O12/4.5.
- Les URL sont des hypothèses UX, pas des contrats validés de phase 4.6. Utiliser les identifiants publics ULID pour les ressources, jamais les BIGINT internes.

## Sitemap logique

```mermaid
flowchart TD
 A[RepairFlow] --> B[Authentification]
 A --> C[Back office]
 A --> D[Espace client vérifié]
 B --> B1[Connexion]
 B --> B2[Inscription client]
 B --> B3[Vérification e-mail]
 C --> C1[Tableau de bord gérant]
 C --> C2[Clients et appareils]
 C --> C3[Dossiers / mes dossiers]
 C --> C4[Stock et demandes]
 C --> C5[Utilisateurs]
 C --> C6[Paramètres]
 C3 --> E[Workspace dossier]
 E --> E1[Résumé et affectation]
 E --> E2[Diagnostic et accord]
 E --> E3[Devis et versions]
 E --> E4[Pièces, interventions et tests]
 E --> E5[Finance et restitution]
 E --> E6[Historique autorisé]
 D --> D1[Accueil et appareils]
 D --> D2[Mes réparations]
 D2 --> D3[Accord diagnostic et devis]
 D2 --> D4[Documents et paiement en lecture]
```

## Navigation par rôle

| Rôle | Accueil proposé | Navigation principale | Périmètre |
|---|---|---|---|
| GERANT | Tableau de bord | Tableau de bord, Clients, Appareils, Dossiers, Stock, Utilisateurs, Paramètres | Tous dossiers ; administration, devis, finance, stock, décision abandon ; pas d'acte technique ni d'accord propriétaire |
| RECEPTIONNISTE | Dossiers | Dossiers, Clients, Appareils | Réception, affectation initiale, communication tarif, devis sans remise gérant, finalisation/encaissement/restitution ; annulation avant début uniquement |
| TECHNICIEN | Mes dossiers | Mes dossiers | Dossiers affectés uniquement ; diagnostic, demandes, interventions, tests ; aucun accord client ni opération financière |
| GESTIONNAIRE_STOCK | Demandes de pièces | Pièces, Demandes, Réservations, Mouvements | Données nécessaires aux pièces seulement ; aucune donnée financière privée ni accès général au dossier |
| CLIENT | Accueil | Mes appareils, Mes réparations, Mes devis, Mes documents | Ressources propres vérifiées ; décisions numériques, consultation ; paiement sur place uniquement |

Navigation contextuelle : fil d'Ariane, retour à liste conservant recherche et filtres, onglets du dossier visibles selon droit de lecture (à préciser en 4.7). Déconnexion pour tous. Un lien direct ne contourne jamais les contrôles serveur. Le dashboard global n'est pas exposé aux autres rôles.

## Routes candidates

| Vue | URL indicative | Accès |
|---|---|---|
| Connexion | /login | Public |
| Inscription | /register | Public |
| Vérification | /verify-email | Parcours compte client ; lien exact à définir |
| Dashboard | /app/dashboard | Gérant |
| Clients | /app/clients | Gérant, réception |
| Fiche client | /app/clients/:clientId | Gérant, réception |
| Appareils | /app/devices | Gérant, réception |
| Dossiers | /app/repairs | Gérant, réception, technicien (filtré par serveur sur affectation) |
| Nouveau dossier | /app/repairs/new | Gérant, réception |
| Workspace | /app/repairs/:repairId | Gérant, réception, technicien affecté, onglets selon droits |
| Stock | /app/stock/parts | Gérant, stock |
| Pièce | /app/stock/parts/:partId | Gérant, stock |
| Demandes/réservations/mouvements | /app/stock/requests ; /app/stock/reservations ; /app/stock/movements | Gérant, stock |
| Utilisateurs | /app/users | Gérant |
| Paramètres | /app/settings | Gérant |
| Accueil client | /portal | Client actif vérifié |
| Appareils client | /portal/devices | Propriétaire |
| Dossiers client | /portal/repairs | Propriétaire |
| Suivi client | /portal/repairs/:repairId | Propriétaire |
| Devis/documents | /portal/quotes ; /portal/documents | Propriétaire |
| Erreurs | /403 ; * | Selon situation |

Exemple de recherche combinable (CT-18/EF-26) : /app/repairs?q=ecran&status=ATTENTE_PIECES&technician=<ulid>. Pour technicien, ne pas proposer de recherche sur d'autres techniciens ; conserver les restrictions serveur. Les filtres statut et technicien restent combinables pour personnel autorisé (gérant/réception). Noms de paramètres et structure imbriquée à confirmer en 4.6.

## Responsive et états

Desktop : sidebar, barre haute, contenu et actions contextuelles. Mobile : menu repliable, liste/cartes et actions lisibles, tableaux à défilement local si nécessaire ; aucune perte de fonctionnalité principale. Cibles proposées 360/768/1440 px (ENF-10). Tous écrans de données : chargement, erreur avec réessai de lecture, vide, rempli. Aucune confirmation fictive en cas d'erreur réseau ; écriture incertaine : relecture/rapprochement avant réessai.

## Points ouverts

Droits fins de lecture et documents, derniers gérants, changement e-mail, durée de lien, pagination/sélecteurs, KPI, routes finales, remises/frais, réservations, catalogue des tests et MVP O11. Pas de nouvelle décision implicite.
