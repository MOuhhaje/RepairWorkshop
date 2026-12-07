# Plan de validation — v0.4

32 scénarios proposés, aucun exécuté. T01–T20 conservent les identifiants de phase 2 ; T21–T32 couvrent les nouvelles décisions et risques. Les tests concernant les frais et restitutions sans succès sont conditionnés aux arbitrages ouverts.

| Test | Exigence | Scénario | Résultat attendu |
| --- | --- | --- | --- |
| T01 | EF-14 | Devis non accepté, tentative de réparation. | Refus, état inchangé. |
| T02 | EF-18 | Stock de 3, sortie de 5. | Refus, stock 3 et aucun mouvement. |
| T03 | EF-21 | 850 DH dus, paiement 500. | Refus du paiement partiel. |
| T04 | EF-21 | Dossier déjà payé, nouveau paiement. | Refus du doublon. |
| T05 | EF-23 | Appareil réparé, tests validés, non payé. | Refus de restitution. |
| T06 | EF-24, ENF-03 | Client A demande le dossier du client B via API. | Refus sans fuite de données. |
| T07 | EF-13 | Modifier directement un devis accepté. | Refus, version initiale inchangée. |
| T08 | EF-16 | Déclarer succès sans tests validés. | Refus. |
| T09 | EF-01 | Identifiants valides. | Connexion réussie. |
| T10 | EF-01 | Compte désactivé. | Connexion refusée. |
| T11 | EF-06 | Deux dossiers actifs pour le même appareil. | Deuxième création refusée. |
| T12 | EF-10 | 150 + 350 + 2×50. | 600 DH hors diagnostic distinct éventuel. |
| T13 | EF-18 | Stock de 10, sortie effective de 3. | Stock 7 ; mouvement tracé. |
| T14 | EF-26 | Recherche + statut + technicien. | Intersection exacte des critères. |
| T15 | EF-26 | Copier l'URL filtrée et actualiser. | Filtres et résultat restaurés. |
| T16 | ENF-08, ENF-11 | Serveur coupé. | Erreur, nouvelle tentative ; pas de faux succès. |
| T17 | CT-20 | F5 sur route interne déployée. | Route accessible. |
| T18 | EF-25 | Jeu connu de dossiers/paiements. | KPI égaux au calcul manuel. |
| T19 | EF-21 | 850 DH dus, paiement unique de 850 sur place. | Paiement enregistré. |
| T20 | EF-23 | Tests validés, paiement intégral confirmé. | Restitution et clôture tracées. |
| T21 | EF-31, ENF-25 | Inscription avec rôle interne injecté. | Refus ou compte client seul. |
| T22 | EF-31, ENF-28 | Inscription avec e-mail existant, tentative de rattachement non vérifié. | Doublon/refus de rattachement ; aucune donnée révélée. |
| T23 | EF-32 | Diagnostic réalisé, devis refusé. | Diagnostic facturable selon tarif convenu. |
| T24 | EF-33, EF-34 | Échec, diagnostic 100 et frais distincts autorisés 150 ; devis 850. | Montant final 250 DH dans l'hypothèse retenue, aucune facturation automatique de 850. |
| T25 | EF-33 | Ajouter des frais fictifs/non justifiés. | Refus. |
| T26 | EF-13, ENF-27 | Nouvelle version après acceptation, tentative de reprise avant réacceptation. | Refus, ancienne version conservée. |
| T27 | EF-18, EF-19 | Acceptation du devis puis demande de pièces sans sortie. | Stock inchangé. |
| T28 | EF-07 | Gérant et réceptionniste affectent ; client tente d'affecter. | Deux premiers autorisés, client refusé. |
| T29 | ENF-26 | Deux sorties concurrentes pour la dernière unité. | Une seule réussit, stock 0. |
| T30 | ENF-26 | Deux paiements intégraux concurrents. | Un seul paiement valide. |
| T31 | EF-35, EF-25 | Dossier échoué restitué après règlement selon politique validée. | Clôturé, résultat échec conservé ; KPI succès inchangé. |
| T32 | ENF-16 | Échec simulé après écriture d'un mouvement mais avant mise à jour du stock. | Rollback complet. |

## Stratégie

Unitaires : calculs de devis et frais, sélecteurs/KPI, règles pures. Intégration Laravel : authentification et permissions, versions, transactions de stock, paiements concurrents et confidentialité. E2E : parcours nominal et parcours refus/échec. Manuels : responsive, accessibilité, serveur arrêté, F5 en ligne et soutenance. Minimum académique : six tests réussis, non un plafond.

Les critères sans test nommé restent à détailler avant validation finale.
