# Matrice de traçabilité — séquences v0.10 (base métier v0.9)

Références documentaires : [CU](https://github.com/MOuhhaje/RepairWorkshop/tree/5623d2439eb0504f060cb9ff98e111eea84375bd/docs/03-uml/use-case-specifications), [activités](https://github.com/MOuhhaje/RepairWorkshop/tree/5623d2439eb0504f060cb9ff98e111eea84375bd/docs/03-uml/activity-diagrams), [RG et tests](https://github.com/MOuhhaje/RepairWorkshop/tree/5623d2439eb0504f060cb9ff98e111eea84375bd/docs/02-requirements). Les références sont indicatives : ne signifient pas couverture exhaustive ni exécution. Les CU de support restent dans leurs fiches. EF-02 transversal.

| DS | CU principaux | CU de contexte supplémentaires | DA | D | RG | Tests ciblés |
|---|---|---|---|---|---|---|
| DS-01 | CU-01, CU-02, CU-03 | — | DA-01 | D05, D12, D20, D23, D25 | RG01–04, RG43–44, RG57–58, RG65 | T09,T10,T21,T22,T46,T60 |
| DS-02 | CU-07, CU-09 | CU-05, CU-06, CU-08 | DA-02 | D01, D02, D10, D20, D23, D25, D33, D36 | RG05–09, RG36, RG58, RG65, RG74, RG77 | T11,T28,T47,T60,T75,T76,T80,T85 |
| DS-03 | CU-11, CU-12 | CU-10 | DA-03 | D07, D15, D23, D26, D32, D33 | RG09–10, RG39, RG49, RG66, RG73–74 | T23,T33,T34,T61,T70,T74,T85 |
| DS-04 | CU-13, CU-14, CU-19 | CU-18 | DA-04 | D03, D07, D15, D21, D22, D34, D38 | RG10, RG14–16, RG19, RG39, RG54–56, RG75, RG79 | T12,T44,T45,T56,T77,T84 |
| DS-05 | CU-15, CU-16, CU-21 | — | DA-04, DA-06 | D03, D11, D19, D21, D23, D28, D34 | RG11, RG17–19, RG21–22, RG37, RG42, RG50–51, RG54, RG68, RG75 | T02,T27,T29,T44,T50,T56,T77 |
| DS-06 | CU-17, CU-22 | CU-14, CU-15, CU-16, CU-19 | DA-05, DA-06 | D03, D09, D19, D21, D22, D27, D28, D33, D34, D35, D38 | RG18–19, RG51, RG54–55, RG67–68, RG74–76, RG79 | T07,T26,T45,T49,T62,T77,T79 |
| DS-07 | CU-20, CU-21, CU-22, CU-24 | — | DA-06 | D04, D11, D19, D28, D30, D33, D35, D38 | RG20–24, RG37, RG42, RG50–53, RG68, RG70–71, RG74, RG76, RG79 | T02,T13,T27,T29,T32,T41,T42,T43,T49,T50,T51,T53,T66,T67,T71,T78,T84 |
| DS-08 | CU-26, CU-27 | — | DA-07, DA-05, DA-06 | D03, D09, D10, D24, D28, D30, D32, D33, D35, D37 | RG09–13, RG23, RG34–37, RG46, RG63, RG68, RG70, RG74, RG76, RG78 | T01,T08,T26,T31,T58,T59,T69,T78,T79,T85 |
| DS-09 | CU-28, CU-29 | — | DA-08 | D06, D07, D08, D15, D16, D17, D22, D27, D30, D32, D34, D36, D37, D38 | RG15, RG30, RG39–41, RG46–48, RG53, RG55–56, RG59, RG67, RG70–71, RG73, RG75, RG77–79 | T23,T24,T25,T35,T36,T55,T62,T63,T71,T72,T73,T80,T81,T82,T84 |
| DS-10 | CU-30, CU-35 | — | DA-08 | D06, D13, D17, D18, D22, D29, D36 | RG27–31, RG45, RG56, RG59–60, RG69, RG77 | T03,T04,T19,T30,T38,T48,T64,T80,T81 |
| DS-11 | CU-31, CU-32 | — | DA-09 | D06, D18, D29, D36 | RG13, RG31, RG33, RG60–61, RG69, RG77 | T39,T40,T54,T64,T65 |
| DS-12 | CU-22, CU-42 | — | DA-10 | D24, D27, D28, D33, D35, D36, D37 | RG13, RG34–36, RG46, RG48, RG51, RG63–64, RG67–68, RG74, RG76–78 | T57,T58,T59,T69,T72,T73,T82,T83 |
| DS-13 | CU-41 | CU-22 | DA-10 | D17, D23, D28, D31 | RG13, RG35–36, RG38, RG48, RG51, RG62, RG72 | T52,T68 |
| DS-14 | CU-22, CU-33 | — | DA-10 | D06, D17, D24, D28, D29, D31, D36, D37 | RG12–13, RG32, RG35–38, RG46, RG48, RG51, RG59, RG69, RG72, RG77–78 | T05,T20,T31,T36,T37,T65,T68,T73,T80,T81,T82 |
| DS-15 | CU-08, CU-25, CU-32, CU-34, CU-35, CU-36, CU-37, CU-38 | — | — | D05, D17, D22, D23, D29, D30, D36, D37 | RG02, RG04, RG21, RG25, RG46, RG56, RG58, RG60–61, RG69, RG77–78 | T06,T14,T15,T18,T31,T47,T48,T64 |

## Couverture inverse des 42 CU

| CU | DS principaux | Statut |
|---|---|---|
| CU-01 | DS-01 | Scénario représenté (principal) |
| CU-02 | DS-01 | Scénario représenté (principal) |
| CU-03 | DS-01 | Scénario représenté (principal) |
| CU-04 | — | Spécification textuelle / support |
| CU-05 | — | Spécification textuelle / support ; contexte DS-02 |
| CU-06 | — | Spécification textuelle / support ; contexte DS-02 |
| CU-07 | DS-02 | Scénario représenté (principal) |
| CU-08 | DS-15 | Scénario représenté (principal) |
| CU-09 | DS-02 | Scénario représenté (principal) |
| CU-10 | — | Spécification textuelle / support ; contexte DS-03 |
| CU-11 | DS-03 | Scénario représenté (principal) |
| CU-12 | DS-03 | Scénario représenté (principal) |
| CU-13 | DS-04 | Scénario représenté (principal) |
| CU-14 | DS-04 | Scénario représenté (principal) |
| CU-15 | DS-05 | Scénario représenté (principal) |
| CU-16 | DS-05 | Scénario représenté (principal) |
| CU-17 | DS-06 | Scénario représenté (principal) |
| CU-18 | — | Spécification textuelle / support ; contexte DS-04 |
| CU-19 | DS-04 | Scénario représenté (principal) |
| CU-20 | DS-07 | Scénario représenté (principal) |
| CU-21 | DS-05, DS-07 | Scénario représenté (principal) |
| CU-22 | DS-06, DS-07, DS-12, DS-14 | Scénario représenté (principal) |
| CU-23 | — | Spécification textuelle / support |
| CU-24 | DS-07 | Scénario représenté (principal) |
| CU-25 | DS-15 | Scénario représenté (principal) |
| CU-26 | DS-08 | Scénario représenté (principal) |
| CU-27 | DS-08 | Scénario représenté (principal) |
| CU-28 | DS-09 | Scénario représenté (principal) |
| CU-29 | DS-09 | Scénario représenté (principal) |
| CU-30 | DS-10 | Scénario représenté (principal) |
| CU-31 | DS-11 | Scénario représenté (principal) |
| CU-32 | DS-11, DS-15 | Scénario représenté (principal) |
| CU-33 | DS-14 | Scénario représenté (principal) |
| CU-34 | DS-15 | Scénario représenté (principal) |
| CU-35 | DS-10, DS-15 | Scénario représenté (principal) |
| CU-36 | DS-15 | Scénario représenté (principal) |
| CU-37 | DS-15 | Scénario représenté (principal) |
| CU-38 | DS-15 | Scénario représenté (principal) |
| CU-39 | — | Spécification textuelle / support |
| CU-40 | — | Spécification textuelle / support |
| CU-41 | DS-13 | Scénario représenté (principal) |
| CU-42 | DS-12 | Scénario représenté (principal) |

## Frontières transactionnelles

| TX | DS | Objet |
|---|---|---|
| TX01 | DS-01 | création atomique |
| TX02 | DS-01 | vérification |
| TX03 | DS-02 | ouverture |
| TX04 | DS-02 | première affectation |
| TX05 | DS-03 | preuve d'accord |
| TX06 | DS-03 | diagnostic logique |
| TX07 | DS-04 | brouillon |
| TX08 | DS-04 | soumission |
| TX09 | DS-05 | décision et état initial de traitement |
| TX10 | DS-06 | suspension et versionnement |
| TX11 | DS-07 | réservation complète |
| TX12 | DS-07 | mouvement / libération |
| TX13 | DS-08 | planification |
| TX14 | DS-08 | concurrence démarrage / annulation |
| TX15 | DS-08 | résultats techniques |
| TX16 | DS-09 | création financière unique |
| TX17 | DS-10 | encaissement |
| TX18 | DS-11 | correction unique |
| TX19 | DS-12 | concurrence annulation / démarrage |
| TX20 | DS-13 | signalement |
| TX21 | DS-13 | décision officielle |
| TX22 | DS-14 | clôture et restitution |

Les transactions implicites des commandes simples (p. ex. enregistrement de frais, finalisation diagnostic, configuration) restent atomiques selon les règles, même si elles ne disposent pas de groupe TX numéroté. Les 22 groupes sont les frontières mises en évidence dans ces scénarios.

## Exigences et classes associées aux CU principaux

Liens dérivés des matrices publiées v0.9 ; une classe associée peut être consultée en arrière-plan, sans ligne de vie individuelle. CU-42 ne crée pas de SituationFinanciere ; la classe est associée au parcours de finalisation ultérieur. EF-02 et CA-02 transversaux. Les CA correspondants portent le même numéro que les EF dans v0.9.

| DS | EF associées | Classes de référence (union des CU principaux) |
|---|---|---|
| DS-01 | EF-01, EF-31 | Client, Utilisateur |
| DS-02 | EF-06, EF-07 | AffectationTechnicien, Appareil, Client, DossierReparation, HistoriqueStatut, Utilisateur |
| DS-03 | EF-09, EF-15, EF-32, EF-37 | AccordDiagnostic, Diagnostic, DossierReparation, TarifDiagnostic, Utilisateur |
| DS-04 | EF-10, EF-11, EF-15, EF-32, EF-41, EF-42 | Devis, Diagnostic, LigneDevis, ParametresAtelier, Utilisateur, VersionDevis |
| DS-05 | EF-12, EF-15, EF-19, EF-38, EF-41 | DecisionDevis, DossierReparation, EvenementReservation, Piece, ReservationStock, VersionDevis |
| DS-06 | EF-13, EF-15, EF-39 | DecisionDevis, Devis, EvenementReservation, Intervention, ReservationStock, VersionDevis |
| DS-07 | EF-18, EF-19, EF-38, EF-39, EF-40, EF-46 | DemandePiece, DossierReparation, EvenementReservation, Intervention, MouvementStock, Piece, ReservationStock, VersionDevis |
| DS-08 | EF-14, EF-15, EF-16, EF-46 | AffectationTechnicien, DossierReparation, Intervention, MouvementStock, TestTechnique, VersionDevis |
| DS-09 | EF-33, EF-34 | Diagnostic, DossierReparation, FraisReel, MouvementStock, SituationFinanciere, VersionDevis |
| DS-10 | EF-21, EF-28 | CorrectionPaiement, LigneDevis, Paiement, SituationFinanciere, VersionDevis |
| DS-11 | EF-22, EF-43 | CorrectionPaiement, Paiement, SituationFinanciere |
| DS-12 | EF-15, EF-34, EF-35, EF-39, EF-45 | Annulation, DossierReparation, EvenementReservation, Intervention, ReservationStock, SituationFinanciere |
| DS-13 | EF-39, EF-44 | Abandon, DossierReparation, ReservationStock |
| DS-14 | EF-15, EF-23, EF-35, EF-39 | DossierReparation, EvenementReservation, ReservationStock, Restitution, SituationFinanciere, TestTechnique |
| DS-15 | EF-06, EF-08, EF-20, EF-24, EF-25, EF-26, EF-27, EF-28, EF-43 | AffectationTechnicien, Appareil, Client, CorrectionPaiement, Devis, DossierReparation, EvenementReservation, HistoriqueStatut, LigneDevis, MouvementStock, Paiement, Piece, SituationFinanciere, VersionDevis |

## Couverture des décisions D01–D38

| Décision | DS associés | Observation |
|---|---|---|
| D01 | DS-02 | Lien de conception, non preuve d’exécution |
| D02 | DS-02 | Lien de conception, non preuve d’exécution |
| D03 | DS-04, DS-05, DS-06, DS-08 | Lien de conception, non preuve d’exécution |
| D04 | DS-07 | Lien de conception, non preuve d’exécution |
| D05 | DS-01, DS-15 | Lien de conception, non preuve d’exécution |
| D06 | DS-09, DS-10, DS-11, DS-14 | Lien de conception, non preuve d’exécution |
| D07 | DS-03, DS-04, DS-09 | Lien de conception, non preuve d’exécution |
| D08 | DS-09 | Lien de conception, non preuve d’exécution |
| D09 | DS-06, DS-08 | Lien de conception, non preuve d’exécution |
| D10 | DS-02, DS-08 | Lien de conception, non preuve d’exécution |
| D11 | DS-05, DS-07 | Lien de conception, non preuve d’exécution |
| D12 | DS-01 | Lien de conception, non preuve d’exécution |
| D13 | DS-10 | Lien de conception, non preuve d’exécution |
| D14 | Transversal | API Laravel imposée ; mécanisme concret réservé à O10 |
| D15 | DS-03, DS-04, DS-09 | Lien de conception, non preuve d’exécution |
| D16 | DS-09 | Lien de conception, non preuve d’exécution |
| D17 | DS-09, DS-10, DS-13, DS-14, DS-15 | Lien de conception, non preuve d’exécution |
| D18 | DS-10, DS-11 | Lien de conception, non preuve d’exécution |
| D19 | DS-05, DS-06, DS-07 | Lien de conception, non preuve d’exécution |
| D20 | DS-01, DS-02 | Lien de conception, non preuve d’exécution |
| D21 | DS-04, DS-05, DS-06 | Lien de conception, non preuve d’exécution |
| D22 | DS-04, DS-06, DS-09, DS-10, DS-15 | Lien de conception, non preuve d’exécution |
| D23 | DS-01, DS-02, DS-03, DS-05, DS-13, DS-15 | Lien de conception, non preuve d’exécution |
| D24 | DS-08, DS-12, DS-14 | Lien de conception, non preuve d’exécution |
| D25 | DS-01, DS-02 | Lien de conception, non preuve d’exécution |
| D26 | DS-03 | Lien de conception, non preuve d’exécution |
| D27 | DS-06, DS-09, DS-12 | Lien de conception, non preuve d’exécution |
| D28 | DS-05, DS-06, DS-07, DS-08, DS-12, DS-13, DS-14 | Lien de conception, non preuve d’exécution |
| D29 | DS-10, DS-11, DS-14, DS-15 | Lien de conception, non preuve d’exécution |
| D30 | DS-07, DS-08, DS-09, DS-15 | Lien de conception, non preuve d’exécution |
| D31 | DS-13, DS-14 | Lien de conception, non preuve d’exécution |
| D32 | DS-03, DS-08, DS-09 | Lien de conception, non preuve d’exécution |
| D33 | DS-02, DS-03, DS-06, DS-07, DS-08, DS-12 | Lien de conception, non preuve d’exécution |
| D34 | DS-04, DS-05, DS-06, DS-09 | Lien de conception, non preuve d’exécution |
| D35 | DS-06, DS-07, DS-08, DS-12 | Lien de conception, non preuve d’exécution |
| D36 | DS-02, DS-09, DS-10, DS-11, DS-12, DS-14, DS-15 | Lien de conception, non preuve d’exécution |
| D37 | DS-08, DS-09, DS-12, DS-14, DS-15 | Lien de conception, non preuve d’exécution |
| D38 | DS-04, DS-06, DS-07, DS-09 | Détails tarifaires reportés, pas de nouvelle règle |

## Consolidation v0.11 — D39–D45

| Décision | DS | RG | Tests |
|---|---|---|---|
| D39 | DS-01 | RG80 | T86 |
| D40 | DS-03, DS-05, DS-09 | RG81 | T87–88 |
| D41 | DS-04–06 | RG82 | T89–91 |
| D42 | DS-08 | RG83 | T92 |
| D43 | DS-09, DS-10, DS-14 | RG84 | T93–96 |
| D44 | DS-05, DS-07, DS-08 | RG85, RG86 | T97–99 |
| D45 | Toutes ; paramètres ouverts | RG87 | T100 |

Les 15 DS sont conservés ; TX02-A, TX16-F et TX16-R sont trois frontières supplémentaires proposées (activation, fin explicite, rectification). Les 22 frontières initiales restent référencées. Les sources concernées ont été modifiées ; les SVG historiques sont complétés par annotations, pas recompilés. Les nouveaux chemins complets sont dans les sources et les fiches DET. D44 durée configurable et relance automatique à spécifier. Aucun test exécuté. [DET v0.11](../state-diagrams/README.md).
