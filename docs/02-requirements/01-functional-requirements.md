# Exigences fonctionnelles — v0.9

EF-01–46 conservées et actualisées selon D32–D38. M = Must, S = Should, C = Could. Aucune implémentation attestée.

| ID | Domaine | Acteur | Priorité | Exigence |
| --- | --- | --- | --- | --- |
| EF-01 | Authentification | Tous | M | Se connecter et se déconnecter. |
| EF-02 | Autorisation | Système | M | Contrôler rôle unique, ressource, phase avant/après démarrage et décisions réservées au gérant ; empêcher accord par personnel. |
| EF-03 | Utilisateurs | Gérant | M | Gérer les comptes internes, leur rôle unique, activation et désactivation. |
| EF-04 | Clients | Gérant, réceptionniste | M | CRUD des fiches sous contraintes d'historique ; conserver anciennes fiches sans rattachement ; nouveaux dossiers seulement pour compte vérifié. |
| EF-05 | Appareils | Gérant, réceptionniste | M | Enregistrer et consulter les appareils de toutes catégories électroniques ; modifier les données autorisées. |
| EF-06 | Dossiers | Gérant, réceptionniste | M | Créer un dossier seulement pour appareil d'un client actif vérifié ; consulter selon autorisations. |
| EF-07 | Affectation | Gérant, réceptionniste | M | Affecter un technicien actif à un dossier. Affectation initiale unique, aucun remplacement. |
| EF-08 | Dossiers affectés | Technicien | M | Consulter les dossiers affectés au technicien. Accès du technicien unique ; compte inactif bloque actions. |
| EF-09 | Diagnostic | Technicien affecté | M | Réaliser/enregistrer uniquement après accord numérique horodaté du propriétaire. Un diagnostic logique, investigations complémentaires tracées. |
| EF-10 | Calcul du devis | Gérant, réceptionniste | M | Calculer le total MAD : diagnostic inclus une fois, pièces, main-d'œuvre, autres lignes autorisées, remises gérant ; sans calcul TVA. Un devis logique par dossier. |
| EF-11 | Soumission | Gérant, réceptionniste | M | Soumettre le devis en vigueur avec date d'expiration selon durée configurable. |
| EF-12 | Décision client | Client | M | Accepter ou refuser une version en vigueur soumise et non expirée ; acceptation déclenche le processus de réservation. Une décision terminale par version. |
| EF-13 | Versionnement | Gérant, réceptionniste | M | Conserver les versions ; remplacer le devis et demander nouvel accord avant reprise des travaux concernés. Numéros uniques par devis logique ; aucun second devis. |
| EF-14 | Démarrage | Technicien affecté | M | Contrôler devis accepté, diagnostic, affectation, pièces réservées/sorties et disponibilités requises avant intervention. Intervention planifiée avant sortie possible, début effectif distinct ; toutes interventions du même technicien. |
| EF-15 | Statuts | Personnel autorisé | M | Tracer transitions autorisées, distinguer annulation, résultat technique, restitution et clôture ; aucune reprise d'annulé. INTERROMPU si annulation après début sans conclusion ; résultat établi conservé. |
| EF-16 | Tests techniques | Technicien | M | Enregistrer le résultat des tests et l'issue technique. INTERROMPU distinct d'un échec établi. |
| EF-17 | Références stock | Gérant, gestionnaire de stock | M | CRUD des références de pièces de rechange. |
| EF-18 | Mouvements | Gérant, gestionnaire de stock | M | Tracer entrées, sorties réservées présumées consommées, retours et pertes liés aux sorties, pertes en stock et ajustements ; pas de double décrément. Sortie liée à intervention planifiée ou en cours ; ne marque pas début. |
| EF-19 | Demande de pièces | Technicien, gestionnaire de stock | M | Demander les pièces, consulter disponibilités et traiter les besoins après acceptation ; attente si réservation impossible. |
| EF-20 | Alerte de stock | Système | S | Signaler le stock disponible au seuil minimal ou en dessous (convention proposée). |
| EF-21 | Paiement | Gérant, réceptionniste | M | Enregistrer sur place un paiement intégral unique en espèces, exactement égal au montant dû positif. Situation financière existante et montant finalisé requis. |
| EF-22 | Correction paiement | Gérant | M | Distinguer annulation fictive et remboursement réel intégral ; tracer motif et décision de dette, conserver original. |
| EF-23 | Restitution après succès | Gérant, réceptionniste | M | Restituer après tests validés et paiement intégral si dû, ou sans paiement si montant nul ; clôturer. Situation financière créée et solde nul exigés. |
| EF-24 | Espace client | Client vérifié | M | Consulter ses propres appareils, dossiers, devis, paiements et reçus, sans accès aux anciennes fiches non liées. |
| EF-25 | Tableau de bord | Gérant | M | Calculer KPI, encaissements nets et dette exigible après corrections ; échec restitué distinct du succès. INTERROMPU exclu des succès et échecs établis ; absence de situation exclue des dettes finalisées. |
| EF-26 | Recherche et filtres | Personnel autorisé | M | Rechercher les dossiers et combiner statut et technicien avec URL partageable. |
| EF-27 | Historique | Personnel autorisé | S | Consulter les événements de statut et les mouvements de stock. |
| EF-28 | Documents | Personnel autorisé, client pour ses documents | M | Générer et imprimer devis et reçus en MAD, sans calcul TVA ; reçu après encaissement. |
| EF-29 | Notifications | Système | C | Notifier les événements configurés. |
| EF-30 | Export | Gérant | C | Exporter les données autorisées vers Excel. |
| EF-31 | Inscription autonome | Client non connecté | M | Créer un compte client à rôle unique et vérifier l'e-mail ; créer une fiche nouvelle sans rattachement historique. |
| EF-32 | Diagnostic payant | Gérant, réceptionniste, technicien | M | Conserver tarif historique accepté numériquement par propriétaire avant diagnostic ; facturer si réalisé, inclure une fois dans devis. Un seul tarif facturable par diagnostic logique. |
| EF-33 | Frais d'échec | Gérant, réceptionniste | M | Enregistrer frais réels justifiés et autorisés, diagnostic compris ; dernier devis effectivement accepté comme plafond ; retours exclus, pertes non automatiquement imputées. Détails tarifaires reportés par D38. |
| EF-34 | Montant final dû | Système, personnel autorisé | M | Finaliser selon issue, y compris annulation ; sans devis accepté seul diagnostic réalisé accepté facturable ; plafond historique et absence de doublon. Créer exactement une situation financière à la première finalisation réussie, zéro inclus ; aucune avant. |
| EF-35 | Restitution sans réparation | Gérant, réceptionniste | M | Restituer après refus, annulation ou échec et règlement intégral si dû, zéro sans paiement ; conserver issue et clôture. INTERROMPU admissible sous conditions ; absence de situation bloque restitution. |
| EF-36 | Tarifs du diagnostic | Gérant | M | Configurer un tarif par catégorie et conserver les valeurs historiques. |
| EF-37 | Accord diagnostic | Client vérifié propriétaire ; personnel pour communication | M | Présenter le tarif ; recueillir exclusivement l'accord numérique explicite du client dans son espace, horodaté côté serveur, avant diagnostic. |
| EF-38 | Réservations | Système, gérant, gestionnaire de stock | M | Réserver atomiquement tous besoins restants après acceptation ; si insuffisance aucune nouvelle réserve partielle, accord conservé. |
| EF-39 | Libération des réservations | Système, gérant, gestionnaire de stock | M | Libérer restant non sorti lors annulation, remplacement, clôture ou abandon validé si inutile. |
| EF-40 | Valorisation CUMP | Système, gestionnaire de stock | M | Calculer le coût moyen à chaque entrée valorisée et conserver le coût historique de sortie/retour. Précision interne/arrondi à définir en conception technique (D38). |
| EF-41 | Validité du devis | Gérant, système | M | Configurer la durée (15 jours par défaut), figer l'échéance à la soumission et refuser acceptation expirée. |
| EF-42 | Remises | Gérant | M | Appliquer une remise autorisée avant acceptation ; après accord, réviser le devis et demander une nouvelle acceptation. Format et portée de remise à définir (D38). |
| EF-43 | Suivi des corrections financières | Gérant, réceptionniste en lecture | M | Consulter encaissements nets, corrections, motif de maintien/abandon de dette ; nouvel encaissement seulement si exigible ; historique restitution intact. |
| EF-44 | Abandon du dossier | Gérant ; réceptionniste pour signalement | S | Gérant décide de l'abandon ; dossier reste ouvert sans fin autorisée ; restitution par gérant/réceptionniste via CU-33. |
| EF-45 | Annulation dossier | Gérant, réceptionniste avant travaux ; gérant seul après démarrage | M | Annuler avant succès/clôture, arrêter travaux, tracer motif/date/auteur, libérer réservations et préparer montant dû ; sans restitution ni reprise directe. Déterminer NON_REALISE ou INTERROMPU selon début si aucun résultat établi, préserver ECHEC. |
| EF-46 | Consommation présumée | Système, gérant, gestionnaire de stock | M | Dériver consommation de sorties moins retours/pertes liés ; tracer exceptions sans second décrément physique ; coût historique conservé et frais réels vérifiés. |
