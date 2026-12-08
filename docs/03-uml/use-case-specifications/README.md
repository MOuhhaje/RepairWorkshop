# Phase 3.3 — Spécifications textuelles (v0.11)

42 fiches CU-01 à CU-42 réparties en 8 domaines. 37 Must, 3 Should, 2 Could. Toutes contiennent objectif, acteurs, priorité, déclencheur, préconditions, scénario nominal, variantes, exceptions, postconditions, RG, CA et liens vers tests (ou à spécifier). Les conditions communes sont applicables à chaque fiche. Les 46 EF sont reliées, EF-02 transversal. D24–D31 sont consolidées ; aucune implémentation ni exécution de tests attestée.

- [Conditions communes](00-common-conditions.md)
- [DCU-01 — Authentification et administration](01-authentification.md) — CU-01, CU-02, CU-03, CU-04
- [DCU-02 — Clients, appareils, réception et annulation](02-reception.md) — CU-05, CU-06, CU-07, CU-08, CU-09, CU-42
- [DCU-03 — Diagnostics et tarification](03-diagnostic.md) — CU-10, CU-11, CU-12
- [DCU-04 — Devis](04-devis.md) — CU-13, CU-14, CU-15, CU-16, CU-17, CU-18, CU-19
- [DCU-05 — Stock et réservations](05-stock.md) — CU-20, CU-21, CU-22, CU-23, CU-24, CU-25
- [DCU-06 — Interventions techniques](06-interventions.md) — CU-26, CU-27
- [DCU-07 — Finance et restitution](07-finance.md) — CU-28, CU-29, CU-30, CU-31, CU-32, CU-33
- [DCU-08 — Espace client et pilotage](08-pilotage.md) — CU-34, CU-35, CU-36, CU-37, CU-38, CU-39, CU-40, CU-41
- [Traçabilité CU–EF–CA–RG–T](09-traceability.md)
- [Arbitrages résolus et précisions](10-open-issues.md)

## Activités et classes (publiées) ; séquences à faire

DA-01 inscription/vérification ; DA-02 réception/affectation ; DA-03 accord/diagnostic ; DA-04 devis/décision ; DA-05 révision/réacceptation ; DA-06 réservation/mouvements/retour/perte ; DA-07 travaux/tests ; DA-08 frais/paiement ; DA-09 correction/remboursement/dette ; DA-10 annulation/abandon/restitution. Garder D30 simplifiée et distinguer CU-42 de CU-33.


## Compléments v0.11

D32–D38 validées (D38 = report). Voir [référentiel métier](../../02-requirements/00-decisions-regles-metier.md) et [modèle de classes](../class-diagrams/README.md). D33 interdit la réaffectation ; D36 crée la situation financière à finalisation seulement ; D37 ajoute INTERROMPU. D38 ne valide aucune précision interne, arrondi ou barème nouveau.

D39–D45 consolidées, CU-04 et CU-29 étendus ; 42 CU, 46 EF, 87 RG, 100 tests. Voir [états-transitions](../state-diagrams/README.md).
