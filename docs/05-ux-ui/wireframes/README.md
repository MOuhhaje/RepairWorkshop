# Galerie basse fidélité — premier lot (v0.2)

Croquis SVG desktop 1200 × 780, en niveaux de gris, données entièrement fictives. Les actions et éléments de navigation sont statiques. Les droits, préconditions et erreurs sont revalidés côté Laravel ; aucun nouveau droit métier. Sources : [DCU-01](../../03-uml/use-case-specifications/01-authentification.md), [DCU-02](../../03-uml/use-case-specifications/02-reception.md), [DCU-05](../../03-uml/use-case-specifications/05-stock.md), [DCU-08](../../03-uml/use-case-specifications/08-pilotage.md), [dictionnaire BD](../../04-architecture/database-design/02-dictionnaire.md), [KPI](../../02-requirements/07-mvp-scope.md).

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
| WF-17 | Références pièces | [SVG](WF-17-pieces.svg) | Gérant, gestionnaire stock |
| WF-09 | Workspace dossier | [SVG](WF-09-dossier.svg) | Réception (variantes G/T à faire) |

10/27 gabarits avec premier croquis ; lot A complet au niveau esquisse, WF-02 et WF-03 anticipés. Les autres variantes ne sont pas comptées comme réalisées.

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
