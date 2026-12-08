# Environnements — OP-08
|  | Development | Testing | Production |
| --- | --- | --- | --- |
| Frontend | Vite HMR | build/test isolé | dist statique |
| DB | MySQL local | MySQL dédié / fixtures | MySQL privé |
| Mail | Mailpit | Mailpit/fakes | SMTP réel |
| Debug | activé | contrôlé | off |
| DevTools | autorisé données fictives | autorisé | désactivé |
| Secrets | locaux | dédiés | protégés |
| TLS | localhost facultatif | selon test | obligatoire |
Staging/recette isolé recommandé, pas de fournisseur ni instance imposés. Ne pas copier données réelles dans dev/test ; noms de DB, volumes, comptes, réseaux et secrets distincts, guard anti-migration/test vers prod. CI éphémère ; staging/prod même artefact immuable, configuration externe, pas de secret dans build. Aucune migration au démarrage de plusieurs conteneurs ; une tâche unique contrôlée, attente schema readiness. Scheduler/worker même release. Pas de test destructif production. DOP-03/06.
