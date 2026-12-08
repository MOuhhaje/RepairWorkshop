# RepairFlow — Prototype interactif v0.6

PT-01–10 explicitement validées le 8 décembre 2026. Première version autonome HTML/CSS/JavaScript, sans dépendance, sans réseau, ni persistance, ni backend. Les SVG et l'architecture de production sont conservés. Le prototype est une simulation, non une implémentation React/Laravel ou une preuve de sécurité.

## Démarrage

Cloner ou télécharger le dépôt privé autorisé, puis ouvrir `docs/05-ux-ui/prototype/index.html` dans un navigateur moderne. Les fichiers voisins doivent être conservés. GitHub affiche le code, pas l'application exécutée. Aucun serveur, npm ou Composer requis. Le bandeau de démonstration sélectionne un compte fictif (G/R/T/S/C) et non un rôle réel dans un formulaire de connexion. La réinitialisation ou le rechargement de la page restaure les données initiales. Navigation avec fragment #, basée sur les chemins FE-02 ; pas de BrowserRouter effectif.

## Parcours nominal reproductible

1. R : Dossiers > REP-001 > Affecter le technicien. Le propriétaire C1 est vérifié ; le dossier REP-002 appartient à un autre client.
2. C : Mes réparations > REP-001 > Accord diagnostic > confirmer le tarif fictif de 100 MAD.
3. T : Mes dossiers > REP-001 > Diagnostic > finaliser les constats.
4. R : Dossier > Devis > enregistrer brouillon puis soumettre. Total 750 MAD sans remise. Variante G : remise fixe de 50 MAD, total 700 MAD.
5. C : consulter le devis soumis, accepter ; le dossier attend les pièces (connecteur absent), aucun stock physique diminué.
6. S : Pièces > Connecteur > entrée 1 ; Réservations > réserver le lot. T : Interventions > planifier ; S : Réservations > confirmer sortie simulée.
7. T : démarrer, terminer, puis valider les deux tests fictifs et le succès.
8. R : Finance > finaliser, saisir montant exact, confirmer paiement en espèces simulé. Restitution > confirmer remise et clôture.
9. C : consulter son suivi et ses documents fictifs ; G : vérifier les quatre KPI de démo.

Chaque commande sensible nécessite un dialogue explicite. Aucun acte physique réel n'est demandé. L'option « réponse incertaine » simule une commande appliquée dont la réponse n'est pas confirmée ; il faut relire avant d'en lancer une autre. Le bandeau permet également d'afficher les quatre états de lecture sur les listes principales.

## Vérifications exécutées

Huit groupes d'assertions du moteur JavaScript exécutés dans un environnement JS isolé, tous réussis après correction d'une incompatibilité de l'environnement de test. Le fichier `engine-test.js` reproduit ces assertions : ouvrir la console navigateur après avoir chargé le prototype, puis charger le script local (ou ajouter temporairement une balise script dans une copie locale). Les tests créent un moteur indépendant. Aucun test navigateur, React, HTTP, MySQL, T01–100, FET ou SEC-T exécuté.

| Groupe | Résultat |
|---|---|
| Réception : doublon, compte non vérifié, affectation unique | OK |
| Accord préalable, diagnostic unique, confidentialité client | OK |
| Devis, remise réservée, lot complet sans réserve partielle | OK |
| Sortie, démarrage sous gardes, tests requis | OK |
| Paiement exact/unique et restitution sous gardes | OK |
| Correction G, clôture conservée | OK |
| Montant nul sans paiement | OK |
| Devis expiré et remise fixe | OK |

## Couverture PX (première version)

| PX | État |
|---|---|
| 01 | Comptes démo, inscription/vérification fictives, garde ; authentification réelle hors prototype |
| 02 | Création/affectation et refus ; CRUD clients/appareils non complet |
| 03 | Accord et diagnostic nominal |
| 04 | Brouillon forfaitaire, remise, soumission, décision, expiration, révision avant sortie/travaux |
| 05 | Réservation complète, entrée, sortie, libération ; CUMP, retours/pertes et expiration D44 non simulés |
| 06 | Planification, démarrage, fin, deux tests requis et succès ; suspension, reprise et échec définitif à compléter |
| 07 | Finalisation nominale ou fin avant travaux sans sortie, paiement exact, remboursement intégral G avec dette maintenue ; frais réels, rectification et autres corrections à compléter |
| 08 | Restitution et clôture avec solde nul |
| 09 | Suivi et aperçu documents propres ; impression finale et droits fins à préciser |
| 10 | KPI calculés, activation clients, tarif et validité ; CRUD interne incomplet |
| 11 | CSS responsive et états de listes, dialogue et incertitude ; recette navigateur/clavier non exécutée, variantes à compléter |
| 12 | Recherche et deux filtres URL G/R via formulaire ; pas de debounce dans cette première simulation, T limité aux affectations |

27 gabarits nominaux représentés dans app.js (MF-01–27), certains sous forme de vues partagées. Les champs et identifiants de démonstration sont simplifiés, pas des contrats OpenAPI. Pas de test de chaque route ni de validation exhaustive des 27 vues. Les hypothèses de démonstration (deux tests, 650 MAD forfait réparation, 100 MAD diagnostic, références fictives, un technicien, deux pièces fixes) ne constituent pas des décisions métier. Les paramètres D44, O11/O12 et droits fins restent ouverts. Les simulations de dates utilisent l'horloge locale du navigateur, pas une horloge serveur. Aucune garantie de concurrence, sécurité, exactitude financière générale ni conformité académique. Les tests ont porté sur le moteur seul.

## Fichiers

- [index.html](index.html), [style.css](style.css) : structure, charte et styles responsives.
- [engine.js](engine.js) : données en mémoire et commandes gardées.
- [app.js](app.js) : navigation et vues interactives.
- [engine-test.js](engine-test.js) : assertions de démonstration.
- [Registre PT et PX](../07-prototype-proposals.md) · [routes](../../04-architecture/frontend-design/02-routes-ecrans.md) · [maquettes](../mockups/README.md).

Prochain jalon : recette navigateur (360/768/1440), tests de navigation, complément des variantes critiques et validation utilisateur. Cette version n'est pas une clôture de phase 5.7.
