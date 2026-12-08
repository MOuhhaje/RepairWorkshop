# Isolation, verrous, reprises — TR-02–05
READ COMMITTED pour mutations, à configurer et vérifier par connexion/worker ; chaque lecture cohérente voit les commits antérieurs à sa lecture, pas de snapshot multi-requêtes garanti. Pessimiste SELECT FOR UPDATE / lockForUpdate sur parent stable et lignes par PK/index ; absence d'enfant protégée par parent et UNIQUE. Optimiste CRUD candidat uniquement.
| Rang | Verrous nécessaires |
| --- | --- |
| 00 | Garde administrative commune si concernée |
| 01 | Comptes triés, jetons/génération, registre idempotence avant ressources |
| 02 | Clients, appareils, paramètres/tarifs utiles |
| 03 | Dossiers |
| 04 | Diagnostic, devis, versions/lignes |
| 05 | Interventions/tests |
| 06 | Pièces ID interne croissant |
| 07 | Réservations, mouvements, frais/sources |
| 08 | Situation, paiements/corrections |
| 09 | Historique, preuves, outbox |
Ordre fixe par table puis ID ; découvrir candidats, recontrôler, rollback/replanifier si rang antérieur découvert. FK/index peuvent introduire verrous implicites, à tester. Entrée simple stock ne prend pas ensuite dossier, relance après commit. Deadlock : rollback entier, retry borné uniquement si rollback certain, sans I/O ni geste ; 3 tentatives totales/backoff jitter candidats. Timeout verrou : rollback explicite entier même si seule instruction annulée. Aucun retry 409/422 ou commit incertain. Recalculer heure et gardes à chaque tentative. Reporting cohérent, paramètres et plans ouverts. DTR-02. Références : https://dev.mysql.com/doc/refman/8.4/en/innodb-error-handling.html ; https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-transaction-model.html .
