# Matrice AG — v0.13

Contributions documentaires et tests existants, pas preuve de réalisation. Matrices métier et AT inchangées.
| AG | D | AT | ENF | CT | Tests | Diagrammes |
| --- | --- | --- | --- | --- | --- | --- |
| AG-01 | D28,D41,D43 | AT-01,AT-03,AT-08 | ENF-16,ENF-20,ENF-26 | CT-01,CT-02 | T32,T50,T90,T95 | DCMP-01,DPKG-01 |
| AG-02 | D45 | AT-01,AT-14 | ENF-05,ENF-20,ENF-22 | CT-04,CT-15 | T58,T94 | DPKG-01 |
| AG-03 | D01,D23,D32,D34,D36 | AT-01,AT-05 | ENF-03,ENF-20,ENF-21 | CT-02,CT-05,CT-19 | T74,T76,T81 | DCMP-01,DPKG-01 |
| AG-04 | D19,D28,D29,D41,D43,D44 | AT-01,AT-08,AT-13 | ENF-16,ENF-18,ENF-26,ENF-29,ENF-30 | CT-04 | T29,T32,T50,T51,T54,T69,T90,T95,T98 | DCMP-01,DPKG-01 |
| AG-05 | D14,D45 | AT-01,AT-03,AT-15 | ENF-20,ENF-24 | CT-21,CT-22,CT-23 | — | DPKG-01 |
| AG-06 | D05,D23 | AT-03,AT-04,AT-05,AT-06,AT-07,AT-11 | ENF-11,ENF-20,ENF-21 | CT-05,CT-06,CT-07,CT-08,CT-09,CT-10,CT-11,CT-12,CT-13,CT-14,CT-16,CT-17,CT-18 | T14,T16,T18 | DPKG-01 |
| AG-07 | D05,D14,D20 | AT-06,AT-11,AT-12,AT-16 | ENF-04,ENF-08,ENF-23,ENF-32 | CT-01,CT-11,CT-20,CT-25 | T06,T15,T16,T17,T46 | DCMP-01,DDEP-01,DDEP-02 |
| AG-08 | D14,D44,D45 | AT-01,AT-02,AT-09,AT-13,AT-15,AT-16 | ENF-04,ENF-20,ENF-24 | CT-01,CT-20,CT-22 | T17 | DDEP-01,DDEP-02 |
| AG-09 | D20,D23,D39 | AT-08,AT-12,AT-13,AT-15 | ENF-03,ENF-04,ENF-25 | CT-19,CT-20 | T09,T10,T47,T86 | DDEP-01,DDEP-02 |
| AG-10 | D29,D43,D44 | AT-08,AT-13,AT-15 | ENF-09,ENF-15,ENF-19,ENF-26 | CT-22 | T32,T95 | DDEP-01,DDEP-02 |
| AG-11 | D20,D44 | AT-10,AT-13,AT-16 | ENF-04,ENF-08,ENF-09,ENF-19,ENF-32 | CT-20,CT-22,CT-25 | T15,T17,T46,T97,T98 | DDEP-02 |
| AG-12 | D45 | AT-08,AT-14,AT-15 | ENF-19,ENF-22,ENF-24,ENF-26 | CT-15,CT-22,CT-26 | T29,T32,T90,T95,T98 | DDEP-01,DDEP-02 |

## Liens fonctionnels
| Domaines | EF principales | UML | Tests |
| --- | --- | --- | --- |
| Identity, Reception, Dossiers | EF-01,02,03,04,05,06,07,31 | DA-01/02, DS-01/02, DET-01/02 | T11,T60,T76,T86 |
| Diagnostic, Quotes | EF-09,10,11,12,13,32,37,41,42 | DA-03–05, DS-03–06, DET-03/04 | T61,T74,T89,T90,T91 |
| Stock, Interventions | EF-14,16,17,18,19,38,39,40,46 | DA-06/07, DS-07/08, DET-05/06 | T29,T50,T51,T92,T97,T98,T99 |
| Finance, Dossiers | EF-15,21,22,23,33,34,35,43,44,45 | DA-08–10, DS-09–14, DET-02/07/08 | T54,T58,T65,T87,T93,T94,T95 |
| Lecture et documents | EF-24,25,26,27,28 | DS-15, CU-34–38 | T14,T15,T16,T17 |

[Catalogue](06-module-catalog.md) : 42 CU, 30 classes, 17 énumérations répartis une fois. [Architecture](05-global-architecture.md) : workflows ↔ TX. [CT-01–26 ↔ AT](03-technology-traceability.md) maintenue ; CT-24 et autorisation individuelle restent O11. Aucun test exécuté.

## Conception relationnelle v0.14

[BD-01–BD-12 ↔ décisions, CI/RG et tests](database-design/07-database-traceability.md) ; 64 AS référencées, 31 tables dont journal technique générique, 17 énumérations préservées. D38 tailles DECIMAL ouvertes ; DATETIME(6) UTC validé. Aucun changement des exigences ou modèles métier, aucune preuve d'exécution.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.

## Sécurité et preuves v0.18
[SEC-01–12 ↔ CU/API/ENF/CT/T et SEC-T](security-design/09-traceability-matrix.md). Aucune modification des référentiels, 20 scénarios locaux candidats, aucune preuve d’exécution.

## Transactions v0.19
[TR-01–16/D44-A–F ↔ TX/API/RG/EF/T/CT](transaction-design/13-traceability-matrix.md). 25 TX conservées ; 27 TRT candidats ; aucun test. E94 et en-tête sur dix opérations seuls compléments API.

## Conception opérationnelle v0.20
[OP-01–20 ↔ AT/AG/ENF/CT et OPT](operational-design/18-traceability-matrix.md) et [recette CT-01–26](operational-design/16-academic-delivery.md). 28 OPT candidats ; 191 scénarios au total avec recouvrements. Aucun test applicatif exécuté. Les chiffres et reports des sections précédentes sont des instantanés ; référentiel actuel 94 opérations OpenAPI v0.19, 31 tables/256 colonnes, 25 TX, D38-A–F et D44-A–F validés ; modalités résiduelles ouvertes. Phase 4 clôturée au niveau documentaire seulement.
