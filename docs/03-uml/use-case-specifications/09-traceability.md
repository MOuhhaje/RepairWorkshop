# Matrice des spécifications — v0.11

Références officielles de la [matrice EF ↔ CU](../04-traceability-matrix.md). Les cas liés à la préparation d'une opération ne l'exécutent pas nécessairement : CU-42 prépare CU-29 et CU-33 sans finaliser systématiquement le montant ni restituer. EF-02/CA-02 transversal. Les tests ci-dessous sont ciblés, non exhaustifs et non exécutés.

| CU | EF | CA | RG / CT | Tests proposés | Fiche |
| --- | --- | --- | --- | --- | --- |
| CU-01 | EF-01 | CA-01 | RG01,RG02,RG03,RG57 | T09,T10 | [DCU-01](01-authentification.md) |
| CU-02 | EF-31 | CA-31 | RG01,RG02,RG43,RG44,RG57,RG65 | T21,T22,T46 | [DCU-01](01-authentification.md) |
| CU-03 | EF-31 | CA-31 | RG04,RG43,RG44,RG57,RG65 | T22,T46,T60 | [DCU-01](01-authentification.md) |
| CU-04 | EF-03 | CA-03 | RG01,RG02,RG03,RG58 | T10,T47 | [DCU-01](01-authentification.md) |
| CU-05 | EF-04 | CA-04 | RG04,RG05,RG44,RG65 | T22,T60 | [DCU-02](02-reception.md) |
| CU-06 | EF-05 | CA-05 | RG06,RG07,RG65 | À spécifier | [DCU-02](02-reception.md) |
| CU-07 | EF-06 | CA-06 | RG06,RG07,RG08,RG36,RG65 | T11,T60 | [DCU-02](02-reception.md) |
| CU-08 | EF-06, EF-08 | CA-06, CA-08 | RG02,RG07,RG58 | T47 | [DCU-02](02-reception.md) |
| CU-09 | EF-07 | CA-07 | RG09,RG13,RG58 | T28 | [DCU-02](02-reception.md) |
| CU-10 | EF-36 | CA-36 | RG39,RG49,RG56 | T33 | [DCU-03](03-diagnostic.md) |
| CU-11 | EF-32, EF-37 | CA-32, CA-37 | RG10,RG39,RG49,RG65,RG66 | T23,T34,T61,T70 | [DCU-03](03-diagnostic.md) |
| CU-12 | EF-09, EF-15, EF-32 | CA-09, CA-15, CA-32 | RG09,RG10,RG34,RG36,RG39,RG49,RG66 | T23,T34,T61 | [DCU-03](03-diagnostic.md) |
| CU-13 | EF-10, EF-32 | CA-10, CA-32 | RG14,RG15,RG16,RG19,RG39,RG41,RG55,RG56 | T12,T45 | [DCU-04](04-devis.md) |
| CU-14 | EF-11, EF-15, EF-41 | CA-11, CA-15, CA-41 | RG10,RG14,RG19,RG34,RG36,RG54 | T44,T56 | [DCU-04](04-devis.md) |
| CU-15 | EF-12, EF-15, EF-38, EF-41 | CA-12, CA-15, CA-38, CA-41 | RG11,RG17,RG18,RG19,RG34,RG36,RG37,RG42,RG50,RG54,RG68 | T27,T29,T44,T50,T56 | [DCU-04](04-devis.md) |
| CU-16 | EF-12, EF-15 | CA-12, CA-15 | RG11,RG17,RG34,RG36,RG39,RG40,RG67 | T62,T63 | [DCU-04](04-devis.md) |
| CU-17 | EF-13, EF-15, EF-39 | CA-13, CA-15, CA-39 | RG11,RG18,RG19,RG34,RG36,RG51,RG54,RG55,RG67 | T07,T26,T45,T49,T62 | [DCU-04](04-devis.md) |
| CU-18 | EF-41 | CA-41 | RG54 | T44,T56 | [DCU-04](04-devis.md) |
| CU-19 | EF-42 | CA-42 | RG15,RG18,RG55,RG56 | T45 | [DCU-04](04-devis.md) |
| CU-20 | EF-19 | CA-19 | RG02,RG11,RG37,RG42,RG58,RG68 | T27 | [DCU-05](05-stock.md) |
| CU-21 | EF-19, EF-38 | CA-19, CA-38 | RG21,RG22,RG37,RG42,RG50,RG51,RG53,RG68 | T02,T27,T29,T50 | [DCU-05](05-stock.md) |
| CU-22 | EF-39 | CA-39 | RG21,RG42,RG50,RG51,RG64,RG68,RG72 | T41,T49,T57 | [DCU-05](05-stock.md) |
| CU-23 | EF-17 | CA-17 | RG20,RG21,RG25,RG26 | À spécifier | [DCU-05](05-stock.md) |
| CU-24 | EF-18, EF-40, EF-46 | CA-18, CA-40, CA-46 | RG21,RG22,RG23,RG24,RG42,RG52,RG53,RG70,RG71 | T13,T32,T42,T43,T51,T53,T66,T67,T71 | [DCU-05](05-stock.md) |
| CU-25 | EF-20 | CA-20 | RG21,RG25 | À spécifier | [DCU-05](05-stock.md) |
| CU-26 | EF-14, EF-15, EF-46 | CA-14, CA-15, CA-46 | RG09,RG10,RG11,RG12,RG13,RG23,RG34,RG35,RG36,RG37,RG46,RG63,RG68,RG70 | T01,T26,T58,T59,T69 | [DCU-06](06-interventions.md) |
| CU-27 | EF-15, EF-16 | CA-15, CA-16 | RG12,RG34,RG36,RG40,RG46 | T08,T31 | [DCU-06](06-interventions.md) |
| CU-28 | EF-33 | CA-33 | RG39,RG40,RG41,RG47,RG53,RG67,RG70,RG71 | T24,T25,T35,T55,T62,T63,T71 | [DCU-07](07-finance.md) |
| CU-29 | EF-34 | CA-34 | RG15,RG30,RG39,RG40,RG41,RG46,RG47,RG48,RG55,RG56,RG59,RG64,RG67 | T24,T35,T36,T55,T62,T63,T72,T73 | [DCU-07](07-finance.md) |
| CU-30 | EF-21 | CA-21 | RG27,RG28,RG29,RG30,RG31,RG45,RG56,RG59,RG60,RG69 | T03,T04,T19,T30,T38,T64 | [DCU-07](07-finance.md) |
| CU-31 | EF-22, EF-43 | CA-22, CA-43 | RG13,RG31,RG33,RG60,RG61,RG69 | T39,T40,T54,T64,T65 | [DCU-07](07-finance.md) |
| CU-32 | EF-43 | CA-43 | RG33,RG60,RG61,RG69 | T40,T64,T65 | [DCU-07](07-finance.md) |
| CU-33 | EF-15, EF-23, EF-35, EF-39 | CA-15, CA-23, CA-35, CA-39 | RG12,RG13,RG32,RG34,RG35,RG36,RG38,RG46,RG48,RG51,RG59,RG64,RG69,RG72 | T05,T20,T31,T36,T37,T65,T68,T73 | [DCU-07](07-finance.md) |
| CU-34 | EF-24 | CA-24 | RG04,RG43,RG44,RG57,RG58,RG65 | T06,T22,T46 | [DCU-08](08-pilotage.md) |
| CU-35 | EF-28 | CA-28 | RG04,RG19,RG27,RG30,RG33,RG56,RG69 | T48 | [DCU-08](08-pilotage.md) |
| CU-36 | EF-25 | CA-25 | RG02,RG46,RG60,RG61,RG69 | T18,T31,T64 | [DCU-08](08-pilotage.md) |
| CU-37 | EF-26 | CA-26 | RG02,RG58,CT-08,CT-09,CT-18 | T14,T15 | [DCU-08](08-pilotage.md) |
| CU-38 | EF-27 | CA-27 | RG02,RG24,RG36,RG42,RG58,RG64,RG71 | À spécifier | [DCU-08](08-pilotage.md) |
| CU-39 | EF-29 | CA-29 | RG04,RG58 | À spécifier | [DCU-08](08-pilotage.md) |
| CU-40 | EF-30 | CA-30 | RG02,RG04,RG58 | À spécifier | [DCU-08](08-pilotage.md) |
| CU-41 | EF-39, EF-44 | CA-39, CA-44 | RG13,RG35,RG36,RG38,RG48,RG51,RG62,RG72 | T52,T68 | [DCU-08](08-pilotage.md) |
| CU-42 | EF-15, EF-34, EF-35, EF-39, EF-45 | CA-15, CA-34, CA-35, CA-39, CA-45 | RG13,RG34,RG35,RG36,RG40,RG48,RG51,RG63,RG64,RG67,RG68 | T57,T58,T59,T69,T72,T73 | [DCU-02](02-reception.md) |


## Compléments v0.11

D32–D38 validées (D38 = report). Voir [référentiel métier](../../02-requirements/00-decisions-regles-metier.md) et [modèle de classes](../class-diagrams/README.md). D33 interdit la réaffectation ; D36 crée la situation financière à finalisation seulement ; D37 ajoute INTERROMPU. D38 ne valide aucune précision interne, arrondi ou barème nouveau.

## Traçabilité D32–D38

| Décision | RG | CU principaux | DA | Tests |
|---|---|---|---|---|
| D32 | RG73 | CU-12, CU-13 | DA-03 | T74 |
| D33 | RG74 | CU-08, CU-09, CU-26 | DA-02, DA-07 | T75, T76, T85 |
| D34 | RG75 | CU-13, CU-15, CU-16, CU-17 | DA-04, DA-05 | T77 |
| D35 | RG76 | CU-24, CU-26 | DA-06, DA-07 | T78, T79 |
| D36 | RG77 | CU-29, CU-30, CU-33 | DA-08, DA-10 | T80, T81 |
| D37 | RG78 | CU-42, CU-33, CU-36 | DA-10 | T82, T83 |
| D38 | RG79 | CU-19, CU-24, CU-28 | DA-04, DA-06, DA-08 | T84 |

## D39–D45 — compléments de traçabilité

| Décision | RG | CU | EF | CA | Tests |
|---|---|---|---|---|---|
| D39 | RG80 | CU-01, CU-03, CU-04 | EF-02, EF-03, EF-31 | CA-02, CA-03, CA-31 | T86 |
| D40 | RG81 | CU-11, CU-12, CU-16, CU-29, CU-33, CU-42 | EF-15, EF-34, EF-35, EF-39, EF-45 | CA-15, CA-34, CA-35, CA-39, CA-45 | T87–88 |
| D41 | RG82 | CU-14–19, CU-22 | EF-11, EF-12, EF-13, EF-39, EF-41, EF-42 | CA-11, CA-12, CA-13, CA-39, CA-41, CA-42 | T89–91 |
| D42 | RG83 | CU-26, CU-27 | EF-14, EF-15, EF-16 | CA-14, CA-15, CA-16 | T92 |
| D43 | RG84 | CU-29–33 | EF-21, EF-23, EF-34, EF-35, EF-43 | CA-21, CA-23, CA-34, CA-35, CA-43 | T93–96 |
| D44 | RG85, RG86 | CU-21, CU-22, CU-24, CU-26, CU-27 | EF-14, EF-16, EF-18, EF-19, EF-23, EF-38, EF-39 | CA-14, CA-16, CA-18, CA-19, CA-23, CA-38, CA-39 | T97–99 |
| D45 | RG87 | CU-19, CU-24, CU-29 | EF-34, EF-40, EF-42 | CA-34, CA-40, CA-42 | T100 |
