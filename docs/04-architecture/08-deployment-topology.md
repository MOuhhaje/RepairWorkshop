# Topologie Apache/PHP et Compose — AG-07–AG-12

AG-08 choisit Apache + PHP et remplace la proposition Nginx/PHP-FPM. Variante de référence de conception : sept services, passerelle Apache reverse proxy et backend Apache/PHP privé, reliés par HTTP interne. Cette séparation respecte AG-09 (gateway sans accès DB). SAPI PHP, version Apache, images, VirtualHosts, modules, ressources et ports effectifs ouverts ; aucune configuration créée. Un regroupement gateway/backend demanderait de revoir l'isolation, il n'est pas retenu ici.

## Développement
| Service | Rôle | Réseaux | Port interne indicatif | Exposition hôte |
| --- | --- | --- | --- | --- |
| gateway | Apache reverse proxy | edge | 80 | 127.0.0.1:8080 → 80 |
| frontend | Node 24 / Vite / HMR | edge | 5173 | Aucune |
| backend | Apache + PHP 8.5 / Laravel 13 ; DocumentRoot public/ | edge, application | 80 | Aucune |
| db | MySQL 8.4 LTS, InnoDB candidat | application | 3306 | Aucune |
| scheduler | Laravel Scheduler, même release | application | — | Aucune |
| worker | Database Queue, même release | application | — | Aucune |
| mailpit | SMTP local et UI | application | 1025, 8025 | 127.0.0.1:8025 → 8025 (UI) |

Gateway parle HTTP/WebSocket à Vite et HTTP au backend ; backend/scheduler/worker parlent SQL à db ; backend/worker utilisent Mailpit SMTP. Gateway n'a pas d'interface application ; Vite/DB/SMTP/backend non publiés. Réseau privé ne remplace pas droits métier. Deux réseaux logiques, pas un pare-feu déjà configuré.

## Routage de même origine
Exemples http://localhost:8080 et https://repairworkshop.example.com (domaine fictif). Routes Laravel prioritaires ; route API inconnue = JSON et statut approprié, pas index.html 200.
| Requête illustrative (contrats 4.5/4.7 ouverts) | Développement | Production |
| --- | --- | --- |
| GET /, GET /dossiers/42, GET /login | Proxy Vite | React dist/ et Router |
| /api/v1 et sous-chemins, toutes méthodes | Proxy backend avec préfixe | Backend Laravel |
| GET /sanctum/csrf-cookie ; POST /login ; POST /logout | Backend | Backend |
| Inscription/vérification e-mail et autres chemins Laravel retenus | Backend ; liste à définir | Backend ; redirection SPA contrôlée |
| Assets, HMR | Vite HTTP + WebSocket | Assets statiques ; pas de HMR |
| Route SPA inconnue GET/HEAD | React 404 | React 404 |
| Route API/auth inconnue ou méthode non admise | Erreur backend sans fallback | Erreur backend sans fallback |

Conserver hôte/protocole d'origine selon trusted proxies à définir, en-têtes/status JSON ; CSRF/cookies/session. Proxy inverse seulement. DocumentRoot Laravel public/, ne pas exposer .env/vendor/storage privé. Candidats mod_proxy/mod_proxy_http et rewrite, WebSocket HMR ; SAPI (par exemple image PHP variante apache/mod_php) et configuration à préciser, pas de validation implicite. 

## Persistance et démarrage
| Ressource | Politique |
| --- | --- |
| mysql_data | Persistant, distinct par environnement ; sauvegarde séparée, restauration vérifiée ultérieurement |
| Sources/dépendances | Montages dev ; vendor/node_modules reproductibles, release immuable en prod |
| Stockage privé | Partagé selon besoin entre backend/worker/scheduler, droits et rétention à définir |
| Secrets | Séparés dev/test/prod, jamais Git ni bundle |
| Initialisation | DB disponible ; migration contrôlée une fois ; API et jobs après schéma prêt ; pas de migrations concurrentes |
| Healthchecks | DB/backend prêts ; surveillance scheduler/worker ; gérer indisponibilités après démarrage |
| Release | Même code Laravel/dépendances pour backend/scheduler/worker ; redémarrage coordonné des workers, migrations compatibles à concevoir |

D44 : scheduler déclenche, worker traite ; recontrôler autorisation, validité réserve et besoins restants ; lot atomique complet ou rien. D44-A–F et TR-01–16 v0.19 fixent 48 h par défaut, expiration/libération, nouveau lot, relance chaque minute, suspension/reprise explicite et outbox durable pour livraison requise ; paramètres retry/lease/worker restent candidats. Aucun démarrage automatique de réparation.

## Production
HTTPS 443 → Apache cible distribuant dist/ et proxy vers backend Laravel/PHP privé (HTTP interne si séparation retenue). Scheduler/worker supervisés, même release ; MySQL privé, stockage durable, sauvegardes protégées séparées, SMTP réel. Pas de Vite ni Mailpit en production, debug off. Node nécessaire au build, pas runtime SPA statique. OP-13–18 (v0.20) retiennent VPS Compose recommandé, TLS et supervision ; fournisseur, DNS, SAPI, capacité, configuration et seuils restent ouverts. Vérifier PHP 8.5, MySQL 8.4, HTTPS, F5, scheduler, worker compatible, stockage privé, SMTP et sauvegardes avant sélection.

## Environnements
| Environnement | Isolation et usage |
| --- | --- |
| Development | Compose, Vite, Mailpit, données fictives et secrets locaux ; Redux DevTools |
| Testing | MySQL 8.4 dédié, secrets/volumes distincts, fixtures ; PHPUnit, Vitest, RTL puis Playwright ; vrai moteur pour concurrence |
| Production | Données réelles protégées, TLS, SMTP réel, sauvegardes ; aucun test sur production |

Staging isolé recommandé par OP-08, non provisionné. Aucune installation, migration, configuration Compose ou test exécuté.
## Références
- [Apache mod_proxy](https://httpd.apache.org/docs/2.4/mod/mod_proxy.html), [mod_rewrite](https://httpd.apache.org/docs/2.4/mod/mod_rewrite.html).
- [PHP image officielle](https://hub.docker.com/_/php), [Docker Compose](https://docs.docker.com/compose/), [réseaux](https://docs.docker.com/compose/how-tos/networking/).
- [Laravel deployment](https://laravel.com/docs/13.x/deployment), [Sanctum](https://laravel.com/docs/13.x/sanctum), [queue](https://laravel.com/docs/13.x/queues), [scheduler](https://laravel.com/docs/13.x/scheduling).


[Docker OP-07](operational-design/06-docker-architecture.md) · [Environnements](operational-design/07-environments.md) · [Production OP-13/14](operational-design/10-deployment-topology.md) · [Migration et récupération](operational-design/11-migrations-rollback.md). Ces références précisent les chemins réels FE/API, les anciennes routes illustratives n'étant pas des contrats.
