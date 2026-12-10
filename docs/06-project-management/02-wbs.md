# WBS — 18 work packages
| WBS | Ensemble | Lots | JH |
| --- | --- | --- | --- |
| 1 | Cadrage et fondations | A,B | 15 |
| 2 | Identité et interface | C,D | 21 |
| 3 | Réception et diagnostic | E,F,G | 28 |
| 4 | Devis et stock | H,I,J | 38 |
| 5 | Cycle technique | K,L | 19 |
| 6 | Finance | M,N | 29 |
| 7 | Services transversaux | O,P | 17 |
| 8 | Qualité et livraison | Q,R | 21 |
| Lot | Livrable | Prédécesseurs | US | Charge JH |
| --- | --- | --- | --- | --- |
| A | Cadrage professionnel et arbitrages | — | US-01–US-02 | 5 |
| B | Socle monorepo, MySQL, contrats, CI | A | US-03–US-04 | 10 |
| C | Identity : comptes, sessions, RBAC | B | US-05–US-06 | 13 |
| D | Design system, shells et composants UI | B | US-07–US-08 | 8 |
| E | Reception : clients, catégories, appareils | C, D | US-09–US-10 | 9 |
| F | Dossiers : réception, affectation, état | E | US-11–US-12 | 10 |
| G | Diagnostic et tarifs historiques | F | US-13–US-14 | 9 |
| H | Quotes : lignes, versions, accords | G | US-15–US-16 | 14 |
| I | Stock : catalogue, mouvements, CUMP | B, C, D | US-17–US-18 | 11 |
| J | D44 : lots, demandes et relance | H, I | US-19–US-20 | 13 |
| K | Interventions, tests, reprise | J | US-21–US-22 | 12 |
| L | Exceptions, annulation et abandon | K | US-23–US-24 | 7 |
| M | Finance : coûts, finalisation, D43 | L, H, I | US-25–US-26 | 16 |
| N | Paiements, corrections, restitution | M | US-27–US-28 | 13 |
| O | Portail et documents autorisés | N | US-29–US-30 | 9 |
| P | Recherche, KPI et historiques | F, N | US-31–US-32 | 8 |
| Q | Recette intégrée, sécurité, charge, UX | O, P | US-33–US-34 | 13 |
| R | Staging, restauration, livraison pilote | Q | US-35–US-36 | 8 |
Total 188 JH ; extensions US-37–38 = 9 JH non inclus. Charge inclut développement, tests unitaires/intégration et documentation au fil de l’eau. Q = qualité transverse ; ne pas reporter tous les tests à Q. Dépendances de lot sont des regroupements prudents, pas une obligation de produire le backend entier avant l’UI. Les portions minimales du portail nécessaires aux accords sont incluses G/H ; O consolide le portail complet. Sorties et planification J/K intégrées par tranche verticale : la planification nécessaire à la sortie doit exister avant toute sortie effective. Aucun contournement des gardes métier.
