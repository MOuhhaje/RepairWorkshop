# Matrice de versions — références conditionnelles du 10 décembre 2026
Versions proposées lors de la revue 7.1 et acceptées sous réserve de contrôle final INIT-02. Les sources publiques ci-dessous sont les références de vérification ; ne pas traiter cette liste comme un lockfile ou une assertion de dernière version future.
| Technologie | Branche | Version proposée | Décision | Source | Note |
| --- | --- | --- | --- | --- | --- |
| PHP | 8.5.x | 8.5.13 | AT-02 | [Référence](https://www.php.net/releases/) | Runtime cible |
| Laravel | 13.x | 13.46.0 | AT-01 | [Référence](https://github.com/laravel/framework/tree/v13.46.0) | Manifest lu en 7.1 |
| Composer | 2.x | 2.11.4 | OP-01 / INIT-02 | [Référence](https://getcomposer.org/download/) | Runtime API ^2.2 |
| Node.js | 24 LTS | 24.23.0 | AT-09 | [Référence](https://nodejs.org/en/about/previous-releases) | Runtime build |
| npm | 11.x | 11.21.3 | AT-09 | [Référence](https://github.com/npm/cli/tree/v11.21.3) | Manifest lu en 7.1 |
| React + React DOM | 19.2.x | 19.2.9 | AT-03 | [Référence](https://react.dev/versions) | Même correctif pour react et react-dom |
| TypeScript | 6.x | 6.0.3 | AT-04 | [Référence](https://www.typescriptlang.org/docs/) | Strict, pas de baseUrl |
| Vite | 8.x | 8.4.2 | AT-10 | [Référence](https://github.com/vitejs/vite/releases/tag/v8.4.2) | Manifest lu en 7.1 |
| Tailwind CSS + plugin Vite | 4.x | 4.3.5 | CG-05 | [Référence](https://github.com/tailwindlabs/tailwindcss/tree/v4.3.5) | Plugin @tailwindcss/vite aligné |
| shadcn CLI | registry Base UI | 4.24.1 | CG-05 / INIT-07 | [Référence](https://ui.shadcn.com/docs/installation/vite) | CLI de génération, pas version globale du kit |
| Base UI | @base-ui/react | 1.9.0 | CG-05 | [Référence](https://github.com/mui/base-ui/releases/tag/v1.9.0) | Manifest lu en 7.1 |
| MySQL | 8.4 LTS | 8.4.13 | AT-08 | [Référence](https://dev.mysql.com/doc/refman/8.4/en/) | 8.4.13.1 mentionné en 7.1 : disponibilité image à contrôler |
| Docker Engine | version maintenue | 29.10.1 | AT-15 / INIT-02 | [Référence](https://github.com/moby/moby/releases/tag/docker-v29.10.1) | Hôte non inspecté |
| Docker Compose | version maintenue | 5.8.1 | INIT-03 / INIT-02 | [Référence](https://github.com/docker/compose/releases/tag/v5.8.1) | Hôte non inspecté |
## Compatibilités déclarées (lecture de manifestes, pas de résolution)
| Combinaison | Contrainte | Résultat documentaire |
| --- | --- | --- |
| Laravel 13.46.0 / PHP 8.5 | require php ^8.3 | Satisfaite |
| Laravel / Composer | composer-runtime-api ^2.2 | À confirmer par Composer installé |
| npm 11.21.3 / Node 24 | ^20.17.0 ou >=22.9.0 | Satisfaite |
| Vite 8.4.2 / Node 24 | ^20.19.0 ou >=22.12.0 | Satisfaite |
| Tailwind Vite 4.3.5 / Vite 8 | ^5.2.0 ou ^6 ou ^7 ou ^8 | Satisfaite |
| Base UI 1.9.0 / React 19.2 | react/react-dom ^17 ou ^18 ou ^19 ; types React idem | Satisfaite |
| Redux Toolkit 2.11.0 / React 19.2 | React ^19 accepté ; react-redux ^9.0.0 accepté | Satisfaite pour le manifeste examiné |
| Router 6.30.1 / React 19.2 | React et React DOM >=16.8 | Satisfaite pour le manifeste examiné |
| TypeScript 6 / typescript-eslint | plage documentée >=4.8.4 et <6.1 lors de la revue 7.1 | Vérifier correctif exact ESLint / plugin |
| Vite / shadcn / registry Base UI | Installation Vite et choix Base UI documentés | Build à éprouver |
| Laravel / MySQL 8.4 | PDO MySQL, moteur réel | Connexion et tests à éprouver |
| Docker / images | Architecture CPU, disponibilité et digests | À éprouver |
Les versions RTK 2.11.0 et Router 6.30.1 sont celles des manifestes examinés, non un gel de correctif ; sélectionner un correctif maintenu de leur branche. React Redux 9, Axios 1, Sanctum SPA, Brick Math, PHPUnit/Vitest/RTL/Playwright, Pint/PHPStan/Larastan et ESLint/Prettier restent retenus par AT/OP ; versions et peerDependencies à résoudre. Lucide, Sonner, Recharts, TanStack Table, React Hook Form, Zod, Motion, Fontsource selon CG et besoin, pas d’installation massive. Redocly, openapi-typescript, Bruno candidats OP-05. Le manifeste Laravel examiné admet Brick Math ^0.14.2 à ^1.0 selon plages déclarées ; ne pas imposer un correctif avant résolution. Pas de calcul monétaire en float.
## Politique
Vérifier support, avis sécurité, manifests, peerDependencies, engines et architecture avant résolution ; choisir correctif compatible dans branche autorisée, bloquer et documenter si impossible. Aucun fallback PHP/TS/Vite/Router ou changement de gestion d’état sans arbitrage. Verrouiller runtimes, composer.lock, package-lock.json et digests par plateforme ; npm ci / composer install en CI. Aucun --force, --legacy-peer-deps, --ignore-platform-reqs pour masquer les conflits. Pas de mise à jour implicite en production.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.
