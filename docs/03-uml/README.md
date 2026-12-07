# Phase 3 — Analyse et conception UML (v0.6)

Référentiel : v0.5, commit `48a10c3e21b46453231c10380f85d798e23aa726`. Aucun changement aux 23 décisions, 62 RG, 44 EF, 32 ENF et 56 scénarios de validation. Les modèles de cette phase constituent une proposition de conception, pas des fonctionnalités implémentées.

- [Diagramme de contexte](01-system-context.md)
- [Acteurs](02-actors.md)
- [Catalogue CU-01 à CU-41](03-use-case-catalog.md)
- [Matrice EF ↔ CU](04-traceability-matrix.md)
- [Huit diagrammes détaillés et sources PlantUML](use-case-diagrams/README.md)

## Avancement

6/11 livrables de conception documentés : frontière, contexte, acteurs, catalogue, traçabilité et diagrammes de cas d'utilisation. Restent spécifications textuelles des 41 CU, activités, classes, séquences, états-transitions. Les 41 CU et 19 AUX sont des choix de modélisation ; les 44 EF ont un lien documentaire (EF-02 transversal). Aucun test exécuté. Les aperçus SVG de la publication sont reconstruits à partir des modèles PlantUML ; les rendus PNG/DOT originaux restent dans l'archive locale fournie séparément.

## Hypothèses ouvertes

- Parcours d'accord du client sans compte, preuve d'accord diagnostic, absence de rattachement historique D20. Imposer inscription avant nouveau dossier est une proposition non validée.
- Réservation atomique tout ou rien, libération lors de révision, coût historique des retours ; préciser l'annulation et les réservations non sorties.
- Plafond des frais après refus de devis révisé, remboursement après restitution et dette.
- Permissions opérationnelles de lecture des documents et historiques ; validation des extensions conditionnelles, acteur messagerie envisagé.
- O10–O12 inchangés : architecture, planification et performance/qualité. Voir [arbitrages v0.5](../02-requirements/07-mvp-scope.md).
- Le catalogue groupe certains objectifs (session, corrections, CRUD) ; la spécification textuelle distinguera les variantes et les préconditions. L'annulation d'un dossier n'a pas de CU autonome ; rattachement à préciser, sans changement implicite des EF/RG.

Les sources PlantUML n'ont pas été rendues avec PlantUML dans cette publication. Les documents de conception Word/Markdown v0.2 restent historiques, à synchroniser en fin de conception.
