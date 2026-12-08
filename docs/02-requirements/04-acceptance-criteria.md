# Critères d'acceptation — v0.11

CA-01–46 : un CA par EF. Critères ENF/CT dans catalogues respectifs ; valeurs fictives, résultats attendus uniquement.

| Critère | Exigence | Condition |
| --- | --- | --- |
| CA-01 | EF-01 | Identifiants valides : session ouverte ; invalides ou compte désactivé : refus ; déconnexion : session invalidée. |
| CA-02 | EF-02 | Hors rôle/ressource refusé ; rôle unique ; personnel ne valide ni accord diagnostic ni devis pour client ; réceptionniste ne peut annuler après démarrage. |
| CA-03 | EF-03 | E-mail dupliqué refusé ; compte désactivé bloqué ; assignation de plusieurs rôles refusée. Gérant seul active/désactive client ou interne ; réactivation sans changement e-mail conserve preuve. |
| CA-04 | EF-04 | CRUD sous dépendances, historique et comptes liés protégés ; aucun rattachement historique ; fiche non liée non utilisable pour nouveau dossier. |
| CA-05 | EF-05 | Sans client associé : refus ; plusieurs appareils par client acceptés. |
| CA-06 | EF-06 | Compte propriétaire CLIENT actif vérifié obligatoire ; fiche ancienne non liée, compte non vérifié ou deuxième dossier actif : refus ; un appareil par dossier. |
| CA-07 | EF-07 | Les deux rôles peuvent affecter ; un non-technicien ou un rôle non autorisé est refusé. Deuxième technicien refusé, même avant travaux ; répétition sans doublon. |
| CA-08 | EF-08 | Les dossiers affectés sont visibles ; l'accès aux autres dossiers est refusé selon la matrice proposée. Seul le technicien unique actif accède aux opérations. |
| CA-09 | EF-09 | Sans accord numérique horodaté du propriétaire, diagnostic bloqué ; diagnostic réalisé avant devis. Deux investigations conservent un seul diagnostic logique. |
| CA-10 | EF-10 | Diagnostic 100 + pièces 350 + main-d'œuvre 150 = 600 MAD ; diagnostic compté une fois ; remises réservées gérant ; prix/quantités invalides refusés. Deuxième devis logique refusé. |
| CA-11 | EF-11 | Devis valide soumis, date d'expiration fixée et visible au client propriétaire. Modification directe après soumission refusée. |
| CA-12 | EF-12 | Client propriétaire vérifié décide sur version en vigueur soumise non expirée ; acceptation lance réservation, refus ne déclenche pas réparation. Deuxième décision sur même version refusée. À échéance exacte ou après fin explicite, décision refusée. |
| CA-13 | EF-13 | Ancienne version acceptée inchangée ; travaux concernés suspendus ; nouvelle version soumise et réacceptée ; réservations non sorties de l'ancienne libérées selon convention. Versions numérotées uniques dans un seul devis. Remplacement atomique dès création de nouvelle version ; échec conserve ancien état. |
| CA-14 | EF-14 | Sans accord, diagnostic, affectation ou pièces requises réservées/sorties pour le dossier, travaux concernés bloqués ; absence de pièces requises ne bloque pas. Planification et sortie ne fixent pas le début effectif ; toutes interventions ont même affectation. Réserve requise non valide bloque démarrage ; intervention terminée non rouverte. |
| CA-15 | EF-15 | Transitions interdites refusées ; date/auteur conservés ; annulation ne vaut pas restitution/clôture ni reprise. Annulation avant travaux NON_REALISE ou après début sans conclusion INTERROMPU ; préserver ECHEC établi. Fin avant travaux par gérant/réception ; après début refus hors CU-42. |
| CA-16 | EF-16 | Sans tests réussis, résultat succès interdit ; échec enregistré sans le déclarer réparé. INTERROMPU non compté comme échec établi. Tous tests requis validés, catalogue à confirmer ; reprise après terminaison nouvelle intervention. |
| CA-17 | EF-17 | Référence dupliquée refusée ; référence sans historique ni dépendance supprimable ; avec mouvements : refus de suppression définitive. |
| CA-18 | EF-18 | Physique 10 réservé 3, sortie 3 → physique 7 réservé 0 disponible 7 et consommé présumé 3 ; retour ou perte liés et tracés ; aucune double diminution. Sortie possible sur intervention planifiée sans démarrage. Sortie avec réserve non valide refusée. |
| CA-19 | EF-19 | Demande seule ne modifie pas physique ni réservé ; après acceptation et insuffisance dossier en attente. Relance automatique à détailler. |
| CA-20 | EF-20 | Seuil 5 : alerte si disponible ≤ 5 ; convention de seuil proposée. |
| CA-21 | EF-21 | 850 MAD dus : 850 espèces accepté une fois ; zéro, négatif, partiel, excédent, carte, virement et doublon refusés. Sans situation financière créée, paiement refusé. Montant rectifié concurrent recontrôlé avant paiement. |
| CA-22 | EF-22 | Gérant seul ; annulation fictive maintient dette, remboursement effectif intégral avec motif explicite de maintien/abandon ; original préservé, double correction refusée. |
| CA-23 | EF-23 | Tests validés et paiement complet si dû ; zéro dû sans paiement ; restitution datée et clôture ; dossier non modifiable directement. Absence de situation financière interdit restitution. Rectification concurrente recontrôlée ; tous tests requis validés. |
| CA-24 | EF-24 | Client vérifié lit ses ressources nouvelles uniquement ; anciens dossiers non rattachés ; autres clients refusés API/UI. |
| CA-25 | EF-25 | KPI égaux au calcul manuel ; échec restitué exclu du succès ; encaissement fictif exclu et remboursement réel déduit une seule fois, dette selon motif. INTERROMPU ni succès ni échec établi ; absence de montant exclue des dettes exigibles. |
| CA-26 | EF-26 | Les trois critères s'appliquent ensemble ; copie de l'URL et F5 restaurent les critères ; résultats dérivés par sélecteur. |
| CA-27 | EF-27 | Événements ordonnés, dates et responsables visibles selon permission. |
| CA-28 | EF-28 | Devis/reçu imprimables, montant MAD à deux décimales ; reçu après paiement ; document autorisé uniquement, pas de calcul TVA. |
| CA-29 | EF-29 | Destinataire autorisé reçoit la notification d'un événement prévu, sans fuite d'information. |
| CA-30 | EF-30 | L'export correspond au filtre et ne contient pas de données hors périmètre d'accès. |
| CA-31 | EF-31 | Compte CLIENT unique, e-mail vérifié avant espace, doublon refusé ; injection de rôle interne refusée ou neutralisée ; ancienne fiche jamais associée. Vérification compte inactif refusée. |
| CA-32 | EF-32 | Accord numérique à 100 puis tarif 120 : dossier garde 100 ; diagnostic réalisé puis refus : 100 dus ; diagnostic inclus une fois. Une seule facturation malgré investigations. |
| CA-33 | EF-33 | Dernier accepté 600, révision 850 refusée : frais autorisés total 450 admissibles, 650 bloqués ; sans devis accepté seul diagnostic réalisé accepté ; pièce retournée exclue, perte non automatiquement facturable. Barèmes et modalités détaillées restent ouverts, plafond et justification impératifs. Frais nets sans marge ; 90 min à 120 MAD/h = 180 MAD ; perte atelier non facturable. |
| CA-34 | EF-34 | Succès : total accepté ; refus/annulation/échec selon prestations autorisées, plafond dernier accepté ; sans accord devis, seul diagnostic réalisé accepté ; sans prestation due zéro. Avant finalisation aucune situation ; création atomique unique, y compris zéro. Gérant peut rectifier avant tout paiement historique et restitution/clôture avec preuves ; même situation, historique ancien/nouveau ; zéro/positif selon calcul admissible. Après paiement même corrigé refus. Base de calcul versionnée, arrondis par poste HALF_UP et dépassement du plafond bloquant. |
| CA-35 | EF-35 | Annulé/échoué/refusé non restituable tant que dette due non réglée ; zéro sans paiement ; résultat et date/auteur conservés. INTERROMPU restituable si conditions ; absence de montant finalisé bloquante. Fin explicite et rectification concurrente contrôlées. |
| CA-36 | EF-36 | Seul gérant modifie tarif ; catégorie possède tarif positif ; changement n'altère pas les accords déjà enregistrés. |
| CA-37 | EF-37 | Client vérifié propriétaire accepte montant depuis espace ; date/heure serveur et montant figés ; accord employé/tiers refusé, diagnostic bloqué si absent. |
| CA-38 | EF-38 | Physique 10, besoin 3 : réservé 3 disponible 7 ; si l'une des références manque aucune nouvelle réservation partielle, accord conservé. Durée configurable ; expiration/relance à spécifier ; aucune réserve partielle ni doublon. |
| CA-39 | EF-39 | Annulation/remplacement/clôture libère le non sorti ; abandon validé si inutile ; pas de mouvement physique ; nouvelle version exige accord. Réserve non valide inutilisable ; traitement du restant à détailler sans altérer physique/accord. |
| CA-40 | EF-40 | 10 unités à 100 + 10 à 120 : CUMP 110 MAD ; sortie à 110 conservée malgré nouvelle entrée ; retour valorisé au coût de sortie ; aucune variation CUMP à la réservation. CUMP à 6 décimales HALF_UP ; stock nul → CUMP zéro ; retour au coût historique ; ajustement négatif ne viole pas les réserves. |
| CA-41 | EF-41 | Durée par défaut 15 jours ; modification de configuration n'altère pas une échéance déjà fixée ; acceptation à/après expiration refusée selon convention d'instant ; devis accepté avant échéance demeure valide pour travaux convenus. À échéance exacte refus ; accord antérieur valide. |
| CA-42 | EF-42 | Réceptionniste ne peut appliquer une remise ; gérant autorisé ; total négatif refusé ; remise après acceptation requiert version et accord nouveaux. Remise fixe MAD hors diagnostic, montant ≤ sous-total réparation ; pas de seconde déduction des frais réels. Après soumission nouvelle version obligatoire. |
| CA-43 | EF-43 | 850 reçu puis remboursé 850 : net 0 ; dette 850 si maintenue ou 0 si abandon motivé ; annulation fictive maintient dette ; restitution historique inchangée. Historique rectifications consultable sans confusion avec remboursements. |
| CA-44 | EF-44 | Réceptionniste signale mais ne décide pas ; gérant décide ; sans fin autorisée reste ouvert ; restitution par gérant/réceptionniste, aucune disposition automatique. |
| CA-45 | EF-45 | Avant travaux gérant/réceptionniste autorisés ; après démarrage gérant seul ; après succès/clôture refus ; annulation conserve historique, libère réserve non sortie et prépare frais sans restitution/clôture. Après travaux sans conclusion, résultat INTERROMPU ; résultat établi préservé. Fin sans travaux ne contourne pas D24. |
| CA-46 | EF-46 | Sortie 4, retour 1, perte liée 1 : consommé présumé 2 ; retour augmente physique, perte liée ne le réduit pas à nouveau ; cumul >4 refusé ; aucune consommation séparée requise. |
