# Docker — emplacement réservé

La topologie de développement à sept services (gateway, frontend, backend, db, worker, scheduler, mailpit) et deux réseaux (edge/application) est documentée dans [OP-07](../docs/04-architecture/operational-design/06-docker-architecture.md) et [INIT](../docs/07-initialization/04-infrastructure.md). Les futurs fichiers docker/apache et docker/php et compose.yaml appartiennent à la phase 7.5. Aucun Dockerfile, image, volume, réseau ni conteneur n'est créé ici. Ports, SAPI, digests et réglages effectifs à vérifier avant démarrage. Ne pas publier MySQL ou SMTP.

## Phase 7.5 — configuration locale préparée
Les trois Dockerfiles, configuration Apache, scripts d'environnement/bootstrap/check et compose.yaml sont présents. Voir [procédure](../docs/07-initialization/12-docker-foundation.md). Les indications de réservation précédentes sont historiques. Sept services définis, cinq actifs par défaut, jobs désactivés jusqu'au DDL. Aucun démarrage ni lockfile garanti par la seule publication ; ne pas utiliser en production.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../docs/04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.

## 7.7.1 — durcissement du socle local/CI
Les images candidates validées par [run 48626921461](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48626921461) sont intégrées au socle de travail : Apache/PHP 8.5 sur Alpine, Node 24 sur Debian Trixie, MySQL 8.4 dérivé (mysql-shell retiré, gosu reconstruit). Six références de base/build par digest, contrôle en lecture seule via `python3 docker/scripts/pin-foundation-images.py`. Sur un clone existant, sauvegarder .env en privé et remplacer seulement les références d'images par celles de .env.example (PHP_IMAGE devient ALPINE_IMAGE ; GO_IMAGE ajouté). Ne pas régénérer APP_KEY ou les mots de passe, ne pas supprimer les volumes. Arrêter les services avant bootstrap, puis relancer selon la procédure 7.5. Aucune migration. Les versions de paquets OS restent dépendantes des dépôts ; le scan est obligatoire à chaque CI. Images dev/test, pas de certification production. Voir [rapport 7.7.1](../docs/07-initialization/15-docker-security-hardening.md).
