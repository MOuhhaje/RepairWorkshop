# Exigences non fonctionnelles — v0.4

Les seuils de performance, volumes, navigateurs et niveaux de priorité sont proposés ; pas de mesures effectuées. Les critères de sécurité et d'intégrité doivent être vérifiés via Laravel et la base de données, pas uniquement via React.

| ID | Qualité | Priorité | Exigence | Critère d'acceptation |
| --- | --- | --- | --- | --- |
| ENF-01 | Sécurité | M | Protéger les mots de passe. | Hash sécurisé côté serveur ; aucun mot de passe en clair dans la base, les réponses ou logs. |
| ENF-02 | Autorisation | M | Appliquer les permissions côté API Laravel, pas seulement dans React. | Requête directe hors rôle ou périmètre refusée ; aucune modification ni donnée interdite. |
| ENF-03 | Confidentialité | M | Isoler les données des clients. | Tests avec deux comptes : aucun dossier, document ou paiement d'autrui accessible. |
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
| ENF-16 | Atomicité | M | Garantir des opérations cohérentes sur stock et paiement. | Échec simulé en cours de transaction : aucune écriture partielle ni variation de stock orpheline. |
| ENF-17 | Exactitude monétaire | M | Calculer et comparer les montants avec précision décimale. | Cas à deux décimales exacts ; aucun flottant imprécis dans les comparaisons ; aucun double comptage du diagnostic. |
| ENF-18 | Traçabilité | M | Tracer les opérations sensibles. | Dates, auteurs, versions de devis, sorties, frais et paiements retrouvables. |
| ENF-19 | Sauvegarde | S | Pouvoir restaurer les données. | Restaurer une sauvegarde sur environnement de test et vérifier les données. |
| ENF-20 | Modularité | M | Séparer les domaines métier. | Responsabilités des modules et slices identifiables en revue. |
| ENF-21 | Réutilisabilité | M | Réutiliser composants et hooks. | Deux hooks personnalisés utilisés chacun deux fois au minimum. |
| ENF-22 | Testabilité | M | Automatiser les tests. | Au moins six tests passent ; couvrir les refus critiques en priorité. |
| ENF-23 | Compatibilité | S | Supporter les navigateurs principaux. | Parcours principaux validés sur Chrome, Firefox et Edge (cible proposée). |
| ENF-24 | Documentation | M | Rendre le projet installable par un tiers. | Installation et lancement réussis en suivant uniquement le README. |
| ENF-25 | Protection inscription | M | Limiter les abus et l'élévation de privilèges. | Tests : role=admin refusé ou ignoré au profit du rôle client ; tentatives répétées limitées selon seuil à définir. |
| ENF-26 | Concurrence | M | Empêcher les doubles écritures sur stock et paiement. | Deux demandes concurrentes sur une unité : une seule réussit ; double encaissement concurrent : un seul paiement valide. |
| ENF-27 | Intégrité des devis | M | Conserver l'historique des versions et décisions. | Une version acceptée reste identique après création d'une nouvelle version ; accepter une version obsolète est refusé. |
| ENF-28 | Identité client | M | Éviter les rattachements frauduleux aux fiches existantes. | Un compte non vérifié ne peut revendiquer ni lire les dossiers d'une fiche existante ; méthode de preuve à définir. |

