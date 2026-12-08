# Registre backend et traçabilité — VALIDÉ v0.15
| ID | Décision validée | Source de décision | Couverture | Tests de référence |
| --- | --- | --- | --- | --- |
| BK-01 | Eloquent explicite, casts, PK interne / ULID public | BD01, BD04, BD09 | AS01–64, CI01–16 | T11,T74,T76,T77 |
| BK-02 | Actions ciblées, services calcul, workflows inter-modules | AG02–04 | CU01–42 | T32,T50,T90,T95 |
| BK-03 | Contrats publics pragmatiques, Eloquent lecture sans mutation croisée | AG03–04 | 9 modules | T50,T90 |
| BK-04 | DTO immuables explicites ; données serveur non assignables | D26,D41,D43 | CU11,15,29 | T61,T89,T94 |
| BK-05 | Policies par ressource et opération ; aucune super-permission G | D23,D24,D26,D39,D43 | EF02,CI16 | T58,T61,T86,T94 |
| BK-06 | Un propriétaire de transaction ; gardes recontrôlées | AG04,BD05–07,D28,D43 | TX01–22 + 3 compléments | T29,T32,T69,T90,T95 |
| BK-07 | Services de lecture autorisés, états/solde projetés, aucune mutation lecture | BD04,BD06,BD07 | CU08,25,32,34–38 | T47,T64 |
| BK-08 | Journal générique append-only synchrone et événements après commit | BD03,BD12,D32 | CU12,CI04 | T74,T70 |
| BK-09 | Scheduler/Database Queue : workflows réutilisés et jobs idempotents | D44,AT13 | CU21/22,TX11 | T97,T98 |
| BK-10 | Value Objects Money/UnitCost, exceptions métier, horloge UTC | BD08,BD09,D38 | CU13,24,28–31 | T43,T84,T100 |

La [matrice CU/EF/DS/TX/tests](02-catalogue-actions-workflows.md) couvre les 42 CU ; la [matrice AS/modèles](01-modeles-eloquent.md) couvre AS01–64 ; les [25 TX](03-frontieres-et-dependances.md) restent les frontières logiques. Les liens tests sont exemples de contribution, pas validation ni couverture d'exécution. Les CA ont les mêmes numéros que les EF. Identifiants et nombres D01–45, AT01–16, AG01–12, BD01–12, 87 RG, 46 EF, 34 ENF, 26 CT et T01–100 conservés ; RG79, EF/CA/ENF concernés et T84/T100 actualisés. D38-A–F validés (voir registre), tailles DECIMAL consolidées dans le MPD. D44, O10–O12, catalogue tests requis, accès lecture fins, preuve et audit, changement adresse/dernier G, délais abandon, rapprochement gestes physiques, formats API, pagination, isolation/verrous, idempotence/outbox, EXPLAIN, fournisseur et sauvegardes restent ouverts. Les décisions de détail non validées ne deviennent pas normatives par publication.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

## Vecteurs de validation D38 (compléments de T43/T45/T55/T84/T100, pas de nouvel ID T)

| Choix | Entrée | Attendu |
| --- | --- | --- |
| A | Valeur au-delà de DECIMAL(15,2) | Refus contrôlé |
| B | 3 postes de 0,335 | 1,02 MAD |
| C | Retour après physique nul à 110 | CUMP 110,000000 |
| C | Ajustement négatif physique < réservé | Refus |
| D | Diagnostic 100, réparation 500, remise 501 | Refus |
| E | 90 minutes × 120/h | 180 MAD |
| E | 4 sorties, 1 retour, 1 perte atelier | 2 imputables au maximum |
| E | 650 admissibles, dernier accepté 600, refusé 850 | Blocage |
| F | Rectification après paiement corrigé | Refus |

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](../api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.
