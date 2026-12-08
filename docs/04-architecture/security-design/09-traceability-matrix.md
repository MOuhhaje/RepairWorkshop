# Traçabilité sécurité — v0.18

Matrice de contribution documentaire, pas preuve de conformité. Les liens T officiels sont repris sans renumérotation ; SEC-T locaux renvoient à [08](08-security-tests.md).

| SEC | Référentiel | CU / API / périmètre | ENF | Tests existants | SEC-T / diagramme |
|---|---|---|---|---|---|
| 01 | AT-12, AG-07 | CU01 / E01–04 | 01,04,09 | T09,T10 | 01–03 / DSEC-02 |
| 02 | D39, FE-03/05/07 | CU01/04 / E02–04,E12 | 02,04 | T10,T86,FET-05 | 02–04 / DSEC-02 |
| 03 | AT-12, FE-08 | CU01/02/04 / E02,E05,E09 | 01 | FET-05/06 | 05 / DSEC-03 |
| 04 | API-06, FE-07 | CU01–03 / E01–07 | 04,05 | FET-06/07 | 06 / DSEC-03 |
| 05 | D25,D39, EF-31 | CU02/03 / E05–07 | 28,32 | T22,T46,T60,T86 | 07–09,19 / DSEC-03 |
| 06 | EF-31, API-05 | Login, inscription, vérification et API | 25 | T21 | 10 / DSEC-01 |
| 07 | D39,RG80,EF-03 | CU04 / E12 | 02,18,28 | T47,T86 | 03,04,11 / DSEC-02 |
| 08 | D23–45,BK,API-08 | Tous CU, E01–93 selon scope | 02,05,26 | T06,T28,T61 | 12–15 / DSEC-01 |
| 09 | API-08,FE-O03/04/07/08 | CU08/34/35/38 / projections et docs | 03 | T06,T48 | 12,13 / DSEC-01 |
| 10 | AT-12,AG-07,FE-07 | Transport, erreurs et toutes entrées/sorties | 01,04,05,25 | FET-05/06 | 05,06,18,19 / DSEC-01 |
| 11 | D26,D38,D43,BD-09 | CU11/15/16/28–33 / E30,E39,E68,E70 et opérations associées | 16,17,18,27,30,31,33 | T23,T61,T70,T84,T93–96 | 14,15,17 / DSEC-04 |
| 12 | BD-03,D32,D39,BD-12 | CU04/12, historiques, audit transversal | 18,19,30 | T74,T86,T100 | 16,20 / DSEC-04 |

## CT et invariants
CT-01 (Laravel autorité), CT-04 (refus explicite), CT-11 (guards SPA), CT-19 (rôles), CT-20 (HTTPS et deep links), CT-15 (tests à exécuter) : contribution seulement. CT-09, FE-O02–12, CT-03 preuve de CRUD, O11/O12 inchangés.
- API : 93 opérations, 74 chemins, OpenAPI v0.17 inchangé. E93 FE-11 conservé. Aucune route reset, MFA, changement e-mail, upload, lecture générique journal ni droit supplémentaire.
- BD : 31 tables métier/support, 256 colonnes, 19 tables avec ULID public préservés. Structures infrastructure sessions et jetons à spécifier ; aucune migration.
- D38/D43 : taux/temps/preuves résiduels ouverts ; plafond et rectification préservés.
- 4.8 : frontières TX, sérialisation des gardes, outbox, idempotence, D44 et rapprochement physique ; aucune solution implicitement validée.
