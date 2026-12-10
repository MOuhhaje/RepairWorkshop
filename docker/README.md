# Docker — emplacement réservé

La topologie de développement à sept services (gateway, frontend, backend, db, worker, scheduler, mailpit) et deux réseaux (edge/application) est documentée dans [OP-07](../docs/04-architecture/operational-design/06-docker-architecture.md) et [INIT](../docs/07-initialization/04-infrastructure.md). Les futurs fichiers docker/apache et docker/php et compose.yaml appartiennent à la phase 7.5. Aucun Dockerfile, image, volume, réseau ni conteneur n'est créé ici. Ports, SAPI, digests et réglages effectifs à vérifier avant démarrage. Ne pas publier MySQL ou SMTP.

## Phase 7.5 — configuration locale préparée
Les trois Dockerfiles, configuration Apache, scripts d'environnement/bootstrap/check et compose.yaml sont présents. Voir [procédure](../docs/07-initialization/12-docker-foundation.md). Les indications de réservation précédentes sont historiques. Sept services définis, cinq actifs par défaut, jobs désactivés jusqu'au DDL. Aucun démarrage ni lockfile garanti par la seule publication ; ne pas utiliser en production.
