# Sauvegarde et restauration — OP-17
Volume persistant ≠ sauvegarde. Dump cohérent InnoDB (mysqldump --single-transaction candidat, sans DDL concurrent), inclure stockage privé nécessaire, configuration de release et clés protégées séparément ; coordonner cohérence DB/fichiers. Chiffrer, vérifier checksum et capacité de déchiffrement, copie hors serveur protégée avec droits minimaux. Ne pas stocker clés avec sauvegarde ni secrets dans Git. Contrôler succès, âge et taille ; alerter échec. Restauration isolée vérifiée avant mise en service.
| Mesure | Cible candidate académique |
| --- | --- |
| RPO | 24 h |
| RTO | 4 h |
| Fréquence | quotidienne |
| Rétention | 7 quotidiennes + 4 hebdomadaires |
| Exercice restauration | hebdomadaire en recette |
| Exploitation réelle | évaluer RPO 15 min / archivage binary logs et PITR |
Aucune garantie de perte maximale sans mesure réelle. RPO 24h potentiellement inacceptable pour cash/stock réels ; décider avant production réelle. Retention métier/financière et droit applicable non fixés ; sauvegardes ne remplacent pas preuves. Restauration : isoler cible, vérifier artefact/schéma/clé, données, invariants, historiques, compteurs et preuves ; mesurer RPO/RTO ; invalider toutes sessions (y compris générations restaurées), suspendre jobs/outbox, rapprocher faits réels, valider déduplication/jetons et idempotence avant reprise. Aucun replay de geste, pas de suppression historique arbitraire. Plan de restauration et fournisseurs à préciser. DOP-08.
