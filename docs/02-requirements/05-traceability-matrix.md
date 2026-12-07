# Matrice de traçabilité — v0.4

Sources : objectifs OBJ et décisions/règles du référentiel v0.3, actualisés par D07–D14. CT = contrainte académique. Les liens vers T indiquent des scénarios proposés ; un tiret signifie qu'un test spécifique reste à écrire. La couverture documentaire ne signifie pas couverture de tests exécutés.

## Exigences fonctionnelles

| EF | Objectifs | RG / CT | Décisions | CA | Tests proposés |
| --- | --- | --- | --- | --- | --- |
| EF-01 | OBJ01 | RG03 | D02,D05 | CA-01 | T09, T10 |
| EF-02 | OBJ01,OBJ06 | RG02,RG04 | D02,D05,D14 | CA-02 | À spécifier |
| EF-03 | OBJ03 | RG01,RG03 | D02 | CA-03 | À spécifier |
| EF-04 | OBJ01 | RG05 | D02 | CA-04 | À spécifier |
| EF-05 | OBJ01 | RG06 | D01 | CA-05 | À spécifier |
| EF-06 | OBJ01,OBJ02 | RG07,RG08 | D01 | CA-06 | T11 |
| EF-07 | OBJ03 | RG02,RG09 | D10 | CA-07 | T28 |
| EF-08 | OBJ03 | RG02,RG09 | D02 | CA-08 | À spécifier |
| EF-09 | OBJ02 | RG10 | D07 | CA-09 | À spécifier |
| EF-10 | OBJ04,OBJ09 | RG14,RG15,RG16,RG41 | D07 | CA-10 | T12 |
| EF-11 | OBJ04,OBJ07 | RG10,RG14,RG19 | D03 | CA-11 | À spécifier |
| EF-12 | OBJ07 | RG11,RG17 | D03,D05 | CA-12 | À spécifier |
| EF-13 | OBJ04,OBJ06 | RG11,RG18,RG19 | D09 | CA-13 | T07, T26 |
| EF-14 | OBJ02 | RG09,RG10,RG11,RG37 | D03,D09 | CA-14 | T01 |
| EF-15 | OBJ02 | RG34,RG35,RG36,RG46 | D02 | CA-15 | À spécifier |
| EF-16 | OBJ02,OBJ07 | RG12,RG46 | D08 | CA-16 | T08 |
| EF-17 | OBJ05 | RG20,RG26 | D04 | CA-17 | À spécifier |
| EF-18 | OBJ05 | RG21,RG22,RG23,RG24,RG42 | D04,D11 | CA-18 | T02, T13, T27 |
| EF-19 | OBJ03,OBJ05 | RG37,RG42 | D04,D11 | CA-19 | T27 |
| EF-20 | OBJ05 | RG25 | D04 | CA-20 | À spécifier |
| EF-21 | OBJ06 | RG27,RG28,RG29,RG30,RG31,RG45 | D06,D13 | CA-21 | T03, T04, T19 |
| EF-22 | OBJ06 | RG33 | D06,D13 | CA-22 | À spécifier |
| EF-23 | OBJ02,OBJ06 | RG12,RG13,RG32,RG38 | D06 | CA-23 | T05, T20 |
| EF-24 | OBJ07 | RG04,RG17,RG44 | D05 | CA-24 | T06 |
| EF-25 | OBJ08 | RG46,CT-17 | D08 | CA-25 | T18, T31 |
| EF-26 | OBJ09 | CT-08,CT-09,CT-18 | D02 | CA-26 | T14, T15 |
| EF-27 | OBJ02,OBJ05 | RG24,RG36,RG42 | D11 | CA-27 | À spécifier |
| EF-28 | OBJ07,OBJ09 | RG15,RG30 | D13 | CA-28 | À spécifier |
| EF-29 | OBJ07 | RG04 | D05 | CA-29 | À spécifier |
| EF-30 | OBJ08,OBJ09 | RG02 | D02 | CA-30 | À spécifier |
| EF-31 | OBJ01,OBJ07 | RG01,RG43,RG44 | D12 | CA-31 | T21, T22 |
| EF-32 | OBJ04,OBJ06 | RG15,RG39,RG41 | D07 | CA-32 | T23 |
| EF-33 | OBJ04,OBJ06 | RG40,RG41,RG47 | D08 | CA-33 | T24, T25 |
| EF-34 | OBJ04,OBJ06,OBJ09 | RG15,RG30,RG39,RG40,RG41,RG47 | D06,D07,D08 | CA-34 | T24 |
| EF-35 | OBJ02,OBJ06,OBJ07 | RG13,RG35,RG38,RG39,RG40,RG46,RG48 | D07,D08 | CA-35 | T31 |

## Exigences non fonctionnelles

| ENF | Sources | Vérification (voir catalogue ENF) | Tests proposés |
| --- | --- | --- | --- |
| ENF-01 | D05,D12,D14; RG01 | Hash sécurisé côté serveur ; aucun mot de passe en clair dans la base, les réponses ou logs. | À spécifier |
| ENF-02 | D02,D05,D14; RG02,RG04 | Requête directe hors rôle ou périmètre refusée ; aucune modification ni donnée interdite. | À spécifier |
| ENF-03 | D05,D12; RG04,RG44 | Tests avec deux comptes : aucun dossier, document ou paiement d'autrui accessible. | T06 |
| ENF-04 | D14; R05 | HTTPS en ligne ; aucun secret serveur dans le bundle ni dans Git. | À spécifier |
| ENF-05 | D14; RG16,RG22,RG30 | Payload invalide rejeté sans écriture partielle ; message exploitable. | À spécifier |
| ENF-06 | OBJ09; R07 | Objectif proposé : p95 < 2 s sur parcours principaux, avec environnement, réseau et jeu de données documentés. | À spécifier |
| ENF-07 | OBJ09; CT-18 | Jeu proposé de 1 000 dossiers : recherche et filtres corrects ; vérifier la stratégie de pagination sans filtrage incomplet. | À spécifier |
| ENF-08 | CT-16; R07 | Serveur arrêté : erreur explicite et nouvelle tentative possible, aucune confirmation fictive. | T16 |
| ENF-09 | OBJ01; D14 | Après F5 et redémarrage applicatif, les données persistées restent disponibles. | À spécifier |
| ENF-10 | OBJ07; CT-12 | Tests aux largeurs proposées 360, 768, 1440 px sans débordement global. | À spécifier |
| ENF-11 | CT-16 | Les quatre états sont déclenchables sur chaque écran chargeant des données. | T16 |
| ENF-12 | CT-04; RG11,RG22,RG30 | Au moins trois refus métier distincts démontrables avec message compréhensible. | À spécifier |
| ENF-13 | OBJ07 | Labels associés aux champs, focus visible et contrôles utilisables au clavier. | À spécifier |
| ENF-14 | OBJ07; CT-12 | Revue des formulaires, boutons, tableaux et statuts selon charte validée. | À spécifier |
| ENF-15 | RG06,RG07,RG14,RG27; D14 | Création d'un dossier, devis ou paiement lié à une entité inexistante refusée. | À spécifier |
| ENF-16 | D06,D11,D14; RG21,RG31 | Échec simulé en cours de transaction : aucune écriture partielle ni variation de stock orpheline. | T32 |
| ENF-17 | D06,D07,D08; RG30,RG41 | Cas à deux décimales exacts ; aucun flottant imprécis dans les comparaisons ; aucun double comptage du diagnostic. | À spécifier |
| ENF-18 | RG18,RG24,RG33,RG36,RG38,RG40 | Dates, auteurs, versions de devis, sorties, frais et paiements retrouvables. | À spécifier |
| ENF-19 | D14; R07 | Restaurer une sauvegarde sur environnement de test et vérifier les données. | À spécifier |
| ENF-20 | CT-05,CT-09 | Responsabilités des modules et slices identifiables en revue. | À spécifier |
| ENF-21 | CT-14 | Deux hooks personnalisés utilisés chacun deux fois au minimum. | À spécifier |
| ENF-22 | CT-15 | Au moins six tests passent ; couvrir les refus critiques en priorité. | À spécifier |
| ENF-23 | OBJ07 | Parcours principaux validés sur Chrome, Firefox et Edge (cible proposée). | À spécifier |
| ENF-24 | CT-22 | Installation et lancement réussis en suivant uniquement le README. | À spécifier |
| ENF-25 | D12,D14; RG43 | Tests : role=admin refusé ou ignoré au profit du rôle client ; tentatives répétées limitées selon seuil à définir. | T21 |
| ENF-26 | D06,D11,D14; RG21,RG22,RG31 | Deux demandes concurrentes sur une unité : une seule réussit ; double encaissement concurrent : un seul paiement valide. | T29, T30 |
| ENF-27 | D09; RG18,RG19 | Une version acceptée reste identique après création d'une nouvelle version ; accepter une version obsolète est refusé. | T26 |
| ENF-28 | D12; RG04,RG44 | Un compte non vérifié ne peut revendiquer ni lire les dossiers d'une fiche existante ; méthode de preuve à définir. | T22 |

## Traçabilité inverse : décisions

| Décision | Exigences fonctionnelles |
| --- | --- |
| D01 | EF-05, EF-06 |
| D02 | EF-01, EF-02, EF-03, EF-04, EF-08, EF-15, EF-26, EF-30 |
| D03 | EF-11, EF-12, EF-14 |
| D04 | EF-17, EF-18, EF-19, EF-20 |
| D05 | EF-01, EF-02, EF-12, EF-24, EF-29 |
| D06 | EF-21, EF-22, EF-23, EF-34 |
| D07 | EF-09, EF-10, EF-32, EF-34, EF-35 |
| D08 | EF-16, EF-25, EF-33, EF-34, EF-35 |
| D09 | EF-13, EF-14 |
| D10 | EF-07 |
| D11 | EF-18, EF-19, EF-27 |
| D12 | EF-31 |
| D13 | EF-21, EF-22, EF-28 |
| D14 | EF-02 |

## Traçabilité inverse : règles métier

| RG | Exigences fonctionnelles |
| --- | --- |
| RG01 | EF-03, EF-31 |
| RG02 | EF-02, EF-07, EF-08, EF-30 |
| RG03 | EF-01, EF-03 |
| RG04 | EF-02, EF-24, EF-29 |
| RG05 | EF-04 |
| RG06 | EF-05 |
| RG07 | EF-06 |
| RG08 | EF-06 |
| RG09 | EF-07, EF-08, EF-14 |
| RG10 | EF-09, EF-11, EF-14 |
| RG11 | EF-12, EF-13, EF-14 |
| RG12 | EF-16, EF-23 |
| RG13 | EF-23, EF-35 |
| RG14 | EF-10, EF-11 |
| RG15 | EF-10, EF-28, EF-32, EF-34 |
| RG16 | EF-10 |
| RG17 | EF-12, EF-24 |
| RG18 | EF-13 |
| RG19 | EF-11, EF-13 |
| RG20 | EF-17 |
| RG21 | EF-18 |
| RG22 | EF-18 |
| RG23 | EF-18 |
| RG24 | EF-18, EF-27 |
| RG25 | EF-20 |
| RG26 | EF-17 |
| RG27 | EF-21 |
| RG28 | EF-21 |
| RG29 | EF-21 |
| RG30 | EF-21, EF-28, EF-34 |
| RG31 | EF-21 |
| RG32 | EF-23 |
| RG33 | EF-22 |
| RG34 | EF-15 |
| RG35 | EF-15, EF-35 |
| RG36 | EF-15, EF-27 |
| RG37 | EF-14, EF-19 |
| RG38 | EF-23, EF-35 |
| RG39 | EF-32, EF-34, EF-35 |
| RG40 | EF-33, EF-34, EF-35 |
| RG41 | EF-10, EF-32, EF-33, EF-34 |
| RG42 | EF-18, EF-19, EF-27 |
| RG43 | EF-31 |
| RG44 | EF-24, EF-31 |
| RG45 | EF-21 |
| RG46 | EF-15, EF-16, EF-25, EF-35 |
| RG47 | EF-33, EF-34 |
| RG48 | EF-35 |

## Traçabilité inverse : objectifs

| Objectif | Exigences fonctionnelles |
| --- | --- |
| OBJ01 | EF-01, EF-02, EF-04, EF-05, EF-06, EF-31 |
| OBJ02 | EF-06, EF-09, EF-14, EF-15, EF-16, EF-23, EF-27, EF-35 |
| OBJ03 | EF-03, EF-07, EF-08, EF-19 |
| OBJ04 | EF-10, EF-11, EF-13, EF-32, EF-33, EF-34 |
| OBJ05 | EF-17, EF-18, EF-19, EF-20, EF-27 |
| OBJ06 | EF-02, EF-13, EF-21, EF-22, EF-23, EF-32, EF-33, EF-34, EF-35 |
| OBJ07 | EF-11, EF-12, EF-16, EF-24, EF-28, EF-29, EF-31, EF-35 |
| OBJ08 | EF-25, EF-30 |
| OBJ09 | EF-10, EF-26, EF-28, EF-30, EF-34 |

