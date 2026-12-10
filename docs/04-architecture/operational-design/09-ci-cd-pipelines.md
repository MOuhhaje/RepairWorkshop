# GitHub Actions — OP-11/12
| Workflow candidat | Déclencheur | Contrôles |
| --- | --- | --- |
| ci.yml | PR / push main | Backend + frontend + contrat + intégration + sécurité |
| release.yml | tag app approuvé | CI du même SHA, build immuable, manifeste |
| deploy.yml | release approuvée / manuel | vérifier artefact, verrou déploiement, sauvegarde, migration, smoke |
| maintenance.yml | planifié / manuel autorisé | contrôles maintenance, non gestes métier |
Backend : installation lockfile, Pint, Larastan/PHPStan, PHPUnit avec MySQL 8.4 et migrations test, validation HTTP. Frontend : npm ci, ESLint/Prettier, tsc strict, Vitest/RTL, build Vite, drift types. Contrat : lint/refs et vérification schémas. Intégration/E2E progressifs obligatoires pour parcours déclarés de la release ; échec bloque. Pas de suite verte vide ; rapports et artefacts liés SHA. CI de documentation peut vérifier liens/syntaxe sans prétendre exécuter tests app. Release vérifie statut même SHA, construit une fois, promotion artefact exact ; aucun secret production dans build, registry et mécanisme de transfert ouverts.
Permissions GITHUB_TOKEN minimales par job, actions tierces épinglées SHA complet, secrets d'environnement distincts, aucun secret ni réseau prod sur PR non fiable, ne pas exécuter code PR non approuvé avec secrets. Scans Composer/npm et secrets/images ; Dependabot/Gitleaks/Trivy candidats ; zéro critique non traitée. Approbation explicite prod (mécanisme disponible à vérifier), verrou de concurrence sans interruption aveugle d'une migration en cours, contrôle d'intégrité et journal de release. Runners, versions, stockage artefacts et transport à déterminer ; aucun YAML créé. DOP-05.

## Phase 7.7 — avenant INIT-R02/CI
[CI permanente et stratégie de release](../../07-initialization/14-continuous-integration.md). Next build remplace Vite, contrat v0.19.1 actif, locks obligatoires, scans Gitleaks/Trivy/Syft et gate agrégée. Aucun DDL, aucun déploiement, aucun tag. Résultats par SHA ; anciennes mentions Vite historiques.
