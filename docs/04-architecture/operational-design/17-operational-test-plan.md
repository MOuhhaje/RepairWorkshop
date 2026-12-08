# OPT-01–28 candidats
| ID | Scénario | Attendu | Lien |
| --- | --- | --- | --- |
| OPT-01 | Clone propre | Installation reproductible, SHA/lockfiles | OP-01 |
| OPT-02 | Incompatibilité dépendance | Bloquer sans fallback | OP-01 |
| OPT-03 | Erreur TypeScript | CI bloque | OP-02/11 |
| OPT-04 | Échec test critique | Release bloquée | OP-03/06 |
| OPT-05 | OpenAPI invalide | Contrôle échoue | OP-05 |
| OPT-06 | Types générés divergents | Drift détecté | OP-05 |
| OPT-07 | DB indisponible au démarrage | Readiness non prête | OP-07/08 |
| OPT-08 | Migrations concurrentes | Une seule initialisation | OP-15 |
| OPT-09 | Port MySQL externe | Non exposé | OP-07/13 |
| OPT-10 | Accès .env/storage privé | Refus | OP-14 |
| OPT-11 | F5 route /app/* | SPA charge | CT-20 |
| OPT-12 | Route API inexistante | JSON erreur, pas index.html | OP-14 |
| OPT-13 | Certificat TLS | Chaîne et domaine valides | OP-14 |
| OPT-14 | Déploiements concurrents | Sérialisation | OP-12/15 |
| OPT-15 | Migration échoue | Maintenance et récupération | OP-15 |
| OPT-16 | Release défaillante | Retour compatible ou correction | OP-15 |
| OPT-17 | Worker interrompu | Reprise sans double effet | OP-16 |
| OPT-18 | Scheduler indisponible | Alerte, réserve expirée inutilisable | D44/OP-16 |
| OPT-19 | Backup échoue | Alerte | OP-17/18 |
| OPT-20 | Restauration complète | Historiques/invariants vérifiés | ENF-19 |
| OPT-21 | Restore jobs anciens | Pas de replay incontrôlé | TR-13/OP-17 |
| OPT-22 | Disque saturé | Alerte | OP-18 |
| OPT-23 | 1000 dossiers et filtres | Résultats complets exacts | OP-19 |
| OPT-24 | Charge simultanée | Latences et erreurs mesurées | OP-19 |
| OPT-25 | Chrome Firefox Edge | Parcours vérifiés | ENF-23 |
| OPT-26 | 360/768/1440 | UI utilisable | ENF-10 |
| OPT-27 | Secret fictif en commit test | Détection et blocage | OP-12 |
| OPT-28 | Démonstration CT | Preuves réelles documentées | OP-20 |
Exécuter sur environnement dédié, jamais injecter secret réel ou provoquer panne production. Rapport : SHA, runtime/versions, dataset, préconditions, actions, résultats attendus/réels, logs nettoyés et statut PASS/FAIL/BLOCKED/NOT RUN. Tests charge, panne, restauration et migration nécessitent isolation ; toutes les valeurs candidates calibrées avant assertions de seuil. 191 scénarios (100+16+20+27+28), avec recouvrements. Aucun OPT exécuté.
