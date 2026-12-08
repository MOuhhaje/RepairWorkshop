# Matrice de traçabilité des activités — v0.8

Base : [référentiel métier v0.9](../../02-requirements/00-decisions-regles-metier.md), [matrice UML EF ↔ CU](../04-traceability-matrix.md), [42 spécifications](../use-case-specifications/README.md), [plan de validation](../../02-requirements/06-test-plan.md). Commit source `7f95397eb0cd1b3eeb68bef3fb35bb60f95946b4`. Les RG et tests sont repris de la matrice de la phase 3.4 ; les EF sont dérivées des CU principaux et ne prouvent pas l'exécution de chaque scénario. Les renvois entre activités ne sont pas des cas entièrement représentés. EF-02/CA-02 et PC/EX transversaux s'appliquent aux actions protégées. Aucun test exécuté.

| DA | Processus | CU principaux et renvois | EF associées aux CU principaux | RG | Tests proposés |
| --- | --- | --- | --- | --- | --- |
| [DA-01](DA-01.svg) | Inscription et vérification du compte | CU-02, CU-03 (CU-01 en sortie) | EF-31 | RG01–04, RG43–44, RG57–58, RG65 | T21, T22, T46, T60 |
| [DA-02](DA-02.svg) | Réception et affectation | CU-05 à CU-09 ; renvoi DA-01 | EF-04, EF-05, EF-06, EF-07, EF-08 | RG05–09, RG36, RG58, RG65 | T11, T28, T47, T60 |
| [DA-03](DA-03.svg) | Accord numérique et diagnostic | CU-10 à CU-12 ; renvois CU-42, CU-29 | EF-09, EF-15, EF-32, EF-36, EF-37 | RG09–10, RG39, RG49, RG56, RG66 | T23, T33, T34, T61, T70 |
| [DA-04](DA-04.svg) | Création et décision sur un devis | CU-13 à CU-16, CU-18–19 ; renvoi CU-21 | EF-10, EF-11, EF-12, EF-15, EF-32, EF-38, EF-41, EF-42 | RG10–11, RG14–19, RG39, RG50, RG54–56, RG68 | T12, T27, T44, T45, T50, T56 |
| [DA-05](DA-05.svg) | Révision et nouvelle acceptation | CU-17 à CU-19, CU-14 à CU-16, CU-22 | EF-11, EF-12, EF-13, EF-15, EF-38, EF-39, EF-41, EF-42 | RG11, RG18–19, RG51, RG54–55, RG67–68 | T07, T26, T45, T49, T62 |
| [DA-06](DA-06.svg) | Réservation, mouvements, retours et pertes | CU-20 à CU-24 (CU-15 en déclencheur) | EF-17, EF-18, EF-19, EF-38, EF-39, EF-40, EF-46 | RG20–24, RG37, RG42, RG50–53, RG68, RG70–71 | T02, T13, T27, T29, T32, T41–43, T49–51, T53, T66–67, T71 |
| [DA-07](DA-07.svg) | Intervention et tests techniques | CU-26, CU-27 ; renvois CU-17, CU-24, CU-42 | EF-14, EF-15, EF-16, EF-46 | RG09–13, RG23, RG34–37, RG46, RG63, RG68, RG70 | T01, T08, T26, T31, T58, T59, T69 |
| [DA-08](DA-08.svg) | Calcul des frais et encaissement | CU-28 à CU-30, CU-35 ; renvoi CU-42 | EF-21, EF-28, EF-33, EF-34 | RG15–16, RG27–31, RG39–41, RG45–48, RG55–56, RG59, RG67 | T03–04, T12, T19, T23–25, T30, T35–38, T55, T62–63, T71–73 |
| [DA-09](DA-09.svg) | Correction, remboursement et dette | CU-31, CU-32 ; lien CU-30, CU-36 | EF-22, EF-43 | RG13, RG31, RG33, RG60–61, RG69 | T39, T40, T54, T64, T65 |
| [DA-10](DA-10.svg) | Annulation, abandon, restitution et clôture | CU-42, CU-41, CU-33, CU-22 ; renvoi CU-29–30 | EF-15, EF-23, EF-34, EF-35, EF-39, EF-44, EF-45 | RG12–13, RG32–36, RG38, RG46–48, RG51, RG59, RG63–64, RG69, RG72 | T05, T20, T31, T36–37, T52, T57–59, T65, T68–69, T72–73 |

## Liens inverses EF → DA

| EF | DA associés par CU principal |
| --- | --- |
| EF-01 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-02 | Transversal (actions protégées) |
| EF-03 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-04 | DA-02 |
| EF-05 | DA-02 |
| EF-06 | DA-02 |
| EF-07 | DA-02 |
| EF-08 | DA-02 |
| EF-09 | DA-03 |
| EF-10 | DA-04 |
| EF-11 | DA-04, DA-05 |
| EF-12 | DA-04, DA-05 |
| EF-13 | DA-05 |
| EF-14 | DA-07 |
| EF-15 | DA-03, DA-04, DA-05, DA-07, DA-10 |
| EF-16 | DA-07 |
| EF-17 | DA-06 |
| EF-18 | DA-06 |
| EF-19 | DA-06 |
| EF-20 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-21 | DA-08 |
| EF-22 | DA-09 |
| EF-23 | DA-10 |
| EF-24 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-25 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-26 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-27 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-28 | DA-08 |
| EF-29 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-30 | Spécification textuelle / diagramme de cas d'utilisation ; pas de DA principal dédié. |
| EF-31 | DA-01 |
| EF-32 | DA-03, DA-04 |
| EF-33 | DA-08 |
| EF-34 | DA-08, DA-10 |
| EF-35 | DA-10 |
| EF-36 | DA-03 |
| EF-37 | DA-03 |
| EF-38 | DA-04, DA-05, DA-06 |
| EF-39 | DA-05, DA-06, DA-10 |
| EF-40 | DA-06 |
| EF-41 | DA-04, DA-05 |
| EF-42 | DA-04, DA-05 |
| EF-43 | DA-09 |
| EF-44 | DA-10 |
| EF-45 | DA-10 |
| EF-46 | DA-06, DA-07 |

Les dix DA ciblent le parcours métier. Les fonctionnalités de consultation, administration, alertes, statistiques, notifications et export ne sont pas toutes détaillées en activité. Les CU de support présents dans les liens ne signifient pas couverture intégrale de leur CRUD. D14 relève de l'architecture technique, non d'une partition acteur.

## Consolidation v0.9 — D32 à D38

- DA-02 : D33 : affectation unique, aucun remplacement. D36 : aucune situation financière à l'ouverture.
- DA-03 : D32 : diagnostic logique unique, investigations tracées, tarif facturable une fois.
- DA-04 : D34 : devis logique unique, une décision terminale par version.
- DA-05 : D34/D35 : versions uniques dans le même devis, nouvelle intervention si nécessaire, même technicien.
- DA-06 : D35 : intervention planifiée avant sortie, aucun début implicite. D38 : précision/arrondis ouverts.
- DA-07 : D33/D35 : même technicien pour toutes interventions, planification avant sortie, début effectif distinct.
- DA-08 : D36 : création atomique unique à finalisation, zéro inclus, absence distincte de zéro. D37 : INTERROMPU. D38 : barèmes ouverts.
- DA-10 : D37 : préserver résultat établi, sinon NON_REALISE avant travaux ou INTERROMPU après début. D36 : situation créée exigée.

DA-01 et DA-09 restent inchangés. Les sources et aperçus des activités concernées ont été adaptés ; aucun rendu PlantUML exécuté. Le référentiel v0.9 prévaut sur les anciennes annotations. D38 reporte les détails tarifaires.

| Décision | RG | DA | Tests |
|---|---|---|---|
| D32 | RG73 | DA-03 | T74 |
| D33 | RG74 | DA-02, DA-07 | T75, T76, T85 |
| D34 | RG75 | DA-04, DA-05 | T77 |
| D35 | RG76 | DA-06, DA-07 | T78, T79 |
| D36 | RG77 | DA-08, DA-10 | T80, T81 |
| D37 | RG78 | DA-10 | T82, T83 |
| D38 | RG79 | DA-04, DA-06, DA-08 | T84 |

## Compléments v0.11

- DA-01 : D39 : vérification refusée si inactif ; activation/désactivation clients et internes par gérant seul ; réactivation conserve preuve si adresse inchangée.
- DA-03 : D40 : fin explicite avant travaux par gérant/réceptionniste, sans accord implicite ; diagnostic seulement réalisé facturable.
- DA-04 : D41 : contenu figé dès soumission, décision strictement avant échéance ; D40 : fin explicite bloque décision.
- DA-05 : D41 : création effective de nouvelle version, remplacement, suspension et libération non-sorti inutile atomiques ; D40 : arrêt après début via CU-42.
- DA-06 : D44 : durée configurable, relance automatique à détailler ; réserve valide avant sortie, aucun doublon ou réservation partielle.
- DA-07 : D42 : nouvelle intervention après terminaison, même technicien ; reprise suspendue sous gardes. D44 : tous tests requis et réserve valide.
- DA-08 : D43 : rectification gérant avant tout paiement historique et restitution/clôture ; journal ancien/nouveau, même situation, recontrôle concurrent.
- DA-10 : D40 : fin explicite avant travaux, distincte de CU-42 et restitution. D43 : recontrôler solde courant ; D44 : tous tests requis validés.
SVG historiques complétés par annotations, PlantUML actualisé ; les nouveaux chemins D40/D43 sont détaillés dans DET et les fiches. Aucun rendu PlantUML exécuté. Voir [états-transitions](../state-diagrams/README.md).
