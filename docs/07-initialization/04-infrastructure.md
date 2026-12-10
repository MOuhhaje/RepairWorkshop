# Infrastructure cible et préconditions
| Service | Réseaux | Image candidate | Port interne / hôte |
| --- | --- | --- | --- |
| gateway | edge | httpd:2.4 | 80 / 127.0.0.1:8080 |
| frontend | edge | node:24-bookworm-slim | 5173 / privé |
| backend | edge, application | php:8.5-apache dérivée | 80 / privé |
| db | application | mysql:8.4 | 3306 / privé |
| scheduler | application | Même release backend | Aucun |
| worker | application | Même release backend | Aucun |
| mailpit | application | Image officielle Mailpit | 1025, 8025 / 127.0.0.1:8025 UI uniquement |
Les deux réseaux isolent les accès directs ; gateway ne rejoint pas application, DB non publiée. Le terme privé désigne l’exposition restreinte, pas une décision automatique internal:true ni une interdiction totale d’egress. Backend rejoint les deux. Gateway HTTP et WebSocket HMR vers frontend, HTTP vers backend ; DocumentRoot Laravel public/ ; backend/worker SMTP local, SQL pour backend/worker/scheduler. Volumes séparés par environnement, stockage privé, secrets hors Git. DB prête → migration unique contrôlée (tâche ponctuelle, pas huitième service permanent) → backend prêt → worker/scheduler → gateway. Ne jamais exécuter de migrations métier avant décision DDL et autorisation. Images, ports, SAPI, modules Apache, digests, droits et healthchecks effectifs à éprouver.
## Routage exact de conception
GET/HEAD SPA /login, /register, /verify-email, /app/*, /portal/* et racine ; POST /login et /logout, GET /sanctum/csrf-cookie et toutes requêtes /api/v1/* au backend, y compris inscriptions et vérification sous /api/v1/auth. Fallback SPA uniquement sur navigation admissible ; route API inconnue JSON erreur, jamais index.html 200. En production dist statique, HTTPS, aucun Vite HMR ni Mailpit. Trusted proxies, CSP, TLS et fournisseur ouverts.
## Diagnostic non destructif proposé (à exécuter seulement sur le poste/runner autorisé)
```bash
git --version
docker version
docker compose version
docker info --format '{{.OSType}}/{{.Architecture}}'
```
Vérifier capacité disque/RAM, accès registre, droits Docker, ports loopback disponibles. Recommandations locales : 4 threads/8 Go/20 Go libres minimum conseillé, 8 threads/16 Go/40 Go recommandés, SSD, Linux ou WSL2 ; pas de capacité prod mesurée. Runtimes natifs non obligatoires. PHP dans conteneur : PDO/pdo_mysql, mbstring, OpenSSL, cURL, DOM/XML, Fileinfo, Ctype, Tokenizer, Session, OPcache prod, PCNTL worker Linux et autres exigences Composer. MySQL 8.4 InnoDB réel, UTC ; jamais SQLite pour tests intégrité/concurrence.
Dev fictif ; Test MySQL/volumes/secrets dédiés ; Staging recommandé isolé ; Prod TLS, SMTP réel et debug off. Fournisseur, RPO/RTO, ressources, alertes et réglages workers ouverts.
