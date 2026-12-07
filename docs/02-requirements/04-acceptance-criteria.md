# Critères d'acceptation — v0.5

Un CA par EF de même numéro ; les ENF et CT portent leurs propres critères. Les valeurs tarifaires sont fictives ; les conventions non validées sont signalées dans les politiques. Résultats attendus uniquement.

| Critère | Exigence | Condition synthétique |
| --- | --- | --- |
| CA-01 | EF-01 | Identifiants valides : session ouverte ; invalides ou compte désactivé : refus ; déconnexion : session invalidée. |
| CA-02 | EF-02 | Requête hors rôle ou ressource refusée côté API ; un utilisateur ne possède qu'un rôle ; gérant ne peut accepter pour le client. |
| CA-03 | EF-03 | E-mail dupliqué refusé ; compte désactivé bloqué ; assignation de plusieurs rôles refusée. |
| CA-04 | EF-04 | CRUD possible sans dépendance bloquante ; historique conservé ; aucune liaison publique à une ancienne fiche. |
| CA-05 | EF-05 | Sans client associé : refus ; plusieurs appareils par client acceptés. |
| CA-06 | EF-06 | Un seul appareil par dossier ; deuxième dossier actif pour le même appareil refusé. |
| CA-07 | EF-07 | Les deux rôles peuvent affecter ; un non-technicien ou un rôle non autorisé est refusé. |
| CA-08 | EF-08 | Les dossiers affectés sont visibles ; l'accès aux autres dossiers est refusé selon la matrice proposée. |
| CA-09 | EF-09 | Sans accord sur tarif, diagnostic bloqué ; diagnostic enregistré avant devis. |
| CA-10 | EF-10 | Diagnostic 100 + pièces 350 + main-d'œuvre 150 = 600 MAD ; diagnostic compté une fois ; remises réservées gérant ; prix/quantités invalides refusés. |
| CA-11 | EF-11 | Devis valide soumis, date d'expiration fixée et visible au client propriétaire. |
| CA-12 | EF-12 | Client propriétaire vérifié décide sur version en vigueur soumise non expirée ; acceptation lance réservation, refus ne déclenche pas réparation. |
| CA-13 | EF-13 | Ancienne version acceptée inchangée ; travaux concernés suspendus ; nouvelle version soumise et réacceptée ; réservations non sorties de l'ancienne libérées selon convention. |
| CA-14 | EF-14 | Sans accord, diagnostic, affectation ou pièces requises réservées/sorties pour le dossier, travaux concernés bloqués ; absence de pièces requises ne bloque pas. |
| CA-15 | EF-15 | Transition interdite refusée ; changement valide conserve date et responsable ; dossier annulé non repris directement. |
| CA-16 | EF-16 | Sans tests réussis, résultat succès interdit ; échec enregistré sans le déclarer réparé. |
| CA-17 | EF-17 | Référence dupliquée refusée ; référence sans historique ni dépendance supprimable ; avec mouvements : refus de suppression définitive. |
| CA-18 | EF-18 | Physique 10 réservé 3 : sortie 3 donne physique 7 réservé 0 disponible 7 ; sortie supérieure refusée ; retour non consommé lié à sortie ; mouvements tracés. |
| CA-19 | EF-19 | Demande seule ne modifie pas physique ni réservé ; après acceptation et insuffisance dossier en attente. |
| CA-20 | EF-20 | Seuil 5 : alerte si disponible ≤ 5 ; convention de seuil proposée. |
| CA-21 | EF-21 | 850 MAD dus : 850 espèces accepté une fois ; zéro, négatif, partiel, excédent, carte, virement et doublon refusés. |
| CA-22 | EF-22 | Gérant seul annule une erreur ou enregistre un remboursement intégral réellement effectué ; original, auteur, motif, montant et date conservés ; double correction refusée. |
| CA-23 | EF-23 | Tests validés et paiement complet si dû ; zéro dû sans paiement ; restitution datée et clôture ; dossier non modifiable directement. |
| CA-24 | EF-24 | Client vérifié lit ses ressources nouvelles uniquement ; anciens dossiers non rattachés ; autres clients refusés API/UI. |
| CA-25 | EF-25 | KPI exacts sur jeu connu ; un échec restitué n'est pas succès ; annulation d'erreur/remboursement répercutés dans encaissements nets selon définition KPI. |
| CA-26 | EF-26 | Les trois critères s'appliquent ensemble ; copie de l'URL et F5 restaurent les critères ; résultats dérivés par sélecteur. |
| CA-27 | EF-27 | Événements ordonnés, dates et responsables visibles selon permission. |
| CA-28 | EF-28 | Devis/reçu imprimables, montant MAD à deux décimales ; reçu après paiement ; document autorisé uniquement, pas de calcul TVA. |
| CA-29 | EF-29 | Destinataire autorisé reçoit la notification d'un événement prévu, sans fuite d'information. |
| CA-30 | EF-30 | L'export correspond au filtre et ne contient pas de données hors périmètre d'accès. |
| CA-31 | EF-31 | Compte CLIENT unique, e-mail vérifié avant espace, doublon refusé ; injection de rôle interne refusée ou neutralisée ; ancienne fiche jamais associée. |
| CA-32 | EF-32 | Tarif accepté 100 puis modifié à 120 : dossier garde 100 ; après diagnostic et refus, 100 dus ; diagnostic inclus une fois dans devis. |
| CA-33 | EF-33 | Frais réels justifiés, préautorisés et diagnostic total 250 sous plafond 850 : admis ; frais fictifs, retournés ou dépassement non admis. |
| CA-34 | EF-34 | Succès : devis accepté ; refus après diagnostic : diagnostic ; échec : diagnostic + frais autorisés, plafond respecté ; sans diagnostic ni frais : zéro. |
| CA-35 | EF-35 | Refus/échec avec solde dû : restitution bloquée tant que non réglé ; zéro dû : autorisée ; résultat non réussi conservé, date et auteur tracés. |
| CA-36 | EF-36 | Seul gérant modifie tarif ; catégorie possède tarif positif ; changement n'altère pas les accords déjà enregistrés. |
| CA-37 | EF-37 | Tarif annoncé et accord horodaté avant diagnostic ; absence d'accord bloque réalisation ; modalités de preuve à préciser. |
| CA-38 | EF-38 | Physique 10 et réservé 0 : devis accepté avec 3 pièces donne physique 10 réservé 3 disponible 7 ; insuffisance bloque réservation complète selon convention MVP. |
| CA-39 | EF-39 | Annulation ou remplacement libère les réservations restantes non sorties ; aucun mouvement physique ; nouvelle version requiert une nouvelle réservation après accord. |
| CA-40 | EF-40 | 10 unités à 100 + 10 à 120 : CUMP 110 MAD ; sortie à 110 conservée malgré nouvelle entrée ; retour valorisé au coût de sortie ; aucune variation CUMP à la réservation. |
| CA-41 | EF-41 | Durée par défaut 15 jours ; modification de configuration n'altère pas une échéance déjà fixée ; acceptation à/après expiration refusée selon convention d'instant ; devis accepté avant échéance demeure valide pour travaux convenus. |
| CA-42 | EF-42 | Réceptionniste ne peut appliquer une remise ; gérant autorisé ; total négatif refusé ; remise après acceptation requiert version et accord nouveaux. |
| CA-43 | EF-43 | Remboursement intégral enregistré une seule fois ; dette corrigée et encaissement net vérifiables ; aucun nouvel encaissement si rien n'est dû ; historique de restitution intact. |
| CA-44 | EF-44 | Dossier abandonné reste ouvert en attente de décision ; aucun effacement, revente ni destruction automatique. |
