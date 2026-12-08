# Déploiement et récupération — OP-15
Release approuvée / verrou déploiement → contrôle intégrité et préconditions → sauvegarde préalable et vérification → maintenance (bloquer nouvelles mutations et gestes physiques) → arrêter scheduler, drainer/arrêter workers et requêtes actives → vérifier état incertain, sauvegarde cohérente finale si nécessaire → migration unique contrôlée → installer même artefact backend/worker/scheduler et dist correspondant → readiness et smoke tests protégés → reprise workers/scheduler et réouverture contrôlée. Garder ancienne release, manifeste et procédure. DDL MySQL peut commiter implicitement ; pas de rollback automatique universel.
| Incident | Récupération |
| --- | --- |
| Build/scan échoue | ne pas déployer |
| Migration échoue | maintenir maintenance, examiner schéma réel, correction en avant ou plan approuvé |
| Release défaillante | ancien artefact seulement si schéma et payloads jobs compatibles |
| Migration destructive | restauration contrôlée ou correction, analyser perte et rapprocher faits physiques |
| Job interrompu | reprise TR-13/14, déduplication et gardes |
Aucune transaction pendant intervention humaine. Préférer migrations compatibles, tester sur copie fictive/staging, ordre DDL et contraintes à vérifier. Revoir ancien/nouveau payload outbox/job, ne pas purger arbitrairement. Smoke : health/readiness, login recette autorisé, scope, lecture, route API 404 JSON, F5 SPA, scheduler/worker, aucun geste réel. Fenêtre de maintenance acceptable au MVP, pas de promesse zéro downtime. DOP-07.
