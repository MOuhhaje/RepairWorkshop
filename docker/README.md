# Docker — emplacement réservé

La topologie de développement à sept services (gateway, frontend, backend, db, worker, scheduler, mailpit) et deux réseaux (edge/application) est documentée dans [OP-07](../docs/04-architecture/operational-design/06-docker-architecture.md) et [INIT](../docs/07-initialization/04-infrastructure.md). Les futurs fichiers docker/apache et docker/php et compose.yaml appartiennent à la phase 7.5. Aucun Dockerfile, image, volume, réseau ni conteneur n'est créé ici. Ports, SAPI, digests et réglages effectifs à vérifier avant démarrage. Ne pas publier MySQL ou SMTP.

## Phase 7.5 — configuration locale préparée
Les trois Dockerfiles, configuration Apache, scripts d'environnement/bootstrap/check et compose.yaml sont présents. Voir [procédure](../docs/07-initialization/12-docker-foundation.md). Les indications de réservation précédentes sont historiques. Sept services définis, cinq actifs par défaut, jobs désactivés jusqu'au DDL. Aucun démarrage ni lockfile garanti par la seule publication ; ne pas utiliser en production.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../docs/04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.
