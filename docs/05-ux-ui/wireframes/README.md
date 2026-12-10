# Galerie basse fidélité — 27 gabarits (v0.3)

Croquis SVG desktop 1200 × 780, en niveaux de gris, données entièrement fictives. Les actions et éléments de navigation sont statiques. Les droits, préconditions et erreurs sont revalidés côté Laravel ; aucun nouveau droit métier. Sources : [DCU-01](../../03-uml/use-case-specifications/01-authentification.md), [DCU-02](../../03-uml/use-case-specifications/02-reception.md), [DCU-05](../../03-uml/use-case-specifications/05-stock.md), [DCU-08](../../03-uml/use-case-specifications/08-pilotage.md), [dictionnaire BD](../../04-architecture/database-design/02-dictionnaire.md), [KPI](../../02-requirements/07-mvp-scope.md).

Sources complémentaires : [DCU-03 Diagnostic](../../03-uml/use-case-specifications/03-diagnostic.md), [DCU-04 Devis](../../03-uml/use-case-specifications/04-devis.md), [DCU-06 Interventions](../../03-uml/use-case-specifications/06-interventions.md), [DCU-07 Finance](../../03-uml/use-case-specifications/07-finance.md), [domaines et énumérations](../../04-architecture/database-design/03-domaines-enumerations.md).

## État du catalogue

| ID | Écran | Croquis | Rôle |
|---|---|---|---|
| WF-01 | Connexion | [SVG](WF-01-connexion.svg) | Tous les comptes |
| WF-02 | Inscription client | [SVG](WF-02-inscription.svg) | Visiteur |
| WF-03 | Vérification e-mail | [SVG](WF-03-verification.svg) | Client inscrit |
| WF-04 | Tableau de bord | [SVG](WF-04-dashboard.svg) | Gérant |
| WF-05 | Clients | [SVG](WF-05-clients.svg) | Gérant, réceptionniste |
| WF-06 | Fiche client et appareils | [SVG](WF-06-fiche-client.svg) | Gérant, réceptionniste |
| WF-07 | Liste des dossiers | [SVG](WF-07-liste-dossiers.svg) | Gérant, réceptionniste ; variante T WF-12 |
| WF-08 | Nouveau dossier | [SVG](WF-08-nouveau-dossier.svg) | Gérant, réceptionniste |
| WF-09 | Workspace dossier | [SVG](WF-09-dossier.svg) | Réception (variantes G/T à faire) |
| WF-10 | Comptes utilisateurs | [SVG](WF-10-utilisateurs.svg) | Gérant |
| WF-11 | Paramètres et tarifs | [SVG](WF-11-parametres.svg) | Gérant |
| WF-12 | Mes dossiers | [SVG](WF-12-mes-dossiers.svg) | Technicien affecté |
| WF-13 | Diagnostic | [SVG](WF-13-diagnostic.svg) | Technicien affecté |
| WF-14 | Devis et versions | [SVG](WF-14-devis.svg) | Gérant, réceptionniste |
| WF-15 | Intervention | [SVG](WF-15-intervention.svg) | Technicien affecté |
| WF-16 | Tests techniques | [SVG](WF-16-tests.svg) | Technicien affecté |
| WF-17 | Références pièces | [SVG](WF-17-pieces.svg) | Gérant, gestionnaire stock |
| WF-18 | Pièce et mouvements | [SVG](WF-18-mouvements.svg) | Gérant, gestionnaire stock |
| WF-19 | Demandes et réservations | [SVG](WF-19-reservations.svg) | Gérant, gestionnaire stock |
| WF-20 | Situation financière | [SVG](WF-20-finance.svg) | Gérant, réceptionniste |
| WF-21 | Corrections financières | [SVG](WF-21-corrections.svg) | Gérant ; réceptionniste lecture autorisée |
| WF-22 | Restitution | [SVG](WF-22-restitution.svg) | Gérant, réceptionniste |
| WF-23 | Accueil client et appareils | [SVG](WF-23-portail.svg) | Client actif vérifié, propriétaire |
| WF-24 | Suivi client | [SVG](WF-24-suivi-client.svg) | Client propriétaire |
| WF-25 | Accord diagnostic | [SVG](WF-25-accord-diagnostic.svg) | Client propriétaire |
| WF-26 | Décision sur le devis | [SVG](WF-26-decision-devis.svg) | Client propriétaire |
| WF-27 | Documents et reçus | [SVG](WF-27-documents.svg) | Client propriétaire ; personnel autorisé |

27/27 gabarits ont un premier croquis SVG desktop. Les variantes mobiles, erreurs, dialogues et déclinaisons par rôle ne sont pas comptées comme réalisées. Le catalogue reste une proposition, pas une validation utilisateur ni un engagement MVP.

## Spécifications

### WF-01 — Connexion

![Connexion](WF-01-connexion.svg)

- **Traçabilité :** CU-01 / EF-01,02 / CA-01.
- **Acteurs :** Tous les comptes.
- **Contenu et actions :** E-mail, mot de passe ; aucune sélection de rôle. Après réponse serveur : espace autorisé ou vérification uniquement.
- **Gardes et variantes :** Identifiants invalides, compte inactif, session expirée ; message sans accès protégé. Bouton en attente ; pas de double soumission.

### WF-02 — Inscription client

![Inscription client](WF-02-inscription.svg)

- **Traçabilité :** CU-02 / EF-31 / CA-31.
- **Acteurs :** Visiteur.
- **Contenu et actions :** Nom, prénom, e-mail, mot de passe ; téléphone proposé (obligation à confirmer). Rôle CLIENT imposé ; nouvelle fiche sans fusion historique.
- **Gardes et variantes :** Doublon, champs invalides, échec d'envoi après création : ne pas recréer le compte ; modalités de renvoi à définir.

### WF-03 — Vérification e-mail

![Vérification e-mail](WF-03-verification.svg)

- **Traçabilité :** CU-03 / EF-31 / CA-31.
- **Acteurs :** Client inscrit.
- **Contenu et actions :** Instruction, contrôle du lien, confirmation et retour à connexion si nécessaire. Aucun accès métier avant vérification.
- **Gardes et variantes :** Lien expiré, invalide, réutilisé, compte inactif : aucune nouvelle validation. Déjà vérifié : information sans nouvel effet. Durée/renvoi ouverts.

### WF-04 — Tableau de bord

![Tableau de bord](WF-04-dashboard.svg)

- **Traçabilité :** CU-36 / EF-25 / CA-25.
- **Acteurs :** Gérant.
- **Contenu et actions :** KPI01 dossiers non clôturés ; KPI02 succès technique ; KPI03 encaissements nets ; KPI04 dette exigible finalisée. Liste récente proposée. Périodes/population O12.
- **Gardes et variantes :** Aucune donnée : état vide explicite ; ne pas substituer zéro à erreur. Valeurs de la planche fictives, pas calculées depuis une base. Contrôle manuel prévu.

### WF-05 — Clients

![Clients](WF-05-clients.svg)

- **Traçabilité :** CU-05 / EF-04 / CA-04.
- **Acteurs :** Gérant, réceptionniste.
- **Contenu et actions :** Recherche, lecture, création, modification, suppression conditionnelle ; prénom, nom, téléphone et e-mail contact. Compte lié et vérification en lecture.
- **Gardes et variantes :** Suppression seulement sans compte lié, historique ni dépendance. Aucune fusion/rattachement historique. Activation compte réservée au gérant via WF-10. Le panneau de formulaire dessiné est une esquisse, non un dialogue complet.

### WF-06 — Fiche client et appareils

![Fiche client et appareils](WF-06-fiche-client.svg)

- **Traçabilité :** CU-05,06 / EF-04,05 / CA-04,05.
- **Acteurs :** Gérant, réceptionniste.
- **Contenu et actions :** Fiche et appareils propres ; désignation, catégorie, marque, modèle, numéro de série. Ajout/modification autorisés, propriétaire lié ; série facultative non unique.
- **Gardes et variantes :** Client/catégorie absents ou association invalide : refus. Transfert de propriété non défini. La liste globale des appareils et formulaire détaillé restent variantes à dessiner.

### WF-07 — Liste des dossiers

![Liste des dossiers](WF-07-liste-dossiers.svg)

- **Traçabilité :** CU-08,37 / EF-06,08,26 / CA-06,08,26.
- **Acteurs :** Gérant, réceptionniste ; variante T WF-12.
- **Contenu et actions :** Recherche et filtres combinés avancement/technicien synchronisés URL ; statut ATTENTE_PIECES illustré. Réinitialisation, ouverture détail, création si autorisée.
- **Gardes et variantes :** URL invalide, aucun résultat filtré, aucun dossier, accès interdit, serveur indisponible. Sélecteur dérivé et pagination complète à concevoir en 4.6 ; aucun filtre hors affectation pour T.

### WF-08 — Nouveau dossier

![Nouveau dossier](WF-08-nouveau-dossier.svg)

- **Traçabilité :** CU-07,09 / EF-06,07 / CA-06,07.
- **Acteurs :** Gérant, réceptionniste.
- **Contenu et actions :** Sélection propriétaire/appareil, contrôle compte CLIENT actif vérifié, motif dépôt. Référence/date serveur. Affectation initiale distincte après création confirmée.
- **Gardes et variantes :** Compte absent/non vérifié/inactif, appareil autre propriétaire, dossier actif existant : refus ; aucune situation financière ou accord créé implicitement. Affectation unique ; pas de remplacement, répétition identique sans doublon. Si création confirmée et affectation échoue, ne pas recréer.

### WF-17 — Références pièces

![Références pièces](WF-17-pieces.svg)

- **Traçabilité :** CU-23,25 / EF-17,20 / CA-17,20.
- **Acteurs :** Gérant, gestionnaire stock.
- **Contenu et actions :** Catalogue référence/libellé/seuil ; physique, réservé, disponible dérivés et non éditables. CRUD sous conditions ; filtre disponibilité et alerte Should proposés.
- **Gardes et variantes :** Référence dupliquée, valeur invalide, dépendances/historique : refus. Physique modifié uniquement par mouvement WF-18. Disponible = physique − réservé ; seuil faible selon convention. Aucune donnée financière privée.

### WF-09 — Dossier

Voir [spécification et croquis](WF-09-dossier.md).

### WF-10 — Comptes utilisateurs

![Comptes utilisateurs](WF-10-utilisateurs.svg)

- **Traçabilité :** CU-04 / EF-03 / CA-03.
- **Acteurs :** Gérant.
- **Contenu et actions :** Liste comptes internes et clients ; création/modification interne, rôle interne unique ; activation/désactivation des deux types de comptes par gérant.
- **Gardes et variantes :** Aucune suppression de compte ni choix multi-rôle. Compte désactivé : accès interdit, historique et affectation conservés. Protection dernier gérant et méthode de création du secret restent ouvertes.

### WF-11 — Paramètres et tarifs

![Paramètres et tarifs](WF-11-parametres.svg)

- **Traçabilité :** CU-10,18 / EF-36,41,38 / CA-36,41,38.
- **Acteurs :** Gérant.
- **Contenu et actions :** Tarif positif par catégorie ; validité devis en jours (15 par défaut) ; durée réservation configurable distincte.
- **Gardes et variantes :** Tarifs/durées modifiés sans altérer accords et échéances historiques. D44 : unité, défaut, expiration/relance à préciser ; aucune valeur inventée.

### WF-12 — Mes dossiers

![Mes dossiers](WF-12-mes-dossiers.svg)

- **Traçabilité :** CU-08,37 / EF-08,26 / CA-08,26.
- **Acteurs :** Technicien affecté.
- **Contenu et actions :** Liste des seuls dossiers affectés ; recherche et avancement ; détail et prochaine action.
- **Gardes et variantes :** Pas de création, réaffectation ou filtre sur d'autres techniciens. Le serveur contrôle périmètre et activité ; le double filtre académique statut/technicien est illustré dans WF-07.

### WF-13 — Diagnostic

![Diagnostic](WF-13-diagnostic.svg)

- **Traçabilité :** CU-12 / EF-09,32 / CA-09,32.
- **Acteurs :** Technicien affecté.
- **Contenu et actions :** Accord propriétaire en lecture, tarif historique, constats, conclusion, investigations tracées, finaliser diagnostic logique unique.
- **Gardes et variantes :** Sans accord, technicien non affecté/inactif, fin incompatible : refus ; commencé ≠ réalisé. Pas de double facturation. La communication du tarif est distincte dans WF-09/25.

### WF-14 — Devis et versions

![Devis et versions](WF-14-devis.svg)

- **Traçabilité :** CU-13,14,17,19,35 / EF-10,11,13,42,28 / CA-10,11,13,42,28.
- **Acteurs :** Gérant, réceptionniste.
- **Contenu et actions :** Brouillon de version courante, diagnostic inclus une fois, lignes, total, remise gérant seul, soumission et historique ; impression via WF-27.
- **Gardes et variantes :** Diagnostic préalable ; contenu commercial figé dès soumission. Révision = nouvelle version du même devis, remplacement atomique et accord renouvelé. Dernier accepté conservé comme plafond. Remise fixe MAD hors diagnostic (D38-D), précision et arrondi validés D38-A–B ; taux et unités commerciales restent ouverts. Réceptionniste sans contrôle remise.

### WF-15 — Intervention

![Intervention](WF-15-intervention.svg)

- **Traçabilité :** CU-20,26 / EF-14,19,15 / CA-14,19,15.
- **Acteurs :** Technicien affecté.
- **Contenu et actions :** Planification, demande de pièces, contrôles accord/diagnostic/affectation/réserves/sorties, début effectif explicite, observations, suspension et terminaison.
- **Gardes et variantes :** Pas de début implicite après planification ou sortie. Reprise suspendue sous gardes ; nouvelle intervention si terminée et reprise admissible ; même technicien. Aucun acte technique après annulation ; nouvelle demande hors accord déclenche révision.

### WF-16 — Tests techniques

![Tests techniques](WF-16-tests.svg)

- **Traçabilité :** CU-27 / EF-16 / CA-16.
- **Acteurs :** Technicien affecté.
- **Contenu et actions :** Tests requis par catégorie (libellés fictifs), résultats, succès ou reprise ou échec définitif.
- **Gardes et variantes :** Tous tests requis réussis avant SUCCES ; test échoué n'est pas ECHEC définitif ; INTERROMPU distinct. Intervention terminée non réouverte par test ; catalogue ouvert.

### WF-18 — Pièce et mouvements

![Pièce et mouvements](WF-18-mouvements.svg)

- **Traçabilité :** CU-24,25 / EF-18,40,46,20 / CA-18,40,46,20.
- **Acteurs :** Gérant, gestionnaire stock.
- **Contenu et actions :** Quantités physique/réservé/disponible, CUMP, mouvements historiques, formulaire contextuel entrée/sortie/retour/perte/ajustement.
- **Gardes et variantes :** Sortie liée à réserve valide et intervention autorisée ; retour/perte liée à sortie originale. Retour utilisable réintègre physique ; perte déjà sortie ne décrémente pas une seconde fois. Coût historique immuable ; CUMP à six décimales HALF_UP, zéro si physique nul (D38-A–C). Ajustement positif au coût justifié, négatif au coût courant.

### WF-19 — Demandes et réservations

![Demandes et réservations](WF-19-reservations.svg)

- **Traçabilité :** CU-20,21,22 / EF-19,38,39 / CA-19,38,39.
- **Acteurs :** Gérant, gestionnaire stock.
- **Contenu et actions :** Demandes de pièces, lot complet, disponibilité par référence, relance, réservations et reste non sorti, sortie et libération contextuelles.
- **Gardes et variantes :** Demande seule ne modifie pas stock. Si une référence manque, aucune nouvelle réserve partielle ; accord conservé. Réserve valide pour sortie/démarrage, aucun changement physique à réservation/libération. D44 reste à préciser.

### WF-20 — Situation financière

![Situation financière](WF-20-finance.svg)

- **Traçabilité :** CU-28,29,30 / EF-33,34,21 / CA-33,34,21.
- **Acteurs :** Gérant, réceptionniste.
- **Contenu et actions :** État illustré : situation finalisée positive ; base historique, diagnostic et frais admissibles, solde exigible, paiement intégral en espèces. Variante avant finalisation : issue connue, frais justifiés, plafond et action finaliser.
- **Gardes et variantes :** Avant finalisation, absence de situation ≠ zéro et encaissement interdit. Montant final nul : aucune transaction. Échec/interruption : frais nets sans marge sous dernier accepté, sans seconde remise ; minutes effectives justifiées × taux historique / 60 ; pièces nettes au coût historique ; pertes atelier non facturables. Diagnostic seul si aucun devis accepté. Au-delà du plafond, finalisation bloquée, sans troncature. Base de calcul versionnée D38-F. Pas de paiement partiel, acompte, excédent, en ligne ou double paiement. Recontrôle avant remise puis écriture.

### WF-21 — Corrections financières

![Corrections financières](WF-21-corrections.svg)

- **Traçabilité :** CU-29,31,32 / EF-34,22,43 / CA-34,22,43.
- **Acteurs :** Gérant ; réceptionniste lecture autorisée.
- **Contenu et actions :** Deux historiques distincts : rectification montant et correction paiement. Rectification G seul avant tout historique paiement/restitution/clôture avec ancien/nouveau, motif et preuves ; correction G seul sur original.
- **Gardes et variantes :** Annulation fictive sans sortie espèces et dette maintenue ; remboursement réel intégral avec maintien/abandon intégral motivé. Aucun double remboursement ni rectification après paiement corrigé. Clôture/résultat/restitution préservés. Variante réceptionniste sans actions.

### WF-22 — Restitution

![Restitution](WF-22-restitution.svg)

- **Traçabilité :** CU-33 / EF-23,35 / CA-23,35.
- **Acteurs :** Gérant, réceptionniste.
- **Contenu et actions :** Contrôle issue connue, situation créée, solde nul, tests requis si succès, réserves non sorties inutiles, confirmation de remise réelle et clôture.
- **Gardes et variantes :** Refus si dette, situation absente, issue inconnue, tests manquants si succès ou déjà restitué. Zéro finalisé sans paiement admis. Concurrence rectification à recontrôler ; pas de remise fictive.

### WF-23 — Accueil client et appareils

![Accueil client et appareils](WF-23-portail.svg)

- **Traçabilité :** CU-34 / EF-24 / CA-24.
- **Acteurs :** Client actif vérifié, propriétaire.
- **Contenu et actions :** Appareils/dossiers propres, décision en attente, accès au suivi.
- **Gardes et variantes :** Aucun compte tiers ni ancien historique non lié ; aucun dossier : état vide informatif ; aucune création d'appareil/dossier par client.

### WF-24 — Suivi client

![Suivi client](WF-24-suivi-client.svg)

- **Traçabilité :** CU-34,39 / EF-24,29 / CA-24,29.
- **Acteurs :** Client propriétaire.
- **Contenu et actions :** Avancement, résultat, finance et restitution distincts, chronologie client proposée, devis et paiements en lecture.
- **Gardes et variantes :** Ne pas exposer journal interne, coût CUMP, frais privés ou données d'autrui ; droits de lecture précis à valider. Notification facultative. Pas de paiement en ligne ni changement de statut.

### WF-25 — Accord diagnostic

![Accord diagnostic](WF-25-accord-diagnostic.svg)

- **Traçabilité :** CU-11 / EF-37,32 / CA-37,32.
- **Acteurs :** Client propriétaire.
- **Contenu et actions :** Montant présenté, conditions, confirmation numérique explicite, horodatage serveur et preuve immuable après succès.
- **Gardes et variantes :** Aucun accord par tiers/personnel, après fin explicite ou montant périmé. Tarif changé : re-présenter et demander nouvel accord. Retour sans accord ne déclenche aucun diagnostic ni clôture automatique.

### WF-26 — Décision sur le devis

![Décision sur le devis](WF-26-decision-devis.svg)

- **Traçabilité :** CU-15,16 / EF-12,41 / CA-12,41.
- **Acteurs :** Client propriétaire.
- **Contenu et actions :** Version en vigueur soumise, détail, total et échéance, confirmation accepter/refuser. Après décision, lecture seule avec état ; impression si autorisée.
- **Gardes et variantes :** Une décision terminale par version strictement avant échéance serveur. Expiré/remplacé/déjà décidé/fin explicite/inactif : refus. Accord conservé si stock incomplet ; refus ne clôture pas le dossier.

### WF-27 — Documents et reçus

![Documents et reçus](WF-27-documents.svg)

- **Traçabilité :** CU-35 / EF-28 / CA-28.
- **Acteurs :** Client propriétaire ; personnel autorisé.
- **Contenu et actions :** Liste et aperçu imprimable des devis/versions et reçus historiques, état des corrections, MAD deux décimales.
- **Gardes et variantes :** Pas de reçu sans encaissement, y compris zéro dû ; document corrigé garde original et état actuel. Droits fins et modèle documentaire ouverts, aucune garantie fiscale.

## Consolidation v0.15

WF-14, WF-18 et WF-20 actualisés pour D38-A–F ; voir [arbitrages validés](../../04-architecture/backend-design/06-arbitrages-D38.md). WF-21 exige aussi la conservation ancienne/nouvelle base détaillée lors d'une rectification. La charte v1.1 distingue les dimensions du dossier. Voir [revue UX](../04-ux-validation.md) pour les écarts et les variantes manquantes.

## États UI communs (spécification, pas encore planches)

| État | Comportement |
|---|---|
| Chargement | Skeleton pour données ; indication d'attente pour commandes ; empêcher double soumission. |
| Erreur de lecture | Message clair, réessayer ; pas de valeurs fictives. |
| Vide initial | Indiquer absence de données ; création si autorisée. |
| Aucun résultat | Conserver filtres et offrir réinitialisation. |
| Rempli | Données et actions autorisées. |
| Refus métier | Motif lisible, correction possible si applicable, aucune confirmation de succès. |
| Accès refusé / ressource absente | Vue générique selon contrat API, sans fuite de données. |
| Écriture incertaine | Relire/rapprocher avant nouvelle tentative, surtout actes physiques. |

Pour auth : états attente, erreur, formulaire prêt, résultat vérifié/non vérifié ; pas de liste vide artificielle. Pour formulaires : erreurs champ et globales, conservation des saisies non sensibles si approprié. Mobile 360/768 px, dialogues CRUD complets, variantes par rôle, planches d'états et validation visuelle navigateur restent à faire. Aucune validation utilisateur, implémentation ou exécution de tests.

## Complément du 10 décembre 2026
Complément v0.7 : WF-11/19 actualisés pour D44-A–F ; [matrice MF/WF](../ux-finalization/02-screen-coverage.md). Les autres spécifications sont des instantanés ; variantes et recette ouvertes.
