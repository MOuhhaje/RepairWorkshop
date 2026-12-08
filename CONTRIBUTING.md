# Organisation Git — RepairWorkshop

Cette convention de travail est validée dans son principe par OP-09/10 (v0.20) pour le mini-projet OFPPT. Le référentiel métier et les exigences validées restent dans docs/02-requirements ; les modèles UML dans docs/03-uml.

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

Conserver des commits atomiques et lisibles, répartis sur toute la période. Le cahier des charges exige au moins 20 commits ; ne pas créer de commits artificiels pour atteindre ce seuil. Chaque membre doit pouvoir expliquer ses contributions.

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
