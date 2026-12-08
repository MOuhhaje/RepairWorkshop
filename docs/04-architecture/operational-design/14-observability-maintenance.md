# Observabilité et maintenance — OP-18
Logs JSON structurés Laravel/Monolog, Apache nettoyé, request_id non secret, heure UTC, release et résultat minimal. Séparer exploitation et journal métier append-only SEC-12 ; ne jamais journaliser password, jeton, cookie, session brute, corps/justificatif brut ni données personnelles inutiles. Accès minimal, rotation et rétention chiffrée candidates (SEC logs 90j non définitif). Healthchecks liveness (processus), readiness (DB/schéma), heartbeat scheduler/worker/outbox ; /up infrastructure candidat, pas nouvel endpoint OpenAPI. Aucun détail interne public.
| Métrique | Avertissement candidat | Critique candidat |
| --- | --- | --- |
| CPU/RAM soutenus | 80% | 95% |
| Disque | 80% | 90% |
| HTTP p95 | 2s | 5s |
| HTTP 5xx | 1% | 5% |
| Retard scheduler | 2 min | 5 min |
| Outbox plus ancien | 2 min | 5 min |
| Dernière sauvegarde | 24h | 26h |
| Disponibilité | échecs répétés | panne confirmée |
Fenêtre de mesure, volume minimal, fréquence, destinataire, escalade et seuils à calibrer. Uptime Kuma, outils Linux/Docker candidats ; Prometheus/Grafana extension non imposée ; GitHub Issues incident sans donnée sensible. Runbook : détecter, qualifier, limiter impact, préserver preuves, restaurer, vérifier invariants, communiquer et faire bilan ; incident geste physique → rapprochement TR-12. Maintenance : patchs en PR, audits, espace disque, certificats, sauvegardes/restore, files/failed_jobs, vérification horloge UTC et alertes. Aucune purge de preuve métier automatique. DOP-09.
