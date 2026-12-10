# 5.6 — Galerie haute fidélité (proposition UX/UI v0.5)

27 maquettes SVG statiques desktop 1440 × 900, un gabarit nominal par WF-01–27 ; elles appliquent la [charte v1.1](../../02-design/charte-graphique.md) sur la base de [l'architecture v0.15](../../04-architecture/README.md) et des [spécifications basse fidélité](../wireframes/README.md). L'autorisation de poursuivre la conception ne vaut pas approbation formelle de la charte ou du résultat. Aucun nouveau droit, règle métier, contrat API ou décision technique n'est validé.

## Bibliothèque visuelle

![Design system](MF-design-system.svg)

Thème clair prioritaire. Sidebar navy 248 px, topbar 64 px interne, portail client avec navigation supérieure ; fond Soft Mint, cartes blanches, bordures décoratives, action Forest Green, rayons 8/12 px. Manrope avec repli Arial (police non incorporée), logo issu du SVG de la charte ; icônes linéaires simplifiées dans ces fichiers, à remplacer par Lucide lors de l'intégration. Dimensions et composants restent proposés. Les données, références, dates et montants sont fictifs. Les SVG contiennent du texte éditable, pas de composants React ni d'interactions fonctionnelles.

## Catalogue

| ID | Écran | Rôle / variante | Wireframe | Maquette |
|---|---|---|---|---|
| MF-01 | Connexion | Tous les comptes | [WF-01](../wireframes/WF-01-connexion.svg) | [SVG](MF-01-connexion.svg) |
| MF-02 | Inscription client | Visiteur | [WF-02](../wireframes/WF-02-inscription.svg) | [SVG](MF-02-inscription.svg) |
| MF-03 | Vérification e-mail | Client inscrit | [WF-03](../wireframes/WF-03-verification.svg) | [SVG](MF-03-verification.svg) |
| MF-04 | Tableau de bord | Gérant | [WF-04](../wireframes/WF-04-dashboard.svg) | [SVG](MF-04-dashboard.svg) |
| MF-05 | Clients | Gérant, réceptionniste | [WF-05](../wireframes/WF-05-clients.svg) | [SVG](MF-05-clients.svg) |
| MF-06 | Fiche client et appareils | Gérant, réceptionniste | [WF-06](../wireframes/WF-06-fiche-client.svg) | [SVG](MF-06-fiche-client.svg) |
| MF-07 | Liste des dossiers | Gérant, réceptionniste ; variante T WF-12 | [WF-07](../wireframes/WF-07-liste-dossiers.svg) | [SVG](MF-07-liste-dossiers.svg) |
| MF-08 | Nouveau dossier | Gérant, réceptionniste | [WF-08](../wireframes/WF-08-nouveau-dossier.svg) | [SVG](MF-08-nouveau-dossier.svg) |
| MF-09 | Workspace dossier | Réception (variantes G/T à faire) | [WF-09](../wireframes/WF-09-dossier.svg) | [SVG](MF-09-dossier.svg) |
| MF-10 | Comptes utilisateurs | Gérant | [WF-10](../wireframes/WF-10-utilisateurs.svg) | [SVG](MF-10-utilisateurs.svg) |
| MF-11 | Paramètres et tarifs | Gérant | [WF-11](../wireframes/WF-11-parametres.svg) | [SVG](MF-11-parametres.svg) |
| MF-12 | Mes dossiers | Technicien affecté | [WF-12](../wireframes/WF-12-mes-dossiers.svg) | [SVG](MF-12-mes-dossiers.svg) |
| MF-13 | Diagnostic | Technicien affecté | [WF-13](../wireframes/WF-13-diagnostic.svg) | [SVG](MF-13-diagnostic.svg) |
| MF-14 | Devis et versions | Gérant, réceptionniste | [WF-14](../wireframes/WF-14-devis.svg) | [SVG](MF-14-devis.svg) |
| MF-15 | Intervention | Technicien affecté | [WF-15](../wireframes/WF-15-intervention.svg) | [SVG](MF-15-intervention.svg) |
| MF-16 | Tests techniques | Technicien affecté | [WF-16](../wireframes/WF-16-tests.svg) | [SVG](MF-16-tests.svg) |
| MF-17 | Références pièces | Gérant, gestionnaire stock | [WF-17](../wireframes/WF-17-pieces.svg) | [SVG](MF-17-pieces.svg) |
| MF-18 | Pièce et mouvements | Gérant, gestionnaire stock | [WF-18](../wireframes/WF-18-mouvements.svg) | [SVG](MF-18-mouvements.svg) |
| MF-19 | Demandes et réservations | Gérant, gestionnaire stock | [WF-19](../wireframes/WF-19-reservations.svg) | [SVG](MF-19-reservations.svg) |
| MF-20 | Situation financière | Gérant, réceptionniste | [WF-20](../wireframes/WF-20-finance.svg) | [SVG](MF-20-finance.svg) |
| MF-21 | Corrections financières | Gérant ; réceptionniste lecture autorisée | [WF-21](../wireframes/WF-21-corrections.svg) | [SVG](MF-21-corrections.svg) |
| MF-22 | Restitution | Gérant, réceptionniste | [WF-22](../wireframes/WF-22-restitution.svg) | [SVG](MF-22-restitution.svg) |
| MF-23 | Accueil client et appareils | Client actif vérifié, propriétaire | [WF-23](../wireframes/WF-23-portail.svg) | [SVG](MF-23-portail.svg) |
| MF-24 | Suivi client | Client propriétaire | [WF-24](../wireframes/WF-24-suivi-client.svg) | [SVG](MF-24-suivi-client.svg) |
| MF-25 | Accord diagnostic | Client propriétaire | [WF-25](../wireframes/WF-25-accord-diagnostic.svg) | [SVG](MF-25-accord-diagnostic.svg) |
| MF-26 | Décision sur le devis | Client propriétaire | [WF-26](../wireframes/WF-26-decision-devis.svg) | [SVG](MF-26-decision-devis.svg) |
| MF-27 | Documents et reçus | Client propriétaire ; personnel autorisé | [WF-27](../wireframes/WF-27-documents.svg) | [SVG](MF-27-documents.svg) |

## Aperçus principaux

### Tableau de bord (Gérant)

![Tableau de bord](MF-04-dashboard.svg)

### Dossiers (Réceptionniste)

![Dossiers](MF-07-liste-dossiers.svg)

### Workspace du dossier (Réceptionniste)

![Workspace](MF-09-dossier.svg)

### Stock (Gestionnaire stock)

![Stock](MF-17-pieces.svg)

### Devis client

![Devis client](MF-26-decision-devis.svg)

## Contraintes de conception

- MF-04 : 4 KPI prioritaires, valeurs de démonstration ; périodes et population O12 ouvertes.
- MF-07 : recherche et filtres combinés, synchronisation URL à implémenter ; MF-12 : technicien limité à ses affectations.
- MF-09 et MF-24 : dimensions avancement, résultat, finance et restitution séparées.
- MF-14 : remise fixe hors diagnostic, exemple 100 + 600 − 50 = 650 MAD (D38-D), réservée au gérant ; version soumise figée.
- MF-18 : coûts à 6 décimales, montants facturables à 2 ; MF-19 : aucune nouvelle réserve partielle, accord conservé.
- MF-20–22 : paiement intégral espèces, rectification et correction distinctes, remise physique et contrôle préalable, aucun succès fictif ; cases de confirmation non cochées donc actions finales désactivées.
- MF-25/26 : accord/décision propriétaire uniquement ; confirmation explicite, version valide au moment serveur ; données privées limitées.
- Tous écrans : comportements complets des états, erreurs, permissions, variantes mobiles, clavier et focus à intégrer lors du prototypage/développement. Aucune donnée réelle.

## Écarts restant ouverts

La couverture nominale de 27 gabarits n'épuise pas les variantes de la [revue UX](../04-ux-validation.md) (dialogues CRUD, fin sans travaux, annulation/abandon, révision, frais d'échec, rectification admissible, confirmations, états et variantes par rôle). Les dessins haute fidélité mobiles, le thème sombre (facultatif), les documents imprimables finaux et le prototype interactif restent à produire. Les routes et props définitives attendent 4.5–4.7. Le contrôle exhaustif du rendu navigateur, des débordements et de l'accessibilité réelle n'a pas été effectué. Pas de validation utilisateur ni de tests applicatifs exécutés.

La bibliothèque de composants est une planche statique, pas un framework. Les 27 SVG sont éditables mais leur rendu dépend de la police disponible. Le prochain jalon est 5.7 (prototype interactif), après revue des maquettes et résolution des variantes critiques.

## Complément du 10 décembre 2026
Complément v0.7 : charte approuvée UX-01, WF/MF-11/19 texte D44 actualisé, [planches VX](../ux-finalization/README.md) et [prototype](../prototype-v0.7/README.md) ; les maquettes restent à recetter.
