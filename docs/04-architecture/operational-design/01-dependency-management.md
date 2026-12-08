# Dépendances — OP-01

| Famille | Branche validée (AT) |
| --- | --- |
| Backend | Laravel 13.x, PHP 8.5.x, Composer 2 candidat |
| Frontend | React 19.2.x, TypeScript 6.x strict, Redux Toolkit 2.x, React Redux 9.x, Router 6.30.x |
| UI / transport | Bootstrap 5.3.x, React Bootstrap 2.x, Axios 1.x |
| Build | Node 24 LTS, npm 11.x, Vite 8.x |
| DB | MySQL 8.4 LTS InnoDB |
| Tests | PHPUnit, Vitest, RTL, Playwright ensuite |
| Calcul | Brick Math exact (D38), version à fixer |
Lockfiles composer.lock/package-lock.json versionnés ; installations depuis lockfiles, pas de mise à jour implicite dans CI ou production. Vérifier support PHP, extensions, Composer platform, node engines, peerDependencies (React/Router/Bootstrap/TS/Vite/Vitest), architecture CPU et versions d'images. Choisir versions correctives compatibles et digests immuables à l'initialisation. Vérifier d'abord un clone propre et reproduire build/test avec même familles. Incompatibilité : bloquer, documenter erreur, proposer résolution sans --force/legacy-peer-deps ni fallback vers branche non validée. Mises à jour dédiées en PR, audit, tests et traçabilité ; pas de dépendance ajoutée sans utilité. Composer et npm ne sont pas exécutés ici. DOP-05, OPT-01/02.
