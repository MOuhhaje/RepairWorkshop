# Exigences fonctionnelles — v0.5

Identifiants EF-01–35 conservés ; EF-36–44 ajoutés. M = Must, S = Should, C = Could. Priorités proposées sauf obligations et décisions validées ; aucune fonctionnalité déclarée réalisée.

| ID | Domaine | Acteur | Priorité | Exigence |
| --- | --- | --- | --- | --- |
| EF-01 | Authentification | Tous | M | Se connecter et se déconnecter. |
| EF-02 | Autorisation | Système | M | Appliquer un rôle unique et les droits par ressource de la matrice validée dans Laravel. |
| EF-03 | Utilisateurs | Gérant | M | Gérer les comptes internes, leur rôle unique, activation et désactivation. |
| EF-04 | Clients | Gérant, réceptionniste | M | CRUD des fiches clients sous contraintes d'historique ; aucune liaison aux anciennes fiches par inscription MVP. |
| EF-05 | Appareils | Gérant, réceptionniste | M | Enregistrer et consulter les appareils de toutes catégories électroniques ; modifier les données autorisées. |
| EF-06 | Dossiers | Gérant, réceptionniste | M | Créer et consulter un dossier de réparation. |
| EF-07 | Affectation | Gérant, réceptionniste | M | Affecter un technicien actif à un dossier. |
| EF-08 | Dossiers affectés | Technicien | M | Consulter les dossiers affectés au technicien. |
| EF-09 | Diagnostic | Technicien affecté | M | Enregistrer le diagnostic après accord préalable sur le tarif et consigner le résultat. |
| EF-10 | Calcul du devis | Gérant, réceptionniste | M | Calculer le total MAD : diagnostic inclus une fois, pièces, main-d'œuvre, autres lignes autorisées, remises gérant ; sans calcul TVA. |
| EF-11 | Soumission | Gérant, réceptionniste | M | Soumettre le devis en vigueur avec date d'expiration selon durée configurable. |
| EF-12 | Décision client | Client | M | Accepter ou refuser une version en vigueur soumise et non expirée ; acceptation déclenche le processus de réservation. |
| EF-13 | Versionnement | Gérant, réceptionniste | M | Conserver les versions ; remplacer le devis et demander nouvel accord avant reprise des travaux concernés. |
| EF-14 | Démarrage | Technicien affecté | M | Contrôler devis accepté, diagnostic, affectation, pièces réservées/sorties et disponibilités requises avant intervention. |
| EF-15 | Statuts | Personnel autorisé | M | Mettre à jour le cycle de réparation et tracer les changements. |
| EF-16 | Tests techniques | Technicien | M | Enregistrer le résultat des tests et l'issue technique. |
| EF-17 | Références stock | Gérant, gestionnaire de stock | M | CRUD des références de pièces de rechange. |
| EF-18 | Mouvements | Gérant, gestionnaire de stock | M | Enregistrer entrées, sorties effectives liées aux réservations, retours, pertes et corrections traçables. |
| EF-19 | Demande de pièces | Technicien, gestionnaire de stock | M | Demander les pièces, consulter disponibilités et traiter les besoins après acceptation ; attente si réservation impossible. |
| EF-20 | Alerte de stock | Système | S | Signaler le stock disponible au seuil minimal ou en dessous (convention proposée). |
| EF-21 | Paiement | Gérant, réceptionniste | M | Enregistrer sur place un paiement intégral unique en espèces, exactement égal au montant dû positif. |
| EF-22 | Correction paiement | Gérant | M | Annuler une erreur d'encaissement et enregistrer un remboursement intégral effectif, sans effacer l'historique. |
| EF-23 | Restitution après succès | Gérant, réceptionniste | M | Restituer après tests validés et paiement intégral si dû, ou sans paiement si montant nul ; clôturer. |
| EF-24 | Espace client | Client vérifié | M | Consulter ses propres appareils, dossiers, devis, paiements et reçus, sans accès aux anciennes fiches non liées. |
| EF-25 | Tableau de bord | Gérant | M | Calculer au moins quatre KPI ; distinguer succès, échec, encaissements nets et sommes dues. |
| EF-26 | Recherche et filtres | Personnel autorisé | M | Rechercher les dossiers et combiner statut et technicien avec URL partageable. |
| EF-27 | Historique | Personnel autorisé | S | Consulter les événements de statut et les mouvements de stock. |
| EF-28 | Documents | Personnel autorisé, client pour ses documents | M | Générer et imprimer devis et reçus en MAD, sans calcul TVA ; reçu après encaissement. |
| EF-29 | Notifications | Système | C | Notifier les événements configurés. |
| EF-30 | Export | Gérant | C | Exporter les données autorisées vers Excel. |
| EF-31 | Inscription autonome | Client non connecté | M | Créer un compte client à rôle unique et vérifier l'e-mail ; créer une fiche nouvelle sans rattachement historique. |
| EF-32 | Diagnostic payant | Gérant, réceptionniste, technicien | M | Conserver tarif par catégorie accepté avant diagnostic, facturer une fois réalisé et l'inclure au devis. |
| EF-33 | Frais d'échec | Gérant, réceptionniste | M | Enregistrer frais réels justifiés et autorisés, diagnostic inclus, plafonnés au devis accepté applicable. |
| EF-34 | Montant final dû | Système, personnel autorisé | M | Calculer et figer le montant final selon issue, en MAD ; contrôler plafond et absence de double comptage. |
| EF-35 | Restitution sans réparation | Gérant, réceptionniste | M | Clôturer un dossier refusé, annulé ou échoué après règlement intégral si dû, sinon sans paiement ; conserver issue. |
| EF-36 | Tarifs du diagnostic | Gérant | M | Configurer un tarif par catégorie et conserver les valeurs historiques. |
| EF-37 | Accord diagnostic | Personnel autorisé, client | M | Enregistrer l'accord préalable sur le tarif annoncé avant toute réalisation du diagnostic. |
| EF-38 | Réservations | Système, gérant, gestionnaire de stock | M | Réserver après acceptation, afficher physique/réservé/disponible et contrôler la disponibilité. |
| EF-39 | Libération des réservations | Système, gérant, gestionnaire de stock | M | Libérer les quantités non sorties lors d'annulation, remplacement ou clôture ; éviter réservations orphelines. |
| EF-40 | Valorisation CUMP | Système, gestionnaire de stock | M | Calculer le coût moyen à chaque entrée valorisée et conserver le coût historique de sortie/retour. |
| EF-41 | Validité du devis | Gérant, système | M | Configurer la durée (15 jours par défaut), figer l'échéance à la soumission et refuser acceptation expirée. |
| EF-42 | Remises | Gérant | M | Appliquer une remise autorisée avant acceptation ; après accord, réviser le devis et demander une nouvelle acceptation. |
| EF-43 | Suivi des corrections financières | Gérant, réceptionniste en lecture | M | Consulter l'encaissement, annulation/remboursement et dette exigible ; autoriser un nouvel encaissement uniquement si dû. |
| EF-44 | Abandon du dossier | Gérant | S | Conserver un dossier abandonné ouvert jusqu'à décision autorisée sans destruction, revente ou effacement automatique. |

Voir [critères](04-acceptance-criteria.md), [traçabilité](05-traceability-matrix.md) et [règles](00-decisions-regles-metier.md).
