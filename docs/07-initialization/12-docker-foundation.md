# Phase 7.5 — Docker Infrastructure (développement local)
Base 7284a832d083953e83d36368b822dd3b6f715e82. Main 1f2c519 au contrôle initial ; branche de travail descendante des phases 7.1–7.4. OP-07/14, INIT-03/04/08/09, GP-08. Aucun déploiement ni DDL autorisé.

## Sept services, deux réseaux
| Service | Image candidate | Réseaux | Hôte |
|---|---|---|---|
| gateway | httpd:2.4.71-alpine dérivée | edge | 127.0.0.1:8080 |
| backend | php:8.5.13-apache-bookworm dérivée, Composer 2.11.4 | edge/application | Aucun |
| frontend | node:24.23.0-bookworm-slim, npm 11.21.3 | edge | Aucun |
| db | mysql:8.4.13.1 | application | Aucun |
| worker | image backend identique | application | Aucun, profil jobs |
| scheduler | image backend identique | application | Aucun, profil jobs |
| mailpit | axllent/mailpit:v1.34.1 | application | 127.0.0.1:8025 UI |
Tags de correctifs candidats (non digests, pas de latest implicite), configurables avant build. MySQL 8.4.13.1 est un correctif de la branche LTS approuvée ; référencé par le registre officiel. Composer 2.11.4 est installé via installateur officiel dont la signature SHA384 est vérifiée ; le tag image Composer exact n'a pas été confirmé. Les images de base restent à inspecter par architecture CPU, résoudre et épingler tag@sha256 ; les paquets apt et npm globaux sont également des entrées de construction à contrôler avant une release reproductible. Aucune garantie d'audit de sécurité exhaustif. 
Sources : https://hub.docker.com/_/mysql ; https://hub.docker.com/_/php ; https://hub.docker.com/_/node ; https://hub.docker.com/_/httpd ; https://getcomposer.org/download/ ; https://hub.docker.com/r/axllent/mailpit/tags ; https://docs.docker.com/compose/how-tos/startup-order/ ; https://docs.docker.com/compose/how-tos/profiles/ ; https://httpd.apache.org/docs/2.4/mod/mod_proxy.html ; https://vite.dev/config/server-options .

MySQL_data (nom de volume mysql_data), backend_vendor, backend_storage, backend_cache, frontend_modules sont des volumes nommés par projet Compose. Sources montées en développement ; droits de volumes initialisés sans chown de l'arbre source. Utilisateur hôte UID/GID pour npm et résolution Composer (groupe 33 pour écrire dans cache/storage partagés avec www-data). Le bootstrap requiert Linux/WSL2 et Docker Compose, outils shell usuels ; exécuter sans sudo sur le dépôt, Docker accessible. Aucun port MySQL, SMTP, backend ou Vite publié. Le gateway ne rejoint pas application ; les réseaux bridge ne sont pas des garanties d'egress ni de sécurité production. 
Démarrage DB avec SELECT 1 du compte applicatif, backend /up (processus, pas readiness DB), frontend HTTP, gateway après santé backend/frontend, Mailpit readyz. Les tables techniques de queue/cache/session ne sont pas encore autorisées : profil jobs désactivé par défaut, guard REPAIRFLOW_JOBS_ENABLED=0. Pas de démarrage worker/scheduler avant autorisation DDL et tests ; leurs healthchecks vérifient seulement présence de processus, pas heartbeat ou traitement. Aucune migration, même technique, exécutée ; MySQL crée uniquement la base vide et le compte local via image officielle. Paramètres workers, cache, heartbeats, RPO/RTO et politiques prod restent ouverts.

## Routage et HMR
Apache DocumentRoot backend public/, proxy HTTP + upgrade=websocket sur /__vite_hmr. GET/HEAD /, /login, /register, /verify-email, /app/*, /portal/* et assets Vite autorisés vers frontend ; POST /login et /logout, /api/*, /sanctum/* et /up vers backend. Autres chemins refusés (404), hôte inattendu refusé par règles rewrite. ProxyPreserveHost, ProxyErrorOverride Off ; aucun catch-all HTML pour API. Vite server.ws.path/clientPort, host 0.0.0.0 uniquement dans conteneur privé, fs.allow limité à frontend, polling optionnel pour WSL. Pas de TLS, auth ni CSRF métier réalisés ; Sanctum peut enregistrer sa route csrf-cookie lors de package discovery, elle n'est pas réputée opérationnelle avant tables de session et Identity. Pas d'origine externe, aucun secret VITE_*.

## Première installation — à faire dans un clone de la branche de travail
Depuis Linux/WSL2 avec Docker disponible (aucun PHP/Node natif requis) :
```sh
git fetch origin
git switch --track origin/chore/docker-foundation
docker version
docker compose version
sh docker/scripts/init-env.sh
sh docker/scripts/bootstrap.sh
sh docker/scripts/check-foundation.sh
```
Si la branche existe localement, git switch chore/docker-foundation. init-env.sh crée .env local avec secrets aléatoires distincts (mode 0600, pas d'écrasement). Un .env ancien de 7.2 doit être sauvegardé et adapté en privé (APP_KEY et nouvelles variables) ; ne pas réinitialiser les mots de passe d'une base existante sans procédure de rotation. Aucun secret n'est commité. Changer COMPOSE_PROJECT_NAME et ports pour un second clone afin d'isoler volumes. Ne pas lancer bootstrap depuis une instance déjà en service ; arrêter avec docker compose down (sans -v). 
Bootstrap construit les images et initialise permissions des volumes, résout composer.lock via composer update --no-install --no-scripts uniquement s'il est absent, audit puis composer install ; package-lock.json via npm install --package-lock-only --ignore-scripts uniquement s'il est absent, npm audit puis npm ci (scripts normaux). Aucun --force, legacy-peer-deps, ignore-platform-reqs, désactivation d'audit ou migration. Les lockfiles réels apparaissent dans les dossiers hôte ; relire et versionner après vérification, ne pas commiter vendor/node_modules. Les scripts n'effectuent aucun git push ni update de lock existant. En cas d'avis ou conflit, arrêt et correction selon branches validées. Après bootstrap, check-foundation exécute les suites préparées, vérifie qualité et build, démarre les cinq services par défaut, teste HTTP gateway et connexion PDO/UTC/InnoDB. Les erreurs restent visibles et le script rend un statut non nul. Les tests backend existants ne touchent pas SQL ; le contrôle PDO est distinct. Pas de création DB de test, de tables ou fixtures. HMR navigateur réel, persistance après redémarrage, sécurité et jobs restent à éprouver. 
Ensuite ouvrir http://localhost:8080 et http://localhost:8025 si les services démarrent. Arrêt : docker compose down (conserve les volumes). Ne pas utiliser down -v sur des données à conserver. Pour relancer sans re-résolution : docker compose up -d --wait (après bootstrap réussi). Profil jobs interdit tant que préconditions DDL non résolues. 
```sh
docker compose ps
docker compose exec backend php artisan about
docker compose exec frontend npm run build
docker compose logs --tail=100 gateway backend frontend db mailpit
```
Ne jamais afficher docker compose config complet ou inspect env dans des logs partagés (contient secrets).

## Preuves déjà exécutées et limites
- Environnement local assistant : Apache 2.4.68 Debian, Node 22.16.0/npm 10.9.2, PHP 8.4.24 ; Docker/Podman/Composer absents et pas de socket Docker. Aucun build/install Docker effectué dans cet environnement.
- Empreinte du fichier gateway.conf testé : 8d5decc1a001613feaa0e09d3924884564fc060e. Copie exacte vérifiée par git hash-object, puis seuls les noms/ports des deux upstreams remplacés par deux stubs HTTP locaux. Apache -t : Syntax OK. 21/21 assertions : GET /up ; GET / ; GET/HEAD /login ; GET /register, /verify-email, /app/dashboard, /portal/repair-cases/1, /@vite/client, /@react-refresh, /src/main.tsx ; GET /api/v1/missing?x=1 (query conservée) ; POST /login, /logout ; GET /sanctum/csrf-cookie (vers stub) ; GET /__unknown__, POST /app/dashboard, GET /backend/.env et /frontend/.env refusés ; Host inattendu 403 ; handshake WebSocket 101 vers stub. Aucun résultat sur vrais Laravel/Vite/MySQL ni preuve HMR réel ou sécurité exhaustive.
- init-env.sh et .env.example vérifiés par SHA Git f7b39e3561d08d311e9951b82b81e7b5b1c70568 et 4dc786979a7975d355114e46fbc56d56274b5b0e. sh -n OK ; 7/7 assertions en répertoire jetable : format mots de passe, distinction, clé 32 octets, mode 0600, UID/GID, idempotence sans écrasement, jobs désactivés. Secrets temporaires supprimés.
- Topologie de l'objet Compose vérifiée lors de génération : 7 services, 2 réseaux, 2 ports hôte, pas d'accès DB direct gateway. Pas de validation docker compose config locale.
- Workflow ciblé docker-foundation-qa.yml sur branche dédiée : runner jetable, secrets générés localement, résolution et vérifications, preuves non secrètes et lockfiles éventuels en artefact. Pas de publication automatique des lockfiles ni de déploiement. Ce n'est pas le pipeline final OP-11 de 7.7. Résultats réels à consulter dans GitHub Actions ; aucun résultat runner anticipé ici.
- FT-01–16 non certifiés ; contrôles statiques et stubs ne suffisent pas à FT-08/09/10/12. Backend, contrat OpenAPI v0.19, MPD, décisions D38/D43/D44/D45/FE/SEC/TR/OP/O12 préservés. Modification frontend limitée à config Vite. Lot B 10 JH inchangé.

## Premier essai Docker réel — 48609838996 (commit 78a60c9)
[Workflow](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48609838996) : build gateway/backend/frontend, config Compose, versions PHP 8.5.13 / Composer 2.11.4 / Node 24.23.0 / npm 11.21.3 observés. Composer 104 paquets verrouillés (75 prod, 29 dev), install et package:discover exécutés, composer audit sans avis signalé, contrôle plateforme exécuté. npm a produit lock v3, React Router 6.30.6 ; audit 2 alertes (1 modérée, 1 élevée), exit 1 avant npm ci. Foundation checks ignorés par le workflow, aucun démarrage application ni test PHPUnit/Vitest déclaré sur ce run. 
[Artefact 16434014688](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48609838996/artifacts/16434014688) téléchargé et contrôlé : SHA256 zip b9f595d4dc3ff77edfd80edb54e5be0efb04813dcc7c657b4e7da0758f39e4b9 ; commit.txt correspond. composer.lock 141187a1564cf534c19afc84ca001a0bfa79e94a56ef8637e7f9d462537b18c9, package-lock.json fda7bdb167ba7695af0f9223b77427a428f97a37ff47a2662138e6b171355c3e. Candidats en artefact, non versionnés ; lock npm refusé. Ne pas copier le lock vulnérable pour contourner l'audit. 
### Arbitrage technique proposé INIT-R01 (non validé)
GHSA-wrjc-x8rr-h8h6 et GHSA-337j-9hxr-rhxg corrigés 7.18.0 ; GHSA-7m2v-44vx-v55w et GHSA-x8j4-g9rr-8j87 corrigés 7.18.3 (branches 7.x). L'avis ReDoS concerne le mode déclaratif aussi ; celui SSR n'affecte pas ce mode. L'audit propose 7.18.7 ; vérifier avis actuels et compatibilité au prochain passage, garder BrowserRouter/Routes/Route/Outlet, chemins et règles inchangés. [Avis ReDoS](https://github.com/advisories/GHSA-x8j4-g9rr-8j87). [Autres avis](https://github.com/advisories/GHSA-wrjc-x8rr-h8h6), [SSR](https://github.com/advisories/GHSA-337j-9hxr-rhxg), [redirect](https://github.com/advisories/GHSA-7m2v-44vx-v55w). GP-14 / INIT-01 imposent une révision explicite avant passage 6.30 → 7.x ; aucun changement package.json ici, aucun audit ignoré. Pas de mise à niveau 8 ni RTK Query.
### QA backend indépendante
bootstrap.sh accepte all/backend/frontend ; backend-only permet les contrôles indépendants sans installation frontend vulnérable. Workflow docker-backend-qa.yml reprend le lock Composer du premier artefact exact (vérification SHA), si absent du dépôt ; permissions actions/contents read, preuve de réinstallation et checks backend/DB vide/Mailpit seulement. Référencé sur branche de QA ; artefact expire après 14 jours. Aucun commit automatique. Si artefact expiré, résoudre à nouveau dans environnement compatible et auditer. Aucun FT complet certifié sans preuve.

## Résultat backend indépendant — 48610714175, commit 1e645ec
[Workflow](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48610714175) terminé SUCCESS. Reprise exacte du composer.lock de l'artefact précédent ; SHA256 avant/après identique (141187a1564cf534c19afc84ca001a0bfa79e94a56ef8637e7f9d462537b18c9). Composer install et audit à nouveau réussis, aucune exigence de plateforme manquante signalée. [Artefact backend](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48610714175/artifacts/16435227729).
| Contrôle | Résultat observé |
|---|---|
| PHPUnit 12.5.48 | 3 tests, 4 assertions, OK |
| Pint | PASS, 19 fichiers |
| Larastan/PHPStan | No errors |
| Services db/backend/mailpit | Healthy, 3 services isolés |
| HTTP backend /up | PASS |
| MySQL, requête PDO | PASS : VERSION()=8.4.13 (image tag 8.4.13.1), UTC +00:00, InnoDB, tables=0 |
| Mailpit readyz | PASS |
Le lock Composer réel est disponible en artefact, non commité ; ne pas reconstituer à la main. Le lock npm reste refusé. Le run complet 48610714099 sur le même commit est en échec ; le backend indépendant ne remplace ni frontend ni intégration. Aucune migration, aucune écriture métier, aucun worker/scheduler actif. Mailpit readiness ne démontre pas livraison SMTP ; pas de test persistance après restart, HMR navigateur, API/contrat complet ou certification FT-01–16. FT-02/03/05/14/15 disposent de preuves partielles ou backend seulement, FT-09/10/12 incomplets. Aucun FT complet certifié par le présent rapport.
### Digests observés lors du build (runner Linux)
- PHP 8.5.13-apache-bookworm : sha256:d957bad3ee176f590dd7585c24cbd995e1635d203225d82d0cace11422793e34 (observé aux deux runs backend).
- Node 24.23.0-bookworm-slim : sha256:f3690d9da7fcdea20facb2f14f08cbd0f6e442164d8b4bae44f11e850597b48f.
- HTTPD 2.4.71-alpine : sha256:1552368e778f980c8efecc72dbe224ce3bdb6d79fa15c622bfd1f19ee0912cbc.
Références enregistrées, non épinglées dans Compose ; contrôler manifest/platformes et digests MySQL/Mailpit avant gel des images. Tags exacts et builds observés ne valent pas reproductibilité binaire intégrale (apt, npm global).
### Prochaine décision
Manifestes 7.18.7 react-router/react-router-dom examinés : Node >=20, React/React DOM >=18 ; contraintes déclarées compatibles avec Node24/React19.2. INIT-R01 reste proposé, aucun passage de branche sans validation. Conserver mode déclaratif, routes FE, Redux et API. Réexécuter npm audit, npm ci, types/lint/tests/build, puis démarrage 5 services et contrôles gateway/HMR. Aucun déploiement ni migration.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.
