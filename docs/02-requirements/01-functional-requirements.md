# Exigences fonctionnelles — v0.4

Chaque exigence conserve son identifiant de phase 2 ; EF-31 à EF-35 sont ajoutées. M = Must, S = Should, C = Could. Les priorités et critères dérivés restent proposés, sauf les décisions validées et obligations du cahier des charges. Aucun développement attesté.

| ID | Domaine | Acteur | Priorité | Exigence |
| --- | --- | --- | --- | --- |
| EF-01 | Authentification | Tous | M | Se connecter et se déconnecter. |
| EF-02 | Autorisation | Système | M | Contrôler les accès par rôle et par ressource dans l'API Laravel. |
| EF-03 | Utilisateurs | Gérant | M | Créer, consulter, modifier, activer et désactiver les comptes internes. |
| EF-04 | Clients | Gérant, réceptionniste | M | CRUD des clients sous contraintes d'historique. |
| EF-05 | Appareils | Gérant, réceptionniste | M | Enregistrer et consulter les appareils de toutes catégories électroniques ; modifier les données autorisées. |
| EF-06 | Dossiers | Gérant, réceptionniste | M | Créer et consulter un dossier de réparation. |
| EF-07 | Affectation | Gérant, réceptionniste | M | Affecter un technicien actif à un dossier. |
| EF-08 | Dossiers affectés | Technicien | M | Consulter les dossiers affectés au technicien. |
| EF-09 | Diagnostic | Technicien | M | Enregistrer le diagnostic et les besoins techniques. |
| EF-10 | Calcul du devis | Gérant, réceptionniste | M | Créer un devis et calculer les lignes de pièces et de main-d'œuvre, en distinguant le diagnostic. |
| EF-11 | Soumission | Gérant, réceptionniste | M | Soumettre le devis en vigueur au client propriétaire. |
| EF-12 | Décision du client | Client | M | Accepter ou refuser son devis soumis. |
| EF-13 | Versionnement | Gérant, réceptionniste | M | Créer une nouvelle version d'un devis accepté qui doit être modifié. |
| EF-14 | Démarrage | Technicien affecté | M | Démarrer ou reprendre une réparation après contrôle métier. |
| EF-15 | Statuts | Personnel autorisé | M | Mettre à jour le cycle de réparation et tracer les changements. |
| EF-16 | Tests techniques | Technicien | M | Enregistrer le résultat des tests et l'issue technique. |
| EF-17 | Références stock | Gérant, gestionnaire de stock | M | CRUD des références de pièces de rechange. |
| EF-18 | Mouvements | Gérant, gestionnaire de stock | M | Enregistrer les entrées, sorties effectives et retours autorisés, avec traçabilité. |
| EF-19 | Demande de pièces | Technicien, gestionnaire de stock | M | Demander les pièces et suivre leur disponibilité. |
| EF-20 | Alerte de stock | Système | S | Signaler les références au seuil minimal ou en dessous. |
| EF-21 | Paiement | Gérant, réceptionniste | M | Enregistrer sur place un paiement intégral unique du montant final dû. |
| EF-22 | Annulation de paiement | Personnel autorisé à définir | S | Tracer l'annulation d'un paiement erroné, sous politique à confirmer. |
| EF-23 | Restitution après succès | Gérant, réceptionniste | M | Restituer l'appareil réparé et clôturer son dossier. |
| EF-24 | Espace client | Client | M | Consulter uniquement ses appareils, dossiers, devis et paiements. |
| EF-25 | Tableau de bord | Gérant | M | Afficher au moins quatre KPI calculés à partir des données. |
| EF-26 | Recherche et filtres | Personnel autorisé | M | Rechercher les dossiers et combiner statut et technicien avec URL partageable. |
| EF-27 | Historique | Personnel autorisé | S | Consulter les événements de statut et les mouvements de stock. |
| EF-28 | Impression | Personnel autorisé | S | Imprimer devis et reçus de paiement. |
| EF-29 | Notifications | Système | C | Notifier les événements configurés. |
| EF-30 | Export | Gérant | C | Exporter les données autorisées vers Excel. |
| EF-31 | Inscription autonome | Client non connecté | M | Créer un compte client via un formulaire public et vérifier son rattachement aux dossiers existants. |
| EF-32 | Diagnostic payant | Gérant, réceptionniste, technicien | M | Enregistrer le tarif du diagnostic réalisé et le rendre facturable même sans réparation. |
| EF-33 | Frais d'échec | Gérant, réceptionniste | M | Enregistrer et justifier les frais réellement engagés lors d'un échec. |
| EF-34 | Montant final dû | Système, personnel autorisé | M | Calculer et figer le montant dû selon l'issue du dossier avant encaissement. |
| EF-35 | Restitution sans réparation | Gérant, réceptionniste | M | Clôturer un dossier refusé ou échoué avec résultat technique conservé et restitution distincte. |

Voir [critères d'acceptation](04-acceptance-criteria.md), [traçabilité](05-traceability-matrix.md) et [règles](00-decisions-regles-metier.md).
