# Traçabilité UML — v0.11

46 EF couvertes documentairement ; EF-02/CA-02 transversal. 42 CU, aucun test exécuté. Les liens supplémentaires ne remplacent pas les critères de référence.

## EF vers CU

| EF | Domaine | CU / contrôle | CA |
| --- | --- | --- | --- |
| EF-01 | Authentification | CU-01 | CA-01 |
| EF-02 | Autorisation | Contrôle transversal des CU protégés | CA-02 |
| EF-03 | Comptes internes et activation clients | CU-04 | CA-03 |
| EF-04 | Clients | CU-05 | CA-04 |
| EF-05 | Appareils | CU-06 | CA-05 |
| EF-06 | Dossiers | CU-07, CU-08 | CA-06 |
| EF-07 | Affectation | CU-09 | CA-07 |
| EF-08 | Dossiers affectés | CU-08 | CA-08 |
| EF-09 | Diagnostic | CU-12 | CA-09 |
| EF-10 | Calcul du devis | CU-13 | CA-10 |
| EF-11 | Soumission | CU-14 | CA-11 |
| EF-12 | Décision client | CU-15, CU-16 | CA-12 |
| EF-13 | Versionnement | CU-17 | CA-13 |
| EF-14 | Démarrage | CU-26 | CA-14 |
| EF-15 | Statuts | CU-12, CU-14, CU-15, CU-16, CU-17, CU-26, CU-27, CU-33, CU-42 | CA-15 |
| EF-16 | Tests techniques | CU-27 | CA-16 |
| EF-17 | Références stock | CU-23 | CA-17 |
| EF-18 | Mouvements | CU-24 | CA-18 |
| EF-19 | Demande de pièces | CU-20, CU-21 | CA-19 |
| EF-20 | Alerte de stock | CU-25 | CA-20 |
| EF-21 | Paiement | CU-30 | CA-21 |
| EF-22 | Correction paiement | CU-31 | CA-22 |
| EF-23 | Restitution après succès | CU-33 | CA-23 |
| EF-24 | Espace client | CU-34 | CA-24 |
| EF-25 | Tableau de bord | CU-36 | CA-25 |
| EF-26 | Recherche et filtres | CU-37 | CA-26 |
| EF-27 | Historique | CU-38 | CA-27 |
| EF-28 | Documents | CU-35 | CA-28 |
| EF-29 | Notifications | CU-39 | CA-29 |
| EF-30 | Export | CU-40 | CA-30 |
| EF-31 | Inscription autonome | CU-02, CU-03 | CA-31 |
| EF-32 | Diagnostic payant | CU-11, CU-12, CU-13 | CA-32 |
| EF-33 | Frais d'échec | CU-28 | CA-33 |
| EF-34 | Finalisation / rectification montant dû | CU-29, CU-42 | CA-34 |
| EF-35 | Restitution sans réparation | CU-33, CU-42 | CA-35 |
| EF-36 | Tarifs du diagnostic | CU-10 | CA-36 |
| EF-37 | Accord diagnostic | CU-11 | CA-37 |
| EF-38 | Réservations | CU-15, CU-21 | CA-38 |
| EF-39 | Libération des réservations | CU-17, CU-22, CU-33, CU-42, CU-41 | CA-39 |
| EF-40 | Valorisation CUMP | CU-24 | CA-40 |
| EF-41 | Validité du devis | CU-14, CU-15, CU-18 | CA-41 |
| EF-42 | Remises | CU-19 | CA-42 |
| EF-43 | Suivi des corrections financières | CU-31, CU-32 | CA-43 |
| EF-44 | Abandon du dossier | CU-41 | CA-44 |
| EF-45 | Annulation dossier | CU-42 | CA-45 |
| EF-46 | Consommation présumée | CU-24, CU-26 | CA-46 |

## CU vers EF

| CU | EF associées |
| --- | --- |
| CU-01 | EF-01 |
| CU-02 | EF-31 |
| CU-03 | EF-31 |
| CU-04 | EF-03 |
| CU-05 | EF-04 |
| CU-06 | EF-05 |
| CU-07 | EF-06 |
| CU-08 | EF-06, EF-08 |
| CU-09 | EF-07 |
| CU-10 | EF-36 |
| CU-11 | EF-32, EF-37 |
| CU-12 | EF-09, EF-15, EF-32 |
| CU-13 | EF-10, EF-32 |
| CU-14 | EF-11, EF-15, EF-41 |
| CU-15 | EF-12, EF-15, EF-38, EF-41 |
| CU-16 | EF-12, EF-15 |
| CU-17 | EF-13, EF-15, EF-39 |
| CU-18 | EF-41 |
| CU-19 | EF-42 |
| CU-20 | EF-19 |
| CU-21 | EF-19, EF-38 |
| CU-22 | EF-39 |
| CU-23 | EF-17 |
| CU-24 | EF-18, EF-40, EF-46 |
| CU-25 | EF-20 |
| CU-26 | EF-14, EF-15, EF-46 |
| CU-27 | EF-15, EF-16 |
| CU-28 | EF-33 |
| CU-29 | EF-34 |
| CU-30 | EF-21 |
| CU-31 | EF-22, EF-43 |
| CU-32 | EF-43 |
| CU-33 | EF-15, EF-23, EF-35, EF-39 |
| CU-34 | EF-24 |
| CU-35 | EF-28 |
| CU-36 | EF-25 |
| CU-37 | EF-26 |
| CU-38 | EF-27 |
| CU-39 | EF-29 |
| CU-40 | EF-30 |
| CU-41 | EF-39, EF-44 |
| CU-42 | EF-15, EF-34, EF-35, EF-39, EF-45 |

## Diagrammes et exigences (cas principaux)

| Diagramme | CU principaux | EF liées |
| --- | --- | --- |
| DCU-01 | CU-01, CU-02, CU-03, CU-04 | EF-01, EF-03, EF-31 |
| DCU-02 | CU-05, CU-06, CU-07, CU-08, CU-09, CU-42 | EF-04, EF-05, EF-06, EF-07, EF-08, EF-15, EF-34, EF-35, EF-39, EF-45 |
| DCU-03 | CU-10, CU-11, CU-12 | EF-09, EF-15, EF-32, EF-36, EF-37 |
| DCU-04 | CU-13, CU-14, CU-15, CU-16, CU-17, CU-18, CU-19 | EF-10, EF-11, EF-12, EF-13, EF-15, EF-32, EF-38, EF-39, EF-41, EF-42 |
| DCU-05 | CU-20, CU-21, CU-22, CU-23, CU-24, CU-25 | EF-17, EF-18, EF-19, EF-20, EF-38, EF-39, EF-40, EF-46 |
| DCU-06 | CU-26, CU-27 | EF-14, EF-15, EF-16, EF-46 |
| DCU-07 | CU-28, CU-29, CU-30, CU-31, CU-32, CU-33 | EF-15, EF-21, EF-22, EF-23, EF-33, EF-34, EF-35, EF-39, EF-43 |
| DCU-08 | CU-34, CU-35, CU-36, CU-37, CU-38, CU-39, CU-40, CU-41 | EF-24, EF-25, EF-26, EF-27, EF-28, EF-29, EF-30, EF-39, EF-44 |

Les cas référencés entre diagrammes gardent leurs identifiants. D24–D31 sont intégrées ; aucune autorisation n'est conférée à un acteur par un include automatique. Voir [matrice métier](../02-requirements/05-traceability-matrix.md).


D32–D38 : catalogue CU-01–42 et EF-01–46 inchangés en identifiants ; affectation initiale unique, diagnostic/devis logiques uniques, interventions multiples même technicien, situation créée à finalisation, INTERROMPU, détails tarifaires ouverts. Voir [modèle de classes](class-diagrams/README.md).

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

## Traçabilité vers l'architecture v0.12

Voir [AT ↔ D/RG/EF/ENF/CT/tests et liens UML](../04-architecture/03-technology-traceability.md). AT-08 MySQL 8.4 LTS : aucune syntaxe d'index partiel PostgreSQL ne doit être reprise ; conception en 4.3. Les CU et modèles restent inchangés.

## Architecture globale v0.13

[AG-01–AG-12 ↔ D/AT/ENF/CT/tests et modèles](../04-architecture/09-architecture-traceability.md). Apache + PHP validé (AG-08), topologie adaptée ; référentiel métier et technologique inchangé. Liaisons de conception, aucune preuve de tests exécutés.

## Conception relationnelle v0.14

[BD-01–BD-12 ↔ décisions, CI/RG et tests](../04-architecture/database-design/07-database-traceability.md) ; 64 AS référencées, 31 tables dont journal technique générique, 17 énumérations préservées. D38 tailles DECIMAL ouvertes ; DATETIME(6) UTC validé. Aucun changement des exigences ou modèles métier, aucune preuve d'exécution.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](../04-architecture/backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](../04-architecture/api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../04-architecture/frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.
