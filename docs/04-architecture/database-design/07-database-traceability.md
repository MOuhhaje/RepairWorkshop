# Traçabilité des décisions BD — v0.14

Liaisons de contribution, aucune preuve de test exécuté.

| BD | Décisions métier | Invariants | RG principales | Tests existants |
| --- | --- | --- | --- | --- |
| BD-01 | D20,D25 | CI-01/02/16 | RG01,RG07,RG57 | T60,T86 |
| BD-02 | D19,D28,D43 | CI-07/08/11/12 | RG21,RG22,RG84 | T29,T32,T95 |
| BD-03 | D32,D45 | CI-04/16 | RG73,RG87 | T74,T100 |
| BD-04 | D37,D41,D42 | CI-03/06/09 | RG34,RG78,RG83 | T82,T89,T92 |
| BD-05 | D28,D33,D34,D41 | CI-02/05/06/07/09 | RG08,RG19,RG74,RG75,RG82 | T11,T76,T77,T90 |
| BD-06 | D06,D29,D43 | CI-11/12 | RG31,RG69,RG84 | T30,T54,T94,T95 |
| BD-07 | D11,D19,D28,D30,D44 | CI-07/08 | RG21,RG22,RG50,RG52,RG85 | T13,T29,T50,T51,T66,T67,T98 |
| BD-08 | D22,D38,D45 | CI-05/08/10/11 | RG53,RG56,RG79,RG87 | T43,T84,T100 |
| BD-09 | D21,D26,D41,D44 | CI-04/06/07 | RG54,RG66,RG82,RG85 | T70,T91,T97 |
| BD-10 | D21,D44 | CI-06/07 | RG54,RG85 | T44,T97,T98 |
| BD-11 | D45 | CI-01–16 | RG87 | T100 |
| BD-12 | D29,D32,D43,D45 | CI-01–16 | RG05,RG13,RG36,RG84,RG87 | T74,T93,T95,T100 |

[AS-01–64 et contraintes physiques](04-cles-index-contraintes.md) ; [CI-01–16 et tests](05-integrite-et-projections.md) ; [AT](../03-technology-traceability.md) ; [AG](../09-architecture-traceability.md). AT-08 et AG-04/10/12 structurent le modèle MySQL ; CT-02/03/04 et ENF-15/16/18/26/29/30/34 sont soutenues, preuves à produire. D32 journal technique générique : vérification de cible et payload en service (T74) ; aucune nouvelle association métier. Les 100 tests restent inchangés.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](../api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.
