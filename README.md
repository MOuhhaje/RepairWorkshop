# Gestion d’un atelier de réparation

Mini-projet OFPPT — M204 / C12 — Développer en front end.
Application web de gestion des clients, appareils électroniques, interventions, devis, pièces de rechange et paiements, avec espace client authentifié.

## Documentation

### Phase 1 — Analyse métier (instantané v0.3)

Les décisions et règles actualisées sont dans la phase 2 v0.5.
- [Contexte, problématique et objectifs](docs/01-discovery/01-contexte-objectifs.md)
- [Décisions, acteurs et processus métier](docs/01-discovery/02-acteurs-processus.md)
- [Catalogue des 38 règles de gestion](docs/01-discovery/03-regles-gestion.md)
- [Périmètre et exigences préliminaires](docs/01-discovery/04-perimetre-exigences.md)
- [Indicateurs, risques et scénarios de validation](docs/01-discovery/05-validation-risques.md)

### Phase 2 — Ingénierie des exigences (v0.5)

- [Décisions D01–D23 et règles métier consolidées](docs/02-requirements/00-decisions-regles-metier.md)
- [Exigences fonctionnelles](docs/02-requirements/01-functional-requirements.md)
- [Exigences non fonctionnelles](docs/02-requirements/02-non-functional-requirements.md)
- [Contraintes techniques et académiques](docs/02-requirements/03-technical-constraints.md)
- [Critères d'acceptation](docs/02-requirements/04-acceptance-criteria.md)
- [Matrice de traçabilité](docs/02-requirements/05-traceability-matrix.md)
- [Plan de tests](docs/02-requirements/06-test-plan.md)
- [MVP, KPI et arbitrages](docs/02-requirements/07-mvp-scope.md)

- [Politiques métier et matrice des permissions](docs/02-requirements/08-business-policies.md)

### Phase 3 — Analyse et conception UML (v0.6)

- [Index UML et hypothèses](docs/03-uml/README.md)
- [Diagramme de contexte](docs/03-uml/01-system-context.md)
- [Acteurs](docs/03-uml/02-actors.md)
- [Catalogue des 41 cas d'utilisation](docs/03-uml/03-use-case-catalog.md)
- [Matrice EF ↔ CU](docs/03-uml/04-traceability-matrix.md)
- [Huit diagrammes et sources PlantUML](docs/03-uml/use-case-diagrams/README.md)

### Identité visuelle — proposition v1.0
- [Charte graphique RepairFlow](docs/02-design/charte-graphique.md)
- [Logo horizontal](docs/02-design/assets/logo-horizontal.svg) · [Logotype](docs/02-design/assets/logo-wordmark.svg) · [Symbole](docs/02-design/assets/logo-symbol.svg) · [Version sombre](docs/02-design/assets/logo-dark.svg)

La charte est une proposition à valider. Les maquettes sont différées jusqu'à la finalisation de la conception.

### Documents de conception (instantanés v0.2)
- [Document de conception (Word)](docs/Document_de_conception.docx)
- [Document de conception (Markdown)](docs/conception.md)
- [Historique des modifications](CHANGELOG.md)

## État du projet

Phases 1 et 2 documentées ; D01–D23 validées. Référentiel courant v0.5 : diagnostic payant par catégorie, frais d'échec plafonnés, paiement intégral espèces, réservation et CUMP, inscription vérifiée sans liaison historique, versionnement et rôles uniques. Les précisions résiduelles et O10–O12 restent ouvertes. Aucun test exécuté ni développement attesté. Conception UML v0.6 : contexte, acteurs, catalogue, traçabilité et huit diagrammes publiés. Prochaine étape : spécifications textuelles des CU.

Le travail individuel souhaité reste soumis à l’autorisation du formateur.

## Organisation

Conserver les instantanés de découverte et maintenir le référentiel d'exigences courant ; synchroniser le document de conception Word et Markdown lors de sa prochaine révision. Consigner les modifications dans CHANGELOG.md. Le README de livraison sera complété avec captures, installation, comptes de test, fonctionnalités réalisées/non réalisées, bugs connus, architecture et répartition du travail.
