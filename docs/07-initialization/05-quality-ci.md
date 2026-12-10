# Standards, configuration et CI — préparation
## TypeScript 6
INIT-06 : strict, moduleResolution bundler, JSX react-jsx, noEmit, alias @/* vers ./src/* dans le tsconfig applicatif, sans baseUrl déprécié ; Vite et Vitest doivent résoudre le même alias. Exemple documentaire non exécutable :
```json
{"compilerOptions":{"strict":true,"module":"ESNext","moduleResolution":"bundler","jsx":"react-jsx","noEmit":true,"paths":{"@/*":["./src/*"]}}}
```
Ne pas masquer les erreurs par ignoreDeprecations global, @ts-ignore ou désactivation strict. Configurations exactes, types React/Node et plugin React à vérifier par build.
## Design system
INIT-07 : plugin @tailwindcss/vite, CSS-first @import "tailwindcss", tokens CG v2.0, @theme inline, .dark et variante dark cohérente. Registry shadcn Base UI, @base-ui/react, primitives générées dans src/shared/components/ui, versionnées ; pas de réécriture automatique de composants. Geist/Geist Mono locaux à intégrer avec Fontsource selon compatibilité. Light/Dark/System, préférence UI seule, aucun secret ni session persistée. Navigateur cible moderne Tailwind v4 (Chrome 111+, Safari 16.4+, Firefox 128+ selon revue 7.1) ; confirmer cibles de recette réelles.
## Qualité et workflows
| Job / workflow futur | Contrôles |
| --- | --- |
| ci.yml backend | composer install lockfile ; check-platform-reqs, Pint, PHPStan/Larastan, PHPUnit avec MySQL dédié |
| ci.yml frontend | npm ci ; ESLint, Prettier check, tsc strict, Vitest/RTL, Vite build |
| ci.yml contrat | OpenAPI lint/refs, génération types et contrôle drift ; Redocly/openapi-typescript candidats |
| ci.yml intégration | Smoke et E2E progressifs ; preuves SHA ; pas de suite vide réputée verte |
| release.yml | Build immuable après CI du même SHA ; ultérieur |
| deploy.yml | Approbation, sauvegarde, migration contrôlée, smoke ; ultérieur |
| maintenance.yml | Contrôles exploitation ; ultérieur |
| prototype-ux.yml (existant) | Préservé séparément, aucune modification |
PSR-12, Pint, SOLID, TS strict, GitHub Flow/PR, commits conventionnels. SHA complets pour actions, permissions minimales, secrets isolés, aucun secret prod sur PR, scans Composer/npm/images/secrets ; critique non traitée bloque. Pas de déploiement ni changement de protection GitHub ici. Couverture 80/70 %, niveaux PHPStan 5/8, outils scanners et runners restent candidats OP. Tests métier et concurrence dès lots concernés, 16 FT de socle distincts des 191 références applicatives et 36 RUX.
