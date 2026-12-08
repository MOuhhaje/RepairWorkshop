# Registre OP-01–20 validées — v0.20
| ID | Décision validée | Limite |
| --- | --- | --- |
| OP-01 | Branches technologiques conservées, lockfiles et versions reproductibles | Versions correctives, digests et compatibilité à vérifier |
| OP-02 | Pint, PHPStan/Larastan, ESLint, Prettier, TS strict, SOLID | Versions/configuration et niveau PHPStan 5 puis 8 candidats |
| OP-03 | Definition of Done et contrôles avant fusion | Applicable selon changement, preuves réelles nécessaires |
| OP-04 | PHPUnit, MySQL réel, Vitest, RTL, puis Playwright | Suites et fixtures à implémenter |
| OP-05 | Validation OpenAPI, types générés ; Redocly/openapi-typescript/Bruno candidats | Aucune modification du contrat ni outil complémentaire imposé |
| OP-06 | Tests critiques obligatoires | Couverture 80/70 % candidate |
| OP-07 | Sept services dev, Apache/PHP 8.5 | Images, SAPI et ports effectifs candidats |
| OP-08 | Dev/Test/Prod isolés, staging recommandé | Provisioning et hébergement ouverts |
| OP-09 | GitHub Flow, PR, commits conventionnels, protection main | Règles effectives selon offre privée ; pas de réglage GitHub appliqué |
| OP-10 | SemVer applicatif, cycles docs/prototype/app distincts | Préfixes tags candidats ; pas de tag créé |
| OP-11 | GitHub Actions : CI, release, deploy, maintenance séparés | Noms YAML, runners, registry et méthodes à préciser |
| OP-12 | Secrets isolés, SHA complets, privilèges minimaux, scans et approbation | Outils scans, seuils secondaires et approbations effectives ouverts |
| OP-13 | VPS Docker Compose recommandé | Fournisseur, capacité, OS, coût et provisioning ouverts |
| OP-14 | Même origine, routes SPA/API distinctes, TLS et SEC | Modules Apache, certificat, CSP et trusted proxies à vérifier |
| OP-15 | Maintenance contrôlée, migration unique, smoke tests, récupération compatible | Runbooks/scripts et compatibilité DDL à éprouver |
| OP-16 | Worker supervisé et Scheduler D44 | Valeurs timeout/retry, leases, cadence outbox candidates |
| OP-17 | Sauvegarde chiffrée hors serveur, restauration testée | RPO/RTO, fréquence/rétention, clés et PITR candidats |
| OP-18 | Logs structurés, healthchecks, heartbeats, métriques et alertes | Seuils, outil monitoring et endpoints infra candidats |
| OP-19 | Protocole 1000 dossiers, optimisation et KPI serveur | p95 < 2s candidat ; charge, mesures, périodes/population KPI ouvertes |
| OP-20 | Recette CT-01–26, README et soutenance | CT-09/O11 ouverts, aucun CT réputé satisfait |
## Résiduels OP-O (identifiants locaux)
| ID | Ouvert |
| --- | --- |
| OP-O01 | Versions exactes, peerDependencies, extensions, digests, niveaux analyse et outils candidats |
| OP-O02 | DDL technique, tests réels, contraintes MySQL, index EXPLAIN, normalisation et fixtures |
| OP-O03 | Images/ports/SAPI/Compose, DNS/TLS/CSP, fournisseur VPS, capacité et staging |
| OP-O04 | Runners/registry, protection GitHub/approbations selon offre, tags et artefacts, transport |
| OP-O05 | Paramètres workers/leases/timeouts, anti-abus, Argon2id, stockage jetons/clé idempotence et SMTP |
| OP-O06 | RPO/RTO, PITR, rétention, seuils d'alerte et capacité, conformité juridique |
| OP-O07 | O12 périodes/populations/fuseau KPI et protocole réel, objectifs chiffrés candidats |
| OP-O08 | CT-09 et TS pédagogiques, O11 MVP/équipe/planning, charte/variantes/recette UX |
| OP-O09 | D38 temps/taux/preuves, D44 bornes/équité/catalogue tests, D45 et FE/SEC/TR autres écarts |
O10 partiellement résolu par conception OP ; pas de fournisseur ni compatibilité effective. O11/O12 ouverts. FE-O01/05 seulement résolus contractuellement ; FE-O02–04/06–12, SEC-O et TR-O résiduels conservés. Aucun nouveau droit/API/MPD, aucun seuil candidat transformé en obligation. Phase 4 clôture documentaire uniquement, pas préparation technique achevée ; étapes UX, planification et arbitrages à traiter avant initialisation autorisée.
