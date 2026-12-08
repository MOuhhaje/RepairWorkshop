# Exigences non fonctionnelles — v0.11

ENF-01–34 conservées et actualisées. Seuils proposés et environnement à définir ; aucun test exécuté.

| ID | Qualité | Priorité | Exigence | Critère d'acceptation |
| --- | --- | --- | --- | --- |
| ENF-01 | Sécurité | M | Protéger les mots de passe. | Hash sécurisé côté serveur ; aucun mot de passe en clair dans la base, les réponses ou logs. |
| ENF-02 | Autorisation | M | Contrôler rôle, ressource et phase côté Laravel. | Réceptionniste ne peut annuler après démarrage ni décider abandon ; aucun personnel ne valide accord client. |
| ENF-03 | Confidentialité | M | Isoler les données clients et limiter celles du stock. | Deux comptes ne voient pas leurs données mutuelles ; gestionnaire stock voit uniquement données nécessaires aux pièces. |
| ENF-04 | Transport | M | Protéger les communications et secrets. | HTTPS en ligne ; aucun secret serveur dans le bundle ni dans Git. |
| ENF-05 | Validation | M | Valider toutes les entrées côté serveur. | Payload invalide rejeté sans écriture partielle ; message exploitable. |
| ENF-06 | Performance | S | Limiter les temps de chargement. | Objectif proposé : p95 < 2 s sur parcours principaux, avec environnement, réseau et jeu de données documentés. |
| ENF-07 | Capacité | S | Supporter les recherches et filtres sur un volume représentatif. | Jeu proposé de 1 000 dossiers : recherche et filtres corrects ; vérifier la stratégie de pagination sans filtrage incomplet. |
| ENF-08 | Résilience | M | Gérer les indisponibilités réseau. | Serveur arrêté : erreur explicite et nouvelle tentative possible, aucune confirmation fictive. |
| ENF-09 | Persistance | M | Conserver les données validées. | Après F5 et redémarrage applicatif, les données persistées restent disponibles. |
| ENF-10 | Responsive | M | Rendre les écrans principaux utilisables sur mobile et desktop. | Tests aux largeurs proposées 360, 768, 1440 px sans débordement global. |
| ENF-11 | États UI | M | Afficher chargement, erreur, vide et rempli. | Les quatre états sont déclenchables sur chaque écran chargeant des données. |
| ENF-12 | Ergonomie des erreurs | M | Afficher le motif des refus métier. | Au moins trois refus métier distincts démontrables avec message compréhensible. |
| ENF-13 | Accessibilité | S | Permettre la navigation clavier. | Labels associés aux champs, focus visible et contrôles utilisables au clavier. |
| ENF-14 | Cohérence visuelle | S | Uniformiser les composants. | Revue des formulaires, boutons, tableaux et statuts selon charte validée. |
| ENF-15 | Intégrité référentielle | M | Éviter les relations orphelines. | Création d'un dossier, devis ou paiement lié à une entité inexistante refusée. |
| ENF-16 | Atomicité | M | Cohérence réservations complètes, annulations, sorties/retours/pertes et corrections financières. | Échec d'une référence ou écriture liée : rollback complet de l'opération ; aucune réservation partielle ni correction orpheline. Affectation initiale et première finalisation atomiques, sans doublon. Remplacement et rectification atomiques ; relance complète atomique. |
| ENF-17 | Exactitude monétaire | M | Montants MAD exacts, CUMP historique, plafond dernier accepté et dette. | Calcul exact, frais réels plafonnés, diagnostic unique ; remboursement net/dette exacts et arrondis documentés. D38-A–B : DECIMAL(15,2) MAD et DECIMAL(19,6) coûts, Brick Math exact, HALF_UP au poste MAD et CUMP six décimales ; aucun flottant. Vérifier les bornes et vecteurs avant implémentation. |
| ENF-18 | Traçabilité | M | Tracer accords numériques, annulations, sorties/retours/pertes, abandon et corrections. | Date/heure serveur, auteurs, motifs, montant historique et liens préservés ; décision de dette vérifiable. Investigations, interventions et résultat INTERROMPU traçables. Rectification trace ancien/nouveau, auteur, date, motif et preuves ; activation/désactivation et fin explicite tracées. |
| ENF-19 | Sauvegarde | S | Pouvoir restaurer les données. | Restaurer une sauvegarde sur environnement de test et vérifier les données. |
| ENF-20 | Modularité | M | Séparer les domaines métier. | Responsabilités des modules et slices identifiables en revue. |
| ENF-21 | Réutilisabilité | M | Réutiliser composants et hooks. | Deux hooks personnalisés utilisés chacun deux fois au minimum. |
| ENF-22 | Testabilité | M | Automatiser les tests. | Au moins six tests passent ; couvrir les refus critiques en priorité. |
| ENF-23 | Compatibilité | S | Supporter les navigateurs principaux. | Parcours principaux validés sur Chrome, Firefox et Edge (cible proposée). |
| ENF-24 | Documentation | M | Rendre le projet installable par un tiers. | Installation et lancement réussis en suivant uniquement le README. |
| ENF-25 | Protection inscription | M | Limiter abus et élévation de privilèges. | Rôle injecté refusé ou neutralisé ; rôle client unique, limite de tentatives à définir. |
| ENF-26 | Concurrence | M | Empêcher doubles réservations, sorties, corrections et conflits de transitions. | Une seule réservation/encaissement/correction concurrente admissible ; annulation et démarrage concurrents recontrôlés atomiquement. Deux affectations ou finalisations concurrentes ne créent qu'une instance. Conflits remplacement/décision, rectification/paiement/restitution et relances recontrôlés. |
| ENF-27 | Intégrité des devis | M | Préserver versions et délais. | Accepté immuable ; version obsolète/expirée non acceptable ; historique préservé. |
| ENF-28 | Identité client | M | Vérifier compte avant accès et nouveau dossier, sans liaison historique. | Compte non vérifié ou ancienne fiche non liée refusés à la création de dossier même par employé. |
| ENF-29 | Intégrité du stock | M | Maintenir invariants et consommation présumée. | 0 ≤ réservé ≤ physique ; disponible = physique − réservé ; retours + pertes liées ≤ sortie ; aucun double décrément. |
| ENF-30 | Audit financier | M | Distinguer erreur, remboursement effectif et décision de dette. | Original préservé, correction unique ; net et dette cohérents, clôture technique intacte. |
| ENF-31 | Validité temporelle | M | Contrôler les échéances serveur indépendamment du client. | Un changement d'horloge navigateur ne permet pas d'accepter un devis expiré ; date et fuseau de référence documentés. |
| ENF-32 | Vérification e-mail | M | Sécuriser la confirmation du compte. | Lien à durée limitée, usage unique, associé au compte ; aucun accès métier avant vérification ; durée à fixer. |
| ENF-33 | Preuve d'accord | M | Préserver l'identité et l'intégrité de l'accord numérique. | Accord attribué au client propriétaire vérifié, horodatage serveur et montant historique immuables ; acteur tiers ou falsification refusés. |
| ENF-34 | Intégrité du cycle de vie | M | Préserver séparation annulation, abandon, restitution et clôture. | Annulation ne marque pas restitué ; correction post-clôture n'altère pas résultat technique ni restitution ; transitions concurrentes revalidées. Absence de situation distincte de zéro ; interruption distincte d'échec ; planification distincte du démarrage. Fin sans travaux distincte d'annulation après début ; intervention terminée non rouverte ; montant rectifiable uniquement avant historique paiement/remise. |
