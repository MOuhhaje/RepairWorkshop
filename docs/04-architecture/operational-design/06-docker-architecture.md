# Docker Compose — OP-07
| Service dev | Réseau | Image candidate | Port interne / hôte |
| --- | --- | --- | --- |
| gateway | edge | httpd:2.4 | 80 / 127.0.0.1:8080 |
| frontend | edge | node:24-bookworm-slim | 5173 / aucun |
| backend | edge, application | php:8.5-apache dérivée | 80 / aucun |
| db | application | mysql:8.4 | 3306 / aucun |
| scheduler | application | même release backend | aucun |
| worker | application | même release backend | aucun |
| mailpit | application | image officielle Mailpit | 1025 SMTP, 8025 UI / localhost:8025 UI |
Sept services conservés AG. Gateway proxy HTTP/WebSocket vers Vite, HTTP backend ; aucun accès DB direct. Backend/worker/scheduler SQL, SMTP local backend/worker. Réseaux séparés ; volumes MySQL persistants et distincts ; montages sources/dépendances dev ; storage privé partagé si besoin. Pas de ports DB/backend/Vite/SMTP publiés ; ports et tags indicatifs. Extensions à vérifier : PDO MySQL, Mbstring, OpenSSL, Ctype, cURL, DOM/XML, Fileinfo, Tokenizer, Session, OPcache prod ; autres selon Composer. Digests, SAPI mod_php candidat, utilisateur/droits, ressources, architecture CPU et images correctives à confirmer. Démarrage DB prête → migration contrôlée unique (tâche ponctuelle, pas un huitième service permanent) → backend prêt → worker/scheduler → gateway. Healthchecks et reprise après panne ; aucune config exécutable créée. DOP-03.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
