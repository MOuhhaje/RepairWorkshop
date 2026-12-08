# Production — OP-13/14
VPS Docker Compose recommandé, fournisseur/OS Linux LTS/dimensionnement ouverts. Candidat 2 vCPU, 4 Go RAM, SSD 40–80 Go, TLS Let's Encrypt/équivalent ; pas une capacité mesurée ni achat. Alternative mutualisé/PaaS uniquement si PHP 8.5, MySQL 8.4, worker supervisé, Scheduler minute, stockage privé, HTTPS, sauvegardes compatibles ; pas Kubernetes MVP. VPS unique = point de défaillance, pas HA.
Internet HTTPS → gateway Apache, dist statique et proxy backend Apache/PHP privé → MySQL privé. Worker/scheduler même release sur réseau application ; SMTP externe et sauvegarde hors serveur ; ni Mailpit ni Vite prod. Pas d'accès DB direct gateway. Ports public HTTPS et HTTP pour redirection/validation certificat ; accès administration restreint, aucun port MySQL public.
| Requête | Destination |
| --- | --- |
| GET/HEAD /app/*, /portal/*, /login et routes SPA | dist / React Router ; 404 UI |
| POST /login, POST /logout, /sanctum/csrf-cookie et autres routes auth backend retenues | Laravel, méthodes exactes du contrat |
| /api/v1 et sous-chemins toutes méthodes | Laravel, erreurs JSON, pas fallback HTML |
| Assets publics versionnés | Apache, cache public seulement pour ces assets |
| Méthode/route backend inconnue | erreur appropriée ; jamais index.html 200 |
DocumentRoot backend public/, pas .env/vendor/storage privé ; trusted proxies explicites, hôte/proto corrects ; TLS renouvellement et alertes, SEC cookies/CSRF, CSP/headers, debug off. Modules mod_proxy/http/rewrite/ssl/headers candidats, config effective à tester. GET SPA et POST auth différenciés ; exactitude routes FE/API à vérifier. DOP-06.
