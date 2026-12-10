# Backend — emplacement réservé

Laravel 13 / PHP 8.5, à initialiser en phase 7.3 uniquement après autorisation et contrôle de versions. Ce dossier ne contient pas de projet Laravel ; aucun composer.json, artisan, dépendance, migration ou code applicatif. Consulter [architecture](../docs/04-architecture/backend-design/README.md), [MPD](../docs/04-architecture/database-design/README.md), [contrat](../docs/04-architecture/api-design/openapi.yaml) et [plan](../docs/07-initialization/README.md).

Le scaffold futur sera préparé dans un dossier temporaire isolé, inspecté puis transféré sélectivement ici, sans dépôt Git imbriqué ni remplacement de ce README sans revue. Aucun script d'installation ne doit lancer une migration métier non autorisée. Les migrations et tables techniques suivent les portes OP/SEC/TR.

## Phase 7.3 — scaffold préparé

Le dossier contient désormais le scaffold technique sélectionné, composer.json, l'exemple d'environnement et trois tests de smoke. Ce n'est pas une installation terminée : PHP 8.5/Composer requis, composer.lock non généré, vendor absent, aucune table ni migration. Les indications de réservation ci-dessus sont historiques. Consulter [procédure et préconditions](../docs/07-initialization/10-laravel-foundation.md) avant résolution. Ne pas lancer de commande d'installation automatique ni initialiser React. /up est un contrôle de processus, pas une preuve MySQL.
