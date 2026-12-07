# Critères d'acceptation — v0.4

Les critères CA-01 à CA-35 correspondent aux EF de même numéro. Les critères non fonctionnels figurent dans le catalogue ENF et les contrôles des contraintes dans CT. Tous les résultats sont attendus, pas observés.

| Critère | Exigence | Étant donné / lorsque / alors (condition synthétique) |
| --- | --- | --- |
| CA-01 | EF-01 | Identifiants valides : session ouverte ; invalides ou compte désactivé : refus ; déconnexion : session invalidée. |
| CA-02 | EF-02 | Requête directe sans permission : 403 ; non authentifiée : 401 selon le contexte. |
| CA-03 | EF-03 | E-mail dupliqué refusé ; compte désactivé ne peut plus accéder aux ressources protégées. |
| CA-04 | EF-04 | Création, lecture, modification et suppression d'une fiche sans historique ni dépendance bloquante ; sinon refus ou archivage proposé. |
| CA-05 | EF-05 | Sans client associé : refus ; plusieurs appareils par client acceptés. |
| CA-06 | EF-06 | Un seul appareil par dossier ; deuxième dossier actif pour le même appareil refusé. |
| CA-07 | EF-07 | Les deux rôles peuvent affecter ; un non-technicien ou un rôle non autorisé est refusé. |
| CA-08 | EF-08 | Les dossiers affectés sont visibles ; l'accès aux autres dossiers est refusé selon la matrice proposée. |
| CA-09 | EF-09 | Diagnostic rattaché au dossier ; soumission du devis sans diagnostic refusée. |
| CA-10 | EF-10 | 150 + 350 + 2×50 = 600 DH hors diagnostic distinct éventuel ; prix négatifs et quantités non entières ou non positives refusés. |
| CA-11 | EF-11 | Un devis valide, rattaché à un dossier diagnostiqué, devient visible au client concerné. |
| CA-12 | EF-12 | Seul le client propriétaire décide ; le refus ne déclenche aucune réparation. |
| CA-13 | EF-13 | L'ancienne version est conservée et non modifiable ; nouveau devis à accepter, une seule version en vigueur ; travaux concernés suspendus. |
| CA-14 | EF-14 | Sans devis en vigueur accepté, technicien affecté, diagnostic ou pièces indispensables disponibles : refus ; disponibilité déjà sortie affectée au dossier prise en compte selon modèle à définir. |
| CA-15 | EF-15 | Transition interdite refusée ; changement valide conserve date et responsable ; dossier annulé non repris directement. |
| CA-16 | EF-16 | Sans tests réussis, résultat succès interdit ; échec enregistré sans le déclarer réparé. |
| CA-17 | EF-17 | Référence dupliquée refusée ; référence sans historique ni dépendance supprimable ; avec mouvements : refus de suppression définitive. |
| CA-18 | EF-18 | Stock 10, sortie 3 : 7 ; sortie de 8 refusée sans mouvement ; acceptation du devis seule : stock inchangé ; date, quantité, responsable et lien dossier/intervention conservés. |
| CA-19 | EF-19 | Pièce indispensable indisponible : dossier en attente ; la demande seule ne diminue pas le stock. |
| CA-20 | EF-20 | Seuil 5 : alerte à 5 ou moins, pas à 6. |
| CA-21 | EF-21 | Pour 850 DH dus : 850 accepté une fois ; 0, 500, 900 ou doublon refusés ; aucune transaction en ligne. |
| CA-22 | EF-22 | L'original, le motif, la date et le responsable sont conservés ; aucune suppression silencieuse ; cas de remboursement ouverts. |
| CA-23 | EF-23 | Sans tests validés ou règlement complet dû : refus ; après restitution, dossier verrouillé, date et responsable tracés. |
| CA-24 | EF-24 | Client A peut lire ses données mais pas celles du client B via UI ni API. |
| CA-25 | EF-25 | Jeu de données de référence : résultats exacts ; un dossier échoué mais restitué ne compte pas comme succès. |
| CA-26 | EF-26 | Les trois critères s'appliquent ensemble ; copie de l'URL et F5 restaurent les critères ; résultats dérivés par sélecteur. |
| CA-27 | EF-27 | Événements ordonnés, dates et responsables visibles selon permission. |
| CA-28 | EF-28 | Références, client et montants corrects ; accès limité aux données autorisées. |
| CA-29 | EF-29 | Destinataire autorisé reçoit la notification d'un événement prévu, sans fuite d'information. |
| CA-30 | EF-30 | L'export correspond au filtre et ne contient pas de données hors périmètre d'accès. |
| CA-31 | EF-31 | Inscription valide crée le rôle client uniquement ; e-mail dupliqué et rôle interne injecté refusés ; pas de rattachement non vérifié. |
| CA-32 | EF-32 | Diagnostic effectué suivi d'un refus : le coût convenu du diagnostic reste dû ; pas de double comptage ; tarif et modalités d'accord à valider. |
| CA-33 | EF-33 | Un coût fictif ou injustifié est refusé ; les frais effectifs sont individualisés et rattachés au dossier selon la politique tarifaire à confirmer. |
| CA-34 | EF-34 | Diagnostic de 100 DH et frais distincts autorisés de 150 DH donnent 250 DH en cas d'échec, pas le devis total ; aucun double comptage ; exemple conditionnel hors taxes. |
| CA-35 | EF-35 | Le résultat reste refus/non réalisé ou échec après restitution ; la date et le responsable sont conservés. Contrôle de règlement des frais dus avant restitution à confirmer (RG48). |

Les exemples tarifaires sont fictifs et conditionnés à la politique de frais à valider. Toute opération refusée doit être non destructive et retourner un message clair.
