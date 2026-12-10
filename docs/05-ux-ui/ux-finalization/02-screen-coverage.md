# Matrice MF/WF ↔ PX/RUX — v0.7
| MF/WF | Vue | Rôle | Couverture par lecture du code | Limites/compléments | PX | RUX |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Connexion | V | partiel | Formulaire réel hors simulation | 01 | 01/05 |
| 02 | Inscription | V | partiel | Adresse fictive, erreurs de formulaire à recetter | 01 | 03 |
| 03 | Vérification | C_NV | partiel | Horloge, renvoi, usage unique ; anti-abus non simulé | 01 | 04 |
| 04 | Dashboard | G | nominal | KPI fictifs, O12 ouvert | 10 | 32 |
| 05 | Clients | G/R | partiel | CRUD minimal et garde historique | 02 | 07/08 |
| 06 | Client/appareils | G/R | partiel | Création/édition nominales, catégories à préciser | 02 | 09 |
| 07 | Dossiers | G/R | partiel | URL q/avancement/technicien_id, debounce ; pagination réelle absente | 12 | 34 |
| 08 | Nouveau dossier | G/R | partiel | Fixture dépôt, champs motif/catégorie à compléter | 02 | 10 |
| 09 | Workspace | G/R/T | partiel | Exceptions et rôle ; projections et gardes UI à recetter | 02/06 | 11/24/25 |
| 10 | Comptes | G | partiel | Comptes fictifs et dernier G ; génération réelle hors simulation | 10 | 06 |
| 11 | Paramètres | G | partiel | E94 secondes et durée snapshot ; tarifs par catégorie à compléter | 10 | 32 |
| 12 | Mes dossiers | T | partiel | Périmètre affecté, filtres | 12 | 34 |
| 13 | Diagnostic | T | partiel | Investigations, accord, historique minimal | 03 | 12/13 |
| 14 | Devis | G/R | partiel | Forfait fixture, historique, révision avant début seulement | 04 | 14/15/16 |
| 15 | Interventions | T | partiel | Suspension/reprise et nouvelle intervention ; demandes variables absentes | 06 | 22 |
| 16 | Tests | T | partiel | Deux fixtures, échec, succès et nouvelle intervention | 06 | 23 |
| 17 | Pièces | G/S | partiel | CRUD minimal, suppression conditionnelle ; références P1/P2 utilisées par fixture | 05 | 17 |
| 18 | Mouvements | G/S | partiel | CUMP, entrée/ajustement/perte/retour lié ; quantités simplifiées | 05 | 21 |
| 19 | Réservations | G/S | partiel | Échéance stricte, libération, relance ; lots fixes tout sorti | 05 | 18/19/20 |
| 20 | Finance | G/R | partiel | Frais fictifs, plafond, zéro, exact ; calcul détaillé à compléter | 07 | 26/27 |
| 21 | Corrections | G/R | partiel | Recalcul, correction et abandon dette ; base rectifiée non exhaustive | 07 | 28/29 |
| 22 | Restitution | G/R | nominal | Solde/issue/tests, confirmation ; précontrôle détaillé ouvert | 08 | 30/36 |
| 23 | Accueil client | C | nominal | Ressources propres, vide | 09 | 02/31 |
| 24 | Suivi client | C | partiel | Projections minimales, chronologie complète ouverte | 09 | 31 |
| 25 | Accord | C | partiel | Lecture seule après accord ; conditions détaillées ouvertes | 03 | 12 |
| 26 | Décision devis | C | partiel | Version courante/historique, lecture seule, expiration | 04/09 | 15/16 |
| 27 | Documents | G/R/C | partiel | Aperçus historiques imprimables ; pas de format fiscal ni recette impression | 09 | 31 |
Nominal = représentation du parcours principal, partiel = variantes/contrôles non exhaustifs. Aucun statut de réussite navigateur. Les routes exactes sont FE-02/03. 27 gabarits, pas 27 routes indépendantes.
