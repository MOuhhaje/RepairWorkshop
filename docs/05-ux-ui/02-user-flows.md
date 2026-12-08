# 5.2 — Parcours utilisateurs (propositions)

Référence : CU-01–42, EF-01–46, D01–45, DET-01–08. Les étapes décrivent le parcours UX, pas un nouveau cycle métier.

## Parcours principal inter-rôles

```mermaid
flowchart TD
 A[Client : inscription et vérification] --> B[Réception : client actif vérifié, appareil, dossier]
 B --> C[Affectation initiale unique et communication du tarif]
 C --> D{Client : accord numérique diagnostic ?}
 D -->|Oui| E[Technicien affecté : diagnostic]
 D -->|Refus / renoncement admissible| F[Fin explicite avant travaux]
 E --> G{Réparation pertinente ?}
 G -->|Oui| H[Réception / gérant : devis soumis]
 G -->|Non| F
 H --> I{Client : décision avant échéance}
 I -->|Refus / expiration| J[Révision ou fin admissible]
 J -->|Révision| H
 J -->|Fin avant travaux| F
 I -->|Accord| K{Réservation complète possible ?}
 K -->|Non| L[Attente pièces ; accord conservé]
 L --> K
 K -->|Oui / aucun besoin| M[Planifier intervention ; sortie autorisée si requise]
 M --> N[Technicien : démarrage effectif sous gardes]
 N --> O[Travaux puis tests]
 O --> P{Issue technique}
 P -->|Tous tests requis réussis| Q[Succès]
 P -->|Reprise admissible| M
 P -->|Échec définitif| R[Échec établi]
 F --> S[Finaliser montant dû]
 Q --> S
 R --> S
 S --> T{Solde exigible}
 T -->|Positif| U[Paiement intégral en espèces]
 T -->|Nul| V[Restitution sous gardes]
 U --> V
 V --> W[Clôture et reçu si encaissement]
```

Après début effectif, arrêt définitif uniquement par annulation CU-42 (gérant), distinct de fin sans travaux. Le schéma nominal n'est pas exhaustif ; révision/suspension après début et corrections suivent les gardes DET.

## Parcours par rôle

| ID | Acteur / objectif | Étapes UX | Alternatives / refus | CU |
|---|---|---|---|---|
| UF-01 | Visiteur/client : accès | Inscription → instruction e-mail → vérification → session et portail | Lien expiré/invalide, compte inactif, e-mail déjà utilisé ; renvoi à préciser | 01–03 |
| UF-02 | Gérant/réception : réception | Rechercher fiche → vérifier propriétaire actif vérifié → choisir/créer appareil autorisé → dossier → affecter une fois → communiquer tarif | Ancienne fiche non liée, dossier actif déjà présent, technicien inactif ou déjà différent | 05–11 |
| UF-03 | Client : accord diagnostic | Mes réparations → détail tarif historique/conditions → consentement explicite → confirmation serveur | Refus/renoncement selon règle ; aucun accord par personnel, aucune action après fin explicite | 11 |
| UF-04 | Technicien : diagnostic | Mes dossiers → vérifier accord → ouvrir diagnostic → investigations → finaliser | Accord absent, compte inactif, dossier non affecté ; pas de double diagnostic facturable | 12 |
| UF-05 | Gérant/réception : devis | Dossier → brouillon → lignes et total → remise gérant seul → soumettre → historique en lecture ; nouvelle version si modification | Diagnostic absent, modification directe d'un soumis, dossier inadmissible ; remises D38 ouvertes | 13–14,17,19 |
| UF-06 | Client : décision devis | Détail version courante → vérifier lignes/total/échéance → accepter/refuser → résultat serveur | Expiré, remplacé, déjà décidé, compte inactif ; accord conservé si manque de pièces | 15–16 |
| UF-07 | Stock/gérant : pièces | Demandes → besoins par référence → disponibilité physique/réservée/disponible → réserve complète → sortie réelle liée à intervention → retour/perte le cas échéant | Pas de partielle, réserve expirée, quantité excessive ; perte déjà sortie sans deuxième décrément | 20–25 |
| UF-08 | Technicien : intervention | Dossier → planification → contrôle des gardes → début explicite → travaux → terminer → tests → issue | Suspendre si obstacle ; reprise suspendue sous gardes, nouvelle intervention si terminée ; même technicien ; tous tests requis validés | 26–27 |
| UF-09 | Gérant/réception : finance | Fin admissible/issue établie → frais autorisés et plafond → finaliser → afficher dette → confirmer espèces réellement reçues pour montant exact | Absence de situation distincte de zéro, pas d'acompte, dépassement refusé ; pas de confirmation fictive | 28–30 |
| UF-10 | Gérant : rectification/correction | Situation → rectifier avant tout paiement historique/restitution avec motif/preuve ; ou historique paiement → correction distincte → motif/décision dette → confirmer | Pas de rectification tardive, pas de remboursement double, pas de réouverture technique | 29,31–32 |
| UF-11 | Gérant/réception : restitution | Dossier → vérifier situation créée, solde nul, issue connue, tests si succès → précontrôle → confirmer remise effective → clôturer | Dette, situation absente, tests requis non validés, restitution déjà effectuée | 33 |
| UF-12 | Client : suivi | Accueil → appareil/dossier propre → progression → devis/accord → paiement en lecture et documents autorisés | Aucun paiement en ligne ; aucune visibilité inter-clients | 34–35 |
| UF-13 | Gérant : pilotage/admin | Dashboard 4 KPI → liste filtrée ; utilisateurs internes, activation/désactivation, tarifs/durées | Pas de statistiques globales pour autres rôles ; protection dernier gérant ouverte | 04,10,18,36–38 |
| UF-14 | Personnel autorisé : exception | Dossier → fin sans travaux admissible OU annulation selon début effectif ; signalement abandon, décision gérant distincte | Annulation après succès/clôture refusée ; aucune restitution implicite ; aucune destruction/vente automatique | 29,41–42 |

CU-39 notifications et CU-40 export : Could, pas de parcours obligatoire. Vérification e-mail reste obligatoire. CU-25,38,41 sont Should ; priorisation finale O11.

## Interaction et erreurs

- Si une action est interdite au rôle : ne pas l'exposer ; si l'action appartient au rôle mais précondition manquante : expliquer le blocage sans divulguer données interdites.
- Les confirmations de paiement, sortie de pièce, restitution et correction distinguent précontrôle, fait physique et confirmation serveur. En cas de réponse incertaine : relire/rapprocher avant nouvelle écriture (DET invariants).
- Les données affichées ne sont pas une preuve d'autorisation ; chaque commande est revalidée côté serveur.
- Exemple de refus : « Le diagnostic nécessite l'accord du client. », « Réservation complète impossible : pièces insuffisantes. », « Restitution impossible : montant à régler. »
