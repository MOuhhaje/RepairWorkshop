# Recette technique — FT-01–16
Tous les contrôles sont non exécutés. Les preuves ci-dessous sont attendues, pas produites. Le test de smoke est distinct de la recette métier et du prototype.
| ID | Contrôle | Méthode prévue | Preuve attendue | Résultat |
| --- | --- | --- | --- | --- |
| FT-01 | Clone propre et installation reproductible | Clone jetable, suivre README ; comparaison des versions et lockfiles après installation. | Journal de commandes, SHA, aucun drift de lockfile | NON EXÉCUTÉ |
| FT-02 | Versions PHP, Composer, Node et npm conformes | Dans les conteneurs et le runner relever versions exactes ; inspecter digests et architecture. | Sorties des commandes et manifeste versionné | NON EXÉCUTÉ |
| FT-03 | Extensions PHP et accès MySQL disponibles | php -m, composer check-platform-reqs, connexion MySQL avec compte applicatif ; vérifier version, InnoDB, UTC. | Liste extensions, résultat connexion et requêtes de contrôle | NON EXÉCUTÉ |
| FT-04 | Installation depuis les lockfiles sans conflit | composer install et npm ci sur clone propre ; auditer dépendances et conflits, sans options de contournement. | Logs, composer.lock/package-lock.json inchangés, audits traités | NON EXÉCUTÉ |
| FT-05 | Laravel démarre et répond à son healthcheck | Démarrer backend, vérifier readiness et panne DB distincte si applicable. | Statut HTTP, logs ; endpoint infra distinct de l’API métier | NON EXÉCUTÉ |
| FT-06 | React compile en TypeScript strict | tsc --noEmit selon tsconfig projet ; vérifier alias et test de type. | Sortie compilation, configuration et code de retour | NON EXÉCUTÉ |
| FT-07 | Vite produit un build de production | Build depuis lockfile ; vérifier dist, assets et absence de secrets. | Logs et artefact build lié au SHA | NON EXÉCUTÉ |
| FT-08 | Tailwind et Base UI fonctionnent ensemble | Smoke UI avec tokens, composant généré, Light/Dark/System, clavier. | Test RTL/Playwright et captures ciblées | NON EXÉCUTÉ |
| FT-09 | Les sept services Docker démarrent | docker compose config, build/up autorisés ; ps/health et logs des services. | Liste 7 services et état réel, digests | NON EXÉCUTÉ |
| FT-10 | Gateway, HMR et navigation F5 fonctionnent | Tester proxy GET/HEAD SPA, POST auth, API inconnue sans fallback, WebSocket HMR et F5. | Requêtes HTTP et test navigateur ; routes non métier de smoke si nécessaires, clairement distinctes | NON EXÉCUTÉ |
| FT-11 | MySQL est privé et ses données persistent | Inspecter ports/réseaux ; vérifier absence de connexion gateway→DB ; redémarrer DB test sans détruire volume. | Inspect réseau, preuve persistance donnée fictive | NON EXÉCUTÉ |
| FT-12 | Worker, Scheduler et Mailpit opérationnels | Job et tâche planifiée de smoke non métier, e-mail fictif ; contrôler exécution et erreur/reprise. | Logs/horodatages, réception Mailpit ; ne pas prétendre D44 testé | NON EXÉCUTÉ |
| FT-13 | OpenAPI v0.19 validé sans modification | Lint, résolution refs, types générés reproductibles ; comparer empreinte du contrat de base. | Rapport outil et SHA du blob intact | NON EXÉCUTÉ |
| FT-14 | Pint, analyse statique, ESLint et Prettier réussissent | Exécuter les outils configurés ; exceptions documentées. | Sorties et codes de retour ; niveaux candidats non imposés | NON EXÉCUTÉ |
| FT-15 | Tests backend et frontend de smoke réussis | PHPUnit sur MySQL test, Vitest/RTL ; tests non vides, scénarios ciblés. | Rapports et nombres réels ; pas de couverture métier extrapolée | NON EXÉCUTÉ |
| FT-16 | GitHub Actions réussit sur le SHA du socle | CI de la branche/PR, jobs requis exécutés ; lier résultats et artefacts. | URL run, SHA exact, conclusions jobs et logs | NON EXÉCUTÉ |
## Règle de résultat
OK : toutes les assertions observées et preuve disponible ; KO : écart constaté ; BLOQUÉ : précondition ou fonctionnalité absente ; NON EXÉCUTÉ : aucun essai. Consigner SHA, environnement, versions/digests, commande/scénario, attendu, observé, preuve et date. Ne pas valider FT-10/12 via une route fictive ou un job de smoke en prétendant que les workflows métier sont réalisés. Les contrôles applicatifs 191 et UX 36 restent au backlog.
