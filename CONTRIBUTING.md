# Organisation Git — RepairWorkshop

Cette convention de travail est validée dans son principe par OP-09/10 (v0.20) pour le produit professionnel RepairWorkshop (GP-12). Les contraintes OFPPT restent des sources historiques du projet académique distinct. Le référentiel métier et les exigences validées restent dans docs/02-requirements ; les modèles UML dans docs/03-uml.

## Branches

- `main` : référence stable.
- `feature/<sujet>` : nouvelle fonctionnalité.
- `fix/<sujet>` : correction.
- `docs/<sujet>` : documentation et UML.
- `refactor/<sujet>` : restructuration.
- `chore/<sujet>` : maintenance et configuration.
- `test/<sujet>` : tests.
- `hotfix/<sujet>` : correction urgente en production.

Créer les branches à partir de main à jour, pour une tâche identifiable. Ouvrir une pull request vers main, vérifier le diff, puis fusionner lorsque les critères d'acceptation sont satisfaits. Supprimer la branche temporaire après fusion. Aucune réécriture forcée de main.

## Commits

Format retenu : `type(scope): description`. Le scope est facultatif.
Types : feat, fix, docs, refactor, test, chore, ci, style.

Exemples :
- `docs(uml): add business class diagram`
- `feat(clients): implement client creation`
- `fix(stock): prevent negative inventory`
- `test(quotes): cover approval rule`

Conserver des commits atomiques et lisibles, répartis sur toute la période. Le seuil académique historique de 20 commits ne constitue pas un objectif artificiel du produit professionnel. Chaque contribution doit rester explicable et traçable.

## Tâches et revues

Utiliser GitHub Issues pour les fonctionnalités, les anomalies et les décisions. Mentionner les identifiants EF, ENF, RG, CU ou CT concernés lorsqu'ils existent. Lier la pull request à l'issue correspondante. Pour chaque changement métier, actualiser la traçabilité et le CHANGELOG lorsque nécessaire. Les documents de découverte sont des instantanés : ne pas les confondre avec le référentiel courant.

## Sécurité et qualité

Ne jamais commiter de secrets, de données personnelles réelles ou de fichiers .env locaux. Utiliser des exemples fictifs pour les démonstrations. Vérifier les droits côté serveur, les règles métier, les états chargement/erreur/vide/rempli, les tests pertinents et la cohérence de la documentation. Les principes des contrôles et pipelines sont validés par OP-01–20 ; commandes, versions exactes et configurations seront définies à l'initialisation. Respecter la [Definition of Done](docs/04-architecture/operational-design/03-definition-of-done.md) et la [stratégie Git/versions](docs/04-architecture/operational-design/08-git-workflow-versioning.md). Protection effective de main à configurer selon les possibilités du dépôt privé ; aucun réglage activé par la phase 4.9.

## Flux de travail local

```bash
git switch main
git pull --ff-only origin main
git switch -c feature/nom-de-la-tache
# modifier et vérifier les fichiers
git add <fichiers>
git commit -m "feat(scope): description"
git push -u origin feature/nom-de-la-tache
```

Ouvrir ensuite une pull request vers main sur GitHub. Si une règle de protection est activée, respecter ses exigences.

## Monorepo — phase 7.2

- Deux applications indépendantes : backend/ et frontend/ ; aucun package.json ou composer.json racine. Ne jamais initialiser un dépôt Git imbriqué.
- Les README de préparation présents dans les deux dossiers rendent ceux-ci non vides. Lors des phases 7.3/7.4 autorisées, générer dans un répertoire temporaire isolé avec les runtimes vérifiés ; inspecter le résultat, retirer tout .git imbriqué et transférer les fichiers explicitement, sans remplacer la documentation de préparation. Aucun install script ou migration automatique non contrôlé.
- Les lockfiles applicatifs futurs sont versionnés ; pas de contournement des contraintes de versions. Ne pas commiter .env, auth.json, tokens npm, clés, dumps ou données réelles ; une configuration npm versionnée doit être sans credentials. Les règles d'exclusion ne remplacent pas le scan de secrets.
- Le root .env.example est exclusivement un exemple d'interpolation Compose. backend/.env.example et frontend/.env.example seront définis à leurs phases propres. Tout VITE_* est public ; API relative même origine, aucune clé ou session dans le bundle. Aucun fichier local .env à créer avant besoin autorisé.
- Avant fusion : vérifier diff, SHA, contrôles pertinents et préserver OpenAPI/MPD. Si publication bloquée, conserver la branche et signaler le blocage ; aucun force-push ni contournement.

Voir [organisation 7.2](docs/07-initialization/09-monorepo-foundation.md). Les phases 7.3/7.4 nécessitent une autorisation distincte.
