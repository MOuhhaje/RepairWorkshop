# Plan de validation — v0.5

56 scénarios proposés, aucun exécuté. T01–T32 conservés et actualisés ; nouveaux scénarios T33–T56. Les conventions proposées doivent être confirmées avant tests définitifs.

| Test | Exigences | Scénario | Résultat attendu |
| --- | --- | --- | --- |
| T01 | EF-14 | Devis non accepté, tentative de réparation. | Refus, état inchangé. |
| T02 | EF-18, EF-38 | Stock physique 3, demande de réserver ou sortir 5. | Refus, aucune variation ni mouvement. |
| T03 | EF-21 | 850 DH dus, paiement 500. | Refus du paiement partiel. |
| T04 | EF-21 | Dossier déjà payé, nouveau paiement. | Refus du doublon. |
| T05 | EF-23 | Appareil réparé, tests validés, non payé. | Refus de restitution. |
| T06 | EF-24, ENF-03 | Client A demande le dossier du client B via API. | Refus sans fuite de données. |
| T07 | EF-13 | Modifier directement un devis accepté. | Refus, version initiale inchangée. |
| T08 | EF-16 | Déclarer succès sans tests validés. | Refus. |
| T09 | EF-01 | Identifiants valides. | Connexion réussie. |
| T10 | EF-01 | Compte désactivé. | Connexion refusée. |
| T11 | EF-06 | Deux dossiers actifs pour le même appareil. | Deuxième création refusée. |
| T12 | EF-10 | Diagnostic 100, pièces 350, main-d'œuvre 150. | 600 MAD, diagnostic inclus une seule fois. |
| T13 | EF-18, EF-38 | Physique 10, réserve 3, sortie effective 3. | Physique 7, réservé 0, disponible 7 ; mouvement tracé. |
| T14 | EF-26 | Recherche + statut + technicien. | Intersection exacte des critères. |
| T15 | EF-26 | Copier l'URL filtrée et actualiser. | Filtres et résultat restaurés. |
| T16 | ENF-08, ENF-11 | Serveur coupé. | Erreur, nouvelle tentative ; pas de faux succès. |
| T17 | CT-20 | F5 sur route interne déployée. | Route accessible. |
| T18 | EF-25 | Jeu connu de dossiers/paiements. | KPI égaux au calcul manuel. |
| T19 | EF-21 | 850 MAD dus, paiement unique de 850 en espèces sur place. | Paiement enregistré. |
| T20 | EF-23 | Tests validés, paiement intégral confirmé. | Restitution et clôture tracées. |
| T21 | EF-31, ENF-25 | Inscription avec rôle interne injecté. | Refus ou compte client seul. |
| T22 | EF-31, ENF-28 | Nouveau compte vérifié avec coordonnées d'une ancienne fiche ; e-mail de compte déjà pris testé séparément. | Aucun rattachement ; e-mail de compte dupliqué refusé. |
| T23 | EF-32, EF-37 | Diagnostic accepté 100, réalisé, devis refusé. | 100 MAD dus ; accord conservé. |
| T24 | EF-33, EF-34 | Échec, diagnostic 100 + frais réels autorisés 150, devis 850. | 250 MAD ; aucun double comptage. |
| T25 | EF-33 | Ajouter des frais fictifs/non justifiés. | Refus. |
| T26 | EF-13, ENF-27 | Nouvelle version après acceptation, tentative de reprise avant réacceptation. | Refus, ancienne version conservée. |
| T27 | EF-18, EF-19, EF-38 | Acceptation puis demande sans sortie ; 3 pièces nécessaires sur stock 10. | Physique 10, réservé 3, disponible 7. |
| T28 | EF-07 | Gérant et réceptionniste affectent ; client tente d'affecter. | Deux premiers autorisés, client refusé. |
| T29 | ENF-26, EF-38 | Deux réservations concurrentes pour dernière unité. | Une seule réussit ; physique 1, réservé 1, disponible 0. |
| T30 | ENF-26 | Deux paiements intégraux concurrents. | Un seul paiement valide. |
| T31 | EF-35, EF-25 | Échec restitué après règlement intégral. | Clôturé, résultat échec conservé, KPI succès inchangé. |
| T32 | ENF-16 | Échec simulé après écriture d'un mouvement mais avant mise à jour du stock. | Rollback complet. |
| T33 | EF-36, EF-32 | Tarif 100 accepté, gérant change à 120. | Dossier conserve 100. |
| T34 | EF-37, EF-09 | Diagnostic lancé sans accord préalable. | Refus. |
| T35 | EF-33, EF-34 | Diagnostic et frais justifiés total 900, plafond accepté 850. | Finalisation bloquée jusqu'à montant conforme ; pas de facturation 900. |
| T36 | EF-35, EF-23 | Montant nul, conditions techniques applicables satisfaites. | Restitution sans paiement ; transaction 0 refusée. |
| T37 | EF-35 | Refus après diagnostic, 100 dus, non payé. | Restitution bloquée. |
| T38 | EF-21 | Paiement carte ou virement. | Refus même si montant exact. |
| T39 | EF-22, EF-43, ENF-30 | Réceptionniste tente annulation puis gérant corrige une erreur. | Premier refus ; correction autorisée et tracée sans effacement. |
| T40 | EF-22, EF-43, ENF-30 | Gérant rembourse réellement 850 en espèces, puis tente seconde correction. | Remboursement intégral unique ; second refus, encaissement net recalculé. |
| T41 | EF-39, ENF-29 | Annuler une réservation restante de 3 sur physique 10. | Physique 10, réservé 0, disponible 10. |
| T42 | EF-18, ENF-29 | Retour 1 pièce non consommée issue d'une sortie de 3. | Physique +1, retour lié à sortie ; aucun retour de consommées ni excédent. |
| T43 | EF-40, ENF-17 | Entrée 10 à 120 sur 10 à 100. | CUMP 110 ; coût historique de sortie conservé. |
| T44 | EF-41, EF-12, ENF-31 | Devis non accepté après échéance ; horloge navigateur modifiée. | Acceptation refusée côté serveur. |
| T45 | EF-42, EF-13 | Réceptionniste applique remise ; gérant change remise après accord. | Premier refus ; nouvelle version et accord requis. |
| T46 | EF-31, ENF-32 | Compte créé mais e-mail non confirmé ; lien expiré ou réutilisé. | Accès métier bloqué ; lien invalide refusé. |
| T47 | EF-02, EF-03, ENF-02 | Attribution de deux rôles ou accès technicien à dossier non affecté. | Refus. |
| T48 | EF-28 | Imprimer devis 600 MAD et reçu après paiement. | Montants exacts à deux décimales, pas de calcul TVA, accès autorisé seulement. |
| T49 | EF-39, EF-13 | Remplacer devis accepté avec 3 pièces réservées non sorties. | Ancienne réserve libérée, nouvelle seulement après acceptation. |
| T50 | EF-38, ENF-16 | Devis requiert deux références, l'une insuffisante. | Aucune réservation partielle selon convention MVP ; dossier en attente. |
| T51 | EF-18, ENF-26 | Deux sorties concurrentes sur une seule unité réservée au dossier. | Une seule réussit, invariants préservés. |
| T52 | EF-44 | Dossier abandonné sans décision du gérant. | Reste ouvert, aucune suppression ou disposition automatique. |
| T53 | EF-40 | Retour d'une pièce non consommée après variation du CUMP. | Retour au coût historique de sortie, recalcul CUMP cohérent. |
| T54 | EF-43, ENF-30 | Deux remboursements simultanés sur le même encaissement. | Un seul valide, dette et encaissement net cohérents. |
| T55 | EF-33, EF-34 | Frais de pièce retournée proposés dans facture d'échec. | Ligne refusée ; diagnostic non doublé. |
| T56 | EF-41, ENF-27 | Devis accepté avant échéance, délai dépassé pendant travaux convenus. | Acceptation reste valide ; pas d'expiration rétroactive. |

## Stratégie

Unitaires : calculs MAD, plafond, remises, CUMP et KPI. Intégration Laravel : accords, permissions, inscription, expiration, concurrence, réservations, sorties, retours, corrections et rollback. E2E : parcours succès, refus, échec, zéro dû et révision. Manuels : responsive, serveur arrêté, F5, soutenance. Minimum académique : 6 tests réussis ; les autres critères devront avoir des cas complémentaires.
