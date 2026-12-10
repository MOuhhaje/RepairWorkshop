# Backend — emplacement réservé

Laravel 13 / PHP 8.5, à initialiser en phase 7.3 uniquement après autorisation et contrôle de versions. Ce dossier ne contient pas de projet Laravel ; aucun composer.json, artisan, dépendance, migration ou code applicatif. Consulter [architecture](../docs/04-architecture/backend-design/README.md), [MPD](../docs/04-architecture/database-design/README.md), [contrat](../docs/04-architecture/api-design/openapi.yaml) et [plan](../docs/07-initialization/README.md).

Le scaffold futur sera préparé dans un dossier temporaire isolé, inspecté puis transféré sélectivement ici, sans dépôt Git imbriqué ni remplacement de ce README sans revue. Aucun script d'installation ne doit lancer une migration métier non autorisée. Les migrations et tables techniques suivent les portes OP/SEC/TR.
