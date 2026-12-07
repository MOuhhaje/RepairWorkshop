# Exigences non fonctionnelles — v0.5

Seuils de performance, navigateurs et environnement restent proposés ; contrôles de sécurité/intégrité côté Laravel et base. Aucune mesure ni test exécuté.

| ID | Qualité | Priorité | Exigence | Critère d'acceptation |
| --- | --- | --- | --- | --- |
| ENF-01 | Sécurité | M | Protéger les mots de passe. | Hash sécurisé côté serveur ; aucun mot de passe en clair dans la base, les réponses ou logs. |
| ENF-02 | Autorisation | M | Appliquer rôle unique et matrice de permissions côté Laravel. | Accès hors rôle/ressource refusé ; aucun cumul de rôles. |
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
| ENF-16 | Atomicité | M | Garantir cohérence des réservations, mouvements et corrections financières. | Échec transactionnel : aucune réservation ou sortie partielle ni écriture financière orpheline. |
| ENF-17 | Exactitude monétaire | M | Garantir montants MAD exacts à deux décimales, coût CUMP historique et plafond. | Calcul exact sans flottant monétaire, diagnostic unique, frais plafonnés, CUMP et arrondis documentés. |
| ENF-18 | Traçabilité | M | Tracer accords, versions, réservations, sorties, coûts et corrections. | Dates, auteurs, motifs, prix historiques et liens consultables selon permissions. |
| ENF-19 | Sauvegarde | S | Pouvoir restaurer les données. | Restaurer une sauvegarde sur environnement de test et vérifier les données. |
| ENF-20 | Modularité | M | Séparer les domaines métier. | Responsabilités des modules et slices identifiables en revue. |
| ENF-21 | Réutilisabilité | M | Réutiliser composants et hooks. | Deux hooks personnalisés utilisés chacun deux fois au minimum. |
| ENF-22 | Testabilité | M | Automatiser les tests. | Au moins six tests passent ; couvrir les refus critiques en priorité. |
| ENF-23 | Compatibilité | S | Supporter les navigateurs principaux. | Parcours principaux validés sur Chrome, Firefox et Edge (cible proposée). |
| ENF-24 | Documentation | M | Rendre le projet installable par un tiers. | Installation et lancement réussis en suivant uniquement le README. |
| ENF-25 | Protection inscription | M | Limiter abus et élévation de privilèges. | Rôle injecté refusé ou neutralisé ; rôle client unique, limite de tentatives à définir. |
| ENF-26 | Concurrence | M | Empêcher surréservation, double sortie, double paiement ou remboursement. | Deux réservations sur dernière unité : une seule réussit ; doubles sorties/encaissements/corrections refusés. |
| ENF-27 | Intégrité des devis | M | Préserver versions et délais. | Accepté immuable ; version obsolète/expirée non acceptable ; historique préservé. |
| ENF-28 | Identité client | M | Vérifier e-mail et exclure liaison historique. | Compte non vérifié bloqué ; vérifié n'accède pas à une ancienne fiche même si coordonnées concordent. |
| ENF-29 | Intégrité du stock | M | Maintenir invariants physique/réservé/disponible. | Après tout mouvement, 0 ≤ réservé ≤ physique et disponible = physique − réservé ; coût historique inchangé. |
| ENF-30 | Audit financier | M | Distinguer annulation d'erreur et remboursement effectif. | Original préservé ; une seule correction effective par transaction ; encaissements nets et dette cohérents. |
| ENF-31 | Validité temporelle | M | Contrôler les échéances serveur indépendamment du client. | Un changement d'horloge navigateur ne permet pas d'accepter un devis expiré ; date et fuseau de référence documentés. |
| ENF-32 | Vérification e-mail | M | Sécuriser la confirmation du compte. | Lien à durée limitée, usage unique, associé au compte ; aucun accès métier avant vérification ; durée à fixer. |
