# Périmètre et exigences préliminaires

> **Instantané v0.3 :** les décisions D07–D14 et les règles en vigueur sont consolidées dans [le référentiel v0.4](../02-requirements/00-decisions-regles-metier.md). Les [arbitrages ouverts actuels](../02-requirements/07-mvp-scope.md) remplacent les anciennes questions résolues ci-dessous.

Le catalogue ci-dessous est un inventaire de découverte, pas la spécification EF/ENF finale de phase 2.

## Modules et besoins fonctionnels préliminaires

| Module | Besoin |
|---|---|
| Authentification | Connexion, déconnexion et contrôle d'accès. |
| Utilisateurs | Gestion des quatre rôles internes et du rôle client, activation/désactivation. |
| Clients | Enregistrement, consultation et mise à jour des clients. |
| Appareils | Identification des appareils électroniques et association au propriétaire. |
| Réparations | Création de dossiers, affectation, suivi et clôture. |
| Diagnostics | Enregistrement des constats et besoins techniques. |
| Devis | Calcul, soumission, acceptation/refus et révision. |
| Interventions | Suivi du travail, consommation de pièces et tests. |
| Stock | Gestion des références, entrées, sorties et seuils. |
| Paiements | Enregistrement d'un paiement intégral unique et consultation. |
| Espace client | Suivi de ses dossiers, devis et paiements, décision sur ses devis. |
| Tableau de bord | Indicateurs calculés ; recherche et filtres sur les listes pertinentes. |

## MoSCoW proposé

| Priorité | Périmètre |
|---|---|
| Must | Authentification, rôles, clients, appareils, dossiers, diagnostics, devis, approbation, interventions, stock, espace client, paiement intégral, tableau de bord, recherche et filtres obligatoires. |
| Should | Interface d'historique des statuts et des mouvements, impression des devis/reçus, alertes de stock faible. |
| Could | Notifications e-mail, export Excel, QR codes et statistiques avancées. |
| Won't | Acomptes/paiements partiels (D06), paiement bancaire en ligne (proposé), application mobile native, comptabilité générale, salaires, multi-ateliers et IA de diagnostic. |

La traçabilité des mouvements et statuts (RG24, RG36) reste une règle proposée même si les écrans d'historique sont différés. L'alerte RG25 est à arbitrer selon le MVP. Le périmètre est ambitieux ; prioriser un parcours de réparation complet avant les enrichissements.

## Contraintes obligatoires du cahier des charges

Source : MINI-PROJET-Cahier-des-charges.pdf, pages 1–4, sections 2 à 6.

### Fonctionnel

- Au moins 4 entités reliées.
- CRUD complet sur au moins 2 entités.
- Au moins 3 règles métier pouvant refuser une opération avec message clair.
- Tableau de bord avec au moins 4 indicateurs chiffrés calculés.
- Recherche et 2 filtres combinables, présents dans l'URL.
- Authentification avec au moins 2 rôles aux droits différents (5 rôles prévus par D02 et D05).

### Technique

- Back-end MockAPI ou API Laravel : choix à faire.
- Redux Toolkit : configureStore, createSlice par domaine, createAsyncThunk (pending, fulfilled, rejected), Provider, useSelector, useDispatch ; sélecteurs hors composants, au moins un createSelector ; listes filtrées calculées par sélecteur et non stockées.
- React Router v6 : au moins 6 routes dont paramétrée (useParams), protégée, imbriquée (Outlet) et 404 (path="*").
- Bootstrap ou react-bootstrap, au moins une animation et assets importés depuis src/assets.
- Au moins 2 hooks personnalisés, chacun utilisé au moins 2 fois.
- Au moins 6 tests réussis.
- États chargement, erreur, vide et rempli pour chaque écran chargeant des données.

### Qualité et sécurité préliminaires

Confidentialité des données clients, vérification des permissions, intégrité des stocks, cohérence des statuts et des calculs monétaires, traçabilité, messages d'erreur clairs et gestion des indisponibilités serveur. Les critères mesurables seront définis en phase 2.

### Livraison et évaluation

- Application déployée en ligne ; F5 fonctionnel sur route interne.
- Au moins 20 commits lisibles répartis sur toute la période.
- Document de conception de 3 à 6 pages : problème/utilisateurs, 3 règles, hors périmètre, schéma des données, état global JS commenté, tableau Redux/local/calculé, actions/sélecteurs, routes, maquettes/composants, répartition du travail.
- Séance d'avancement : document, un CRUD fonctionnel, connexion serveur, Redux DevTools et commits réguliers des deux membres.
- Livraison : code, URL, README complet, bilan chiffré et réflexion sur ce qui serait fait autrement.
- Soutenance 15 min maximum : 2 min problème/utilisateurs, 6 min démonstration Redux DevTools, 2 min bilan, 5 min questions.
- Démonstration : deux rôles, CRUD, refus métier, recherche et filtres combinés, URL copiée, indicateur vérifié à la main, serveur arrêté, F5 en ligne, time travel Redux.
- Travail en binôme (trinôme sur dérogation) ; travail individuel souhaité non confirmé par le formateur.

Les exigences techniques ci-dessus proviennent du sujet ; elles ne constituent pas des fonctionnalités déjà réalisées.
