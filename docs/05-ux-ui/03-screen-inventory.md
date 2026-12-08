# 5.3 — Inventaire des écrans (proposition)

27 gabarits proposés ; pas 27 routes ni un engagement de réalisation intégrale. Les écrans WF-09 et WF-13–16/WF-20–22 constituent un workspace avec variations par rôle ; les actions sont des onglets, formulaires ou dialogues. Les priorités M/S/C sont héritées des CU ; la taille du MVP reste O11.

G = gérant ; R = réceptionniste ; T = technicien affecté ; S = gestionnaire stock ; C = client propriétaire vérifié ; V = visiteur. S en colonne priorité = Should.

| ID | Écran / vue | Rôle | CU | Priorité | Contenu / actions principales |
|---|---|---|---|---|---|
| WF-01 | Connexion | Tous | 01 | M | Identifiants, erreur, session |
| WF-02 | Inscription client | V | 02 | M | Identité et compte, rôle non sélectionnable |
| WF-03 | Vérification e-mail | C non vérifié | 03 | M | Instruction, succès, expiré/invalide ; renvoi à définir |
| WF-04 | Dashboard | G | 36,40 | M/C | 4 KPI calculés ; export facultatif |
| WF-05 | Clients | G,R | 05 | M | Recherche, CRUD sous garde historique, état vérification |
| WF-06 | Fiche client / appareils | G,R | 05,06 | M | Identité, appareils, édition autorisée, historique sous droits |
| WF-07 | Liste dossiers | G,R,T | 08,37 | M | Recherche + statut + technicien dans URL pour G/R ; T affectés seulement |
| WF-08 | Nouveau dossier | G,R | 07,09 | M | Compte actif vérifié, appareil, motif, affectation initiale |
| WF-09 | Workspace dossier | G,R,T | 08,09,11,29,38,41,42 | M/S | Progression, issue, finance, restitution, actions contextuelles |
| WF-10 | Comptes utilisateurs | G | 04 | M | Comptes internes, rôle unique, activation clients/internes |
| WF-11 | Paramètres et tarifs | G | 10,18 | M | Tarifs par catégorie, durée devis ; réservation à préciser |
| WF-12 | Mes dossiers | T | 08,37 | M | Variante WF-07, données affectées |
| WF-13 | Diagnostic | T | 12 | M | Accord en lecture, constat, investigations, finaliser |
| WF-14 | Devis / versions | G,R | 13,14,17,19,35 | M | Lignes, total, remise G seul, soumettre, nouvelle version, imprimer |
| WF-15 | Intervention | T | 20,26 | M | Planification, demande pièces, début/reprise/fin sous gardes |
| WF-16 | Tests techniques | T | 27 | M | Liste tests requis, résultat, issue ; catalogue ouvert |
| WF-17 | Références pièces | G,S | 23,25 | M/S | CRUD pièces, disponible, seuil, alerte |
| WF-18 | Pièce / mouvements | G,S | 24,25 | M/S | Physique/réservé/disponible, mouvement, coût historique |
| WF-19 | Demandes et réservations | G,S | 20,21,22 | M | Lot complet, besoins, validité, libération, sorties liées |
| WF-20 | Situation financière | G,R | 28,29,30 | M | Frais, plafond, finaliser, dette, paiement espèces exact |
| WF-21 | Corrections financières | G,R lecture autorisée | 29,31,32 | M | Rectification G seule, correction/remboursement G seul, historique distinct |
| WF-22 | Restitution | G,R | 33 | M | Préconditions, solde, confirmation remise effective |
| WF-23 | Accueil / appareils client | C | 34 | M | Appareils propres, dossiers, actions en attente |
| WF-24 | Suivi client | C | 34,39 | M/C | Progression, décisions et paiements en lecture ; notifications optionnelles |
| WF-25 | Accord diagnostic | C | 11 | M | Montant historique, consentement numérique, confirmation |
| WF-26 | Décision devis | C | 15,16 | M | Version courante, détail, échéance, acceptation/refus |
| WF-27 | Documents / reçus | C, personnel autorisé | 35 | M | Devis et reçus imprimables, accès selon droits |

CU-06 liste appareils : variante WF-06 et vue de liste candidate, à dessiner. CU-41 signalement/décision abandon et CU-42 annulation : dialogues distincts WF-09. CU-29 fin sans travaux : action distincte de finalisation financière WF-09/20. CU-02/03 : compte non vérifié ne peut entrer dans portail métier.

## Composants à mutualiser (préliminaires)

- Layout : Sidebar(role, navigation), Topbar(user), Breadcrumb(items), Outlet.
- ListPage : SearchField(value,onChange), FilterBar(filters,onChange), DataTable(columns,rows), DataState(status,error,onRetry).
- RepairWorkspace : DossierHeader(summary), StateSummary(progress,result,finance,delivery), ActionPanel(availableActions), ContextTabs(authorizedTabs), Timeline(events).
- Formulaire : Field(label,error,required), ConfirmDialog(title,description,onConfirm), MoneyDisplay(amount,currency), DocumentPreview.
- Permissions d'affichage issues de données autorisées/contrats à définir en 4.5–4.7 ; aucune logique client ne remplace policies Laravel.
- Chaque écran chargé : loading/error/empty/filled ; distinguer absence de résultats filtrés, absence initiale et accès interdit. Les props exactes, slices, routes, hooks restent phase 4.6.

## Ordre de conception proposé

Lot A : WF-01/04/05/06/07/08/09/17 (auth, KPI, deux CRUD candidats, recherche, dossier).
Lot B : WF-02/03/10/11/12/13/14/15/16/19/23/24/25/26 (parcours métier complet).
Lot C : WF-18/20/21/22/27 (stock/finance/restitution/documents).
Compléments : variantes erreurs, permissions, mobile, Should/Could si capacité. L'ordre de dessin n'est pas une répartition de développement ni une réduction du périmètre validé.
