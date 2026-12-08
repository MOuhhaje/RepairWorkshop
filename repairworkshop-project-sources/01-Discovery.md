# RepairWorkshop — 01-Discovery

Git commit: `d33fc6d9be4135cebc8e4e9c4604f85e2df85416`

Original source content, grouped for project import. Relative links in the original text refer to the original repository paths.

## Original file: `docs/01-discovery/01-contexte-objectifs.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/01-discovery/01-contexte-objectifs.md)

# Phase 1 — Contexte, problématique et objectifs

Version 0.3 — 7 décembre 2026. Atelier fictif : aucune enquête réelle ni mesure de référence ne sont disponibles.

## Identification

| Élément | Description |
|---|---|
| Sujet | Gestion d’un atelier de réparation d’appareils électroniques |
| Nom proposé | RepairFlow (nom non validé ; dépôt RepairWorkshop) |
| Type | Application web de gestion |
| Cible | Atelier de petite ou moyenne taille |
| Cadre | OFPPT M204 / C12, DDWFS, 2e année |
| Méthode proposée | Agile / Scrum, à adapter à l'organisation réelle |

## Contexte et AS-IS

L'atelier réceptionne des smartphones, ordinateurs, tablettes, imprimantes et autres appareils électroniques. Il identifie les clients et les pannes, diagnostique, établit les devis, répare, teste puis restitue les appareils. L'existant supposé repose sur des registres papier, des tableurs et des appels téléphoniques, avec échanges informels entre employés.

Flux actuel supposé : dépôt → enregistrement manuel → diagnostic → devis manuel → appel au client → acceptation ou refus → réparation et tests → calcul du coût final → paiement et restitution. En cas de refus, révision du devis ou annulation et retour de l'appareil.

| ID | Difficulté supposée | Conséquence possible | Priorité proposée |
|---|---|---|---|
| P01 | Informations dispersées | Perte et duplication | Haute |
| P02 | Absence de suivi centralisé | Statut des réparations difficile à connaître | Haute |
| P03 | Calcul manuel des coûts | Erreurs de devis et pertes financières | Haute |
| P04 | Stock mal suivi | Ruptures et retards | Haute |
| P05 | Coordination informelle | Charge de travail déséquilibrée | Moyenne |
| P06 | Historique peu fiable | Difficulté à consulter les interventions précédentes | Moyenne |
| P07 | Absence d'indicateurs | Décisions difficiles | Moyenne |
| P08 | Communication inefficace | Insatisfaction des clients | Moyenne |

Causes racines supposées : processus manuels, informations décentralisées et absence de workflows structurés. Problème central : gestion inefficace des opérations et informations de réparation. Effets : retards, erreurs financières, insatisfaction.

## Problématique

Comment centraliser et optimiser les activités d'un atelier de réparation d'appareils électroniques afin d'améliorer la traçabilité des interventions, la gestion des ressources, la maîtrise des coûts et la qualité du service client ?

## Vision

Concevoir une application web centralisant les clients, appareils, diagnostics, interventions, devis, pièces et paiements, depuis la réception jusqu'à la restitution, avec un espace client permettant de suivre ses réparations et de décider de l'acceptation de ses devis.

## Objectif général

Améliorer l'efficacité opérationnelle par la centralisation, la structuration et l'automatisation des processus de gestion.

| ID | Objectif spécifique |
|---|---|
| OBJ01 | Centraliser les informations métier. |
| OBJ02 | Assurer la traçabilité des réparations. |
| OBJ03 | Optimiser la coordination du personnel. |
| OBJ04 | Automatiser le calcul des devis. |
| OBJ05 | Maîtriser le stock de pièces de rechange. |
| OBJ06 | Sécuriser la gestion des paiements. |
| OBJ07 | Améliorer la communication avec les clients. |
| OBJ08 | Faciliter la prise de décision grâce aux statistiques. |
| OBJ09 | Réduire les erreurs et tâches manuelles. |

## Situation cible

| AS-IS | TO-BE |
|---|---|
| Données dispersées | Informations centralisées |
| Suivi manuel | Cycle de réparation structuré |
| Affectation informelle | Responsabilités traçables |
| Calcul manuel | Devis calculés |
| Stock manuel | Mouvements et quantités suivis |
| Historique difficile à consulter | Historique accessible |
| Rapports manuels | Indicateurs calculés |
| Accès non contrôlés | Authentification et permissions |

Les objectifs chiffrés nécessitent des données initiales ; aucun gain financier ou temporel réel n'est affirmé.



---

## Original file: `docs/01-discovery/02-acteurs-processus.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/01-discovery/02-acteurs-processus.md)

# Décisions métier, acteurs et processus

> **Instantané v0.3 :** les décisions D07–D23 et les règles en vigueur sont consolidées dans [le référentiel v0.5](../02-requirements/00-decisions-regles-metier.md). Les [arbitrages ouverts actuels](../02-requirements/07-mvp-scope.md) remplacent les anciennes questions résolues ci-dessous.

## Décisions validées

| ID | Choix |
|---|---|
| D01 | Tous les appareils électroniques. |
| D02 | Gérant, réceptionniste, technicien et gestionnaire de stock. |
| D03 | Acceptation du devis par le client obligatoire avant réparation. |
| D04 | Gestion du stock de pièces. |
| D05 | Espace client authentifié. |
| D06 | Paiement intégral en une seule fois ; aucun acompte ni paiement partiel. Cette décision remplace le choix antérieur. |

## Acteurs et responsabilités proposées

| Acteur | Responsabilités |
|---|---|
| Gérant | Administration, supervision, personnel, statistiques. |
| Réceptionniste | Clients, appareils, dossiers, devis, paiements et restitution. |
| Technicien | Diagnostics, demandes de pièces, interventions et tests. |
| Gestionnaire de stock | Pièces, approvisionnement, entrées, sorties et disponibilités. |
| Client | Consultation de ses données, suivi, acceptation/refus des devis et consultation du paiement. |
| Fournisseur | Partie prenante externe ; fournit des pièces. Aucun compte fournisseur prévu à ce stade. |

Le gérant est le décideur principal ; les trois autres employés sont des utilisateurs opérationnels. Le client est un bénéficiaire et un acteur authentifié. La classification pouvoir/intérêt précise reste hypothétique.

## Matrice de permissions proposée

| Opération | Gérant | Réception | Technicien | Stock | Client |
|---|:---:|:---:|:---:|:---:|:---:|
| Gérer les utilisateurs | ✓ | — | — | — | — |
| Gérer clients et appareils | ✓ | ✓ | — | — | — |
| Créer un dossier | ✓ | ✓ | — | — | — |
| Affecter un technicien | ✓ | ✓ | — | — | — |
| Diagnostiquer | — | — | ✓ | — | — |
| Établir un devis | ✓ | ✓ | — | — | — |
| Accepter/refuser son devis | — | — | — | — | ✓ |
| Réparer | — | — | ✓ | — | — |
| Demander des pièces | — | — | ✓ | — | — |
| Gérer pièces et mouvements | ✓ | — | — | ✓ | — |
| Valider les tests | — | — | ✓ | — | — |
| Enregistrer un paiement | ✓ | ✓ | — | — | — |
| Restituer un appareil | ✓ | ✓ | — | — | — |
| Consulter ses réparations | — | — | — | — | ✓ |
| Consulter les statistiques globales | ✓ | — | — | — | — |

Les lectures nécessaires à chaque rôle et le périmètre des dossiers affectés seront précisés en phase 2.

## Processus cible (TO-BE)

```mermaid
flowchart TD
 A[Réception et création du dossier] --> B[Affectation du technicien]
 B --> C[Diagnostic]
 C --> D[Établissement et soumission du devis]
 D --> E{Décision du client}
 E -->|Refus| F[Révision ou annulation]
 F -->|Révision| D
 E -->|Acceptation| G{Pièces disponibles ou non nécessaires ?}
 G -->|Non| H[Attente des pièces]
 H --> G
 G -->|Oui| I[Réparation]
 I --> J[Tests techniques]
 J -->|Échec| K[Reprise ou traitement de l'échec]
 K -->|Reprise| I
 J -->|Succès| L[Paiement intégral]
 L --> M{Paiement confirmé ?}
 M -->|Non| N[Attente du paiement]
 N --> L
 M -->|Oui| O[Restitution et clôture]
```

Scénario nominal : réceptionniste ouvre le dossier, gérant/réceptionniste affecte, technicien diagnostique, gérant/réceptionniste établit le devis, client accepte, gestionnaire de stock traite les pièces, technicien répare et teste, réceptionniste enregistre le paiement et restitue l'appareil. Le client suit son dossier dans son espace.

## Cycles de vie proposés

```mermaid
stateDiagram-v2
 [*] --> RECEIVED
 RECEIVED --> DIAGNOSING
 DIAGNOSING --> AWAITING_APPROVAL
 AWAITING_APPROVAL --> APPROVED
 AWAITING_APPROVAL --> REJECTED
 REJECTED --> AWAITING_APPROVAL: nouveau devis
 REJECTED --> CANCELLED
 APPROVED --> WAITING_PARTS
 WAITING_PARTS --> IN_PROGRESS
 APPROVED --> IN_PROGRESS
 IN_PROGRESS --> TESTING
 TESTING --> IN_PROGRESS: reprise
 TESTING --> FAILED
 TESTING --> REPAIRED
 REPAIRED --> DELIVERED: paiement intégral confirmé
 DELIVERED --> [*]
```

Les transitions d'annulation et de retour en attente d'acceptation après modification du devis restent à préciser. Les statuts FAILED et CANCELLED ne définissent pas à eux seuls les conditions de restitution.

- Devis : DRAFT → SUBMITTED → ACCEPTED ou REJECTED ; un devis accepté peut être REPLACED par une nouvelle version soumise à approbation.
- Paiement : UNPAID → PAID ; annulation tracée possible selon des conditions à préciser. Aucun statut PARTIALLY_PAID.
- Le statut de paiement est indépendant de celui de la réparation.

Voir [les règles de gestion](03-regles-gestion.md).



---

## Original file: `docs/01-discovery/03-regles-gestion.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/01-discovery/03-regles-gestion.md)

# Catalogue des règles de gestion

> **Instantané v0.3 :** les décisions D07–D23 et les règles en vigueur sont consolidées dans [le référentiel v0.5](../02-requirements/00-decisions-regles-metier.md). Les [arbitrages ouverts actuels](../02-requirements/07-mvp-scope.md) remplacent les anciennes questions résolues ci-dessous.

Version 0.3 — 38 règles. Les décisions D01–D06 sont validées ; les modalités complémentaires sont proposées et non encore validées individuellement.

## Utilisateurs et clients

| ID | Règle |
|---|---|
| RG01 | Chaque utilisateur possède une adresse e-mail unique. |
| RG02 | Chaque utilisateur ne peut effectuer que les opérations autorisées par son rôle. |
| RG03 | Un utilisateur désactivé ne peut pas se connecter. |
| RG04 | Un client ne peut accéder qu'à ses propres données. |
| RG05 | Un client possédant un historique de réparation ne peut pas être supprimé définitivement. |

## Appareils et réparations

| ID | Règle |
|---|---|
| RG06 | Chaque appareil appartient à un client. |
| RG07 | Chaque dossier concerne un seul appareil. |
| RG08 | Un appareil peut avoir plusieurs réparations successives, mais un seul dossier actif à la fois. |
| RG09 | Une réparation nécessite l'affectation d'un technicien. |
| RG10 | Un diagnostic doit être réalisé avant la soumission du devis. |
| RG11 | Une réparation ne peut commencer sans devis accepté par le client. |
| RG12 | Une réparation ne peut être déclarée réussie sans validation des tests techniques. |
| RG13 | Un dossier clôturé ne peut plus être modifié directement. |

## Devis

| ID | Règle |
|---|---|
| RG14 | Chaque devis est associé à un dossier de réparation. |
| RG15 | Le montant du devis est calculé à partir des pièces et de la main-d'œuvre. |
| RG16 | Les prix sont positifs ou nuls ; les quantités sont des entiers strictement positifs. |
| RG17 | Seul le client concerné peut accepter ou refuser son devis. |
| RG18 | Toute modification d'un devis accepté nécessite une nouvelle version et une nouvelle acceptation. |
| RG19 | Un dossier ne possède qu'un seul devis en vigueur à la fois. |

Calcul simplifié : total = main-d'œuvre + somme (quantité × prix unitaire). Exemple : 150 + (1 × 350) + (2 × 50) = 600 DH. Taxes et remises non définies.

## Stock

| ID | Règle |
|---|---|
| RG20 | Chaque pièce possède une référence unique. |
| RG21 | Le stock disponible ne peut jamais être négatif. |
| RG22 | Une sortie ne peut pas dépasser la quantité disponible. |
| RG23 | Toute consommation de pièce pour une réparation est associée à une intervention. |
| RG24 | Chaque mouvement conserve sa date, sa quantité et son responsable. |
| RG25 | Une alerte est déclenchée lorsque le stock atteint ou descend sous le seuil minimal. |
| RG26 | Une pièce ayant un historique de mouvements ne peut pas être supprimée définitivement. |

## Paiements — D06 en vigueur

| ID | Règle |
|---|---|
| RG27 | Chaque paiement est associé à un dossier de réparation. |
| RG28 | Le montant d'un paiement est strictement positif. |
| RG29 | Les acomptes et paiements partiels sont interdits. |
| RG30 | Le paiement correspond exactement au montant total à régler. |
| RG31 | Un dossier payant ne peut posséder qu'un seul paiement valide. |
| RG32 | Un appareil réparé ne peut être restitué qu'après validation technique et paiement intégral. |
| RG33 | L'annulation d'un paiement conserve une trace de l'opération. |

Exemple : pour 850 DH dus, 500 DH et 900 DH sont refusés ; 850 DH est accepté si aucun paiement valide n'existe déjà. Cas d'un total nul, remboursement et diagnostic payant à préciser.

## Cycle de vie et clôture

| ID | Règle |
|---|---|
| RG34 | Tout changement de statut respecte les transitions autorisées. |
| RG35 | Une réparation annulée ne peut pas être poursuivie directement. |
| RG36 | Tout changement de statut est traçable. |
| RG37 | Une réparation nécessitant des pièces indisponibles passe en attente de pièces. |
| RG38 | La restitution est enregistrée avec sa date et son responsable. |

## Règles critiques à démontrer

RG11 (devis accepté), RG22 (stock disponible), RG30 (paiement exact), RG32 (restitution) et RG04 (confidentialité). Les contrôles doivent être appliqués côté serveur lorsque l'API le permet ; une route React protégée ne suffit pas à protéger les données. Voir [les scénarios](05-validation-risques.md).



---

## Original file: `docs/01-discovery/04-perimetre-exigences.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/01-discovery/04-perimetre-exigences.md)

# Périmètre et exigences préliminaires

> **Instantané v0.3 :** les décisions D07–D23 et les règles en vigueur sont consolidées dans [le référentiel v0.5](../02-requirements/00-decisions-regles-metier.md). Les [arbitrages ouverts actuels](../02-requirements/07-mvp-scope.md) remplacent les anciennes questions résolues ci-dessous.

Le catalogue ci-dessous est un inventaire de découverte, pas la spécification EF/ENF finale de phase 2.

## Modules et besoins fonctionnels préliminaires

| Module | Besoin |
|---|---|
| Authentification | Connexion, déconnexion et contrôle d'accès. |
| Utilisateurs | Gestion des quatre rôles internes et du rôle client, activation/désactivation. |
| Clients | Enregistrement, consultation et mise à jour des clients. |
| Appareils | Identification des appareils électroniques et association au propriétaire. |
| Réparations | Création de dossiers, affectation, suivi et clôture. |
| Diagnostics | Enregistrement des constats et besoins techniques. |
| Devis | Calcul, soumission, acceptation/refus et révision. |
| Interventions | Suivi du travail, consommation de pièces et tests. |
| Stock | Gestion des références, entrées, sorties et seuils. |
| Paiements | Enregistrement d'un paiement intégral unique et consultation. |
| Espace client | Suivi de ses dossiers, devis et paiements, décision sur ses devis. |
| Tableau de bord | Indicateurs calculés ; recherche et filtres sur les listes pertinentes. |

## MoSCoW proposé

| Priorité | Périmètre |
|---|---|
| Must | Authentification, rôles, clients, appareils, dossiers, diagnostics, devis, approbation, interventions, stock, espace client, paiement intégral, tableau de bord, recherche et filtres obligatoires. |
| Should | Interface d'historique des statuts et des mouvements, impression des devis/reçus, alertes de stock faible. |
| Could | Notifications e-mail, export Excel, QR codes et statistiques avancées. |
| Won't | Acomptes/paiements partiels (D06), paiement bancaire en ligne (proposé), application mobile native, comptabilité générale, salaires, multi-ateliers et IA de diagnostic. |

La traçabilité des mouvements et statuts (RG24, RG36) reste une règle proposée même si les écrans d'historique sont différés. L'alerte RG25 est à arbitrer selon le MVP. Le périmètre est ambitieux ; prioriser un parcours de réparation complet avant les enrichissements.

## Contraintes obligatoires du cahier des charges

Source : MINI-PROJET-Cahier-des-charges.pdf, pages 1–4, sections 2 à 6.

### Fonctionnel

- Au moins 4 entités reliées.
- CRUD complet sur au moins 2 entités.
- Au moins 3 règles métier pouvant refuser une opération avec message clair.
- Tableau de bord avec au moins 4 indicateurs chiffrés calculés.
- Recherche et 2 filtres combinables, présents dans l'URL.
- Authentification avec au moins 2 rôles aux droits différents (5 rôles prévus par D02 et D05).

### Technique

- Back-end MockAPI ou API Laravel : choix à faire.
- Redux Toolkit : configureStore, createSlice par domaine, createAsyncThunk (pending, fulfilled, rejected), Provider, useSelector, useDispatch ; sélecteurs hors composants, au moins un createSelector ; listes filtrées calculées par sélecteur et non stockées.
- React Router v6 : au moins 6 routes dont paramétrée (useParams), protégée, imbriquée (Outlet) et 404 (path="*").
- Bootstrap ou react-bootstrap, au moins une animation et assets importés depuis src/assets.
- Au moins 2 hooks personnalisés, chacun utilisé au moins 2 fois.
- Au moins 6 tests réussis.
- États chargement, erreur, vide et rempli pour chaque écran chargeant des données.

### Qualité et sécurité préliminaires

Confidentialité des données clients, vérification des permissions, intégrité des stocks, cohérence des statuts et des calculs monétaires, traçabilité, messages d'erreur clairs et gestion des indisponibilités serveur. Les critères mesurables seront définis en phase 2.

### Livraison et évaluation

- Application déployée en ligne ; F5 fonctionnel sur route interne.
- Au moins 20 commits lisibles répartis sur toute la période.
- Document de conception de 3 à 6 pages : problème/utilisateurs, 3 règles, hors périmètre, schéma des données, état global JS commenté, tableau Redux/local/calculé, actions/sélecteurs, routes, maquettes/composants, répartition du travail.
- Séance d'avancement : document, un CRUD fonctionnel, connexion serveur, Redux DevTools et commits réguliers des deux membres.
- Livraison : code, URL, README complet, bilan chiffré et réflexion sur ce qui serait fait autrement.
- Soutenance 15 min maximum : 2 min problème/utilisateurs, 6 min démonstration Redux DevTools, 2 min bilan, 5 min questions.
- Démonstration : deux rôles, CRUD, refus métier, recherche et filtres combinés, URL copiée, indicateur vérifié à la main, serveur arrêté, F5 en ligne, time travel Redux.
- Travail en binôme (trinôme sur dérogation) ; travail individuel souhaité non confirmé par le formateur.

Les exigences techniques ci-dessus proviennent du sujet ; elles ne constituent pas des fonctionnalités déjà réalisées.



---

## Original file: `docs/01-discovery/05-validation-risques.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/01-discovery/05-validation-risques.md)

# Indicateurs, risques et validation

> **Instantané v0.3 :** les décisions D07–D23 et les règles en vigueur sont consolidées dans [le référentiel v0.5](../02-requirements/00-decisions-regles-metier.md). Les [arbitrages ouverts actuels](../02-requirements/07-mvp-scope.md) remplacent les anciennes questions résolues ci-dessous.

## Indicateurs proposés

| ID | Indicateur | Calcul |
|---|---|---|
| KPI01 | Réparations actives | Nombre de dossiers en cours non clôturés ni annulés. |
| KPI02 | Réparations réussies | Nombre de dossiers réparés ou restitués avec succès. |
| KPI03 | Encaissements | Somme des paiements valides. |
| KPI04 | Montant à encaisser | Somme des montants dus des dossiers facturables non payés. |
| KPI05 | Durée moyenne de réparation | Moyenne réception → validation technique. |
| KPI06 | Taux d'acceptation des devis | Acceptés / devis ayant reçu une réponse × 100. |
| KPI07 | Stock faible | Nombre de références au seuil minimal ou en dessous. |
| KPI08 | Charge des techniciens | Nombre de dossiers actifs affectés par technicien. |

Périodes de calcul, gestion des dénominateurs nuls et dossiers échoués à préciser. Aucun chiffre réel n'est disponible.

## Scénarios de validation proposés

| Test | Règle | Étant donné / Lorsque | Alors / Message attendu |
|---|---|---|---|
| T01 | RG11 | Devis non accepté ; le technicien tente de commencer. | Refus : « Le devis doit être accepté par le client. » |
| T02 | RG22 | 3 pièces disponibles ; demande de sortie de 5. | Refus, stock inchangé : « Stock insuffisant : 3 unités disponibles. » |
| T03 | RG30 | Total dû 850 DH ; paiement de 500 DH. | Refus : « Les paiements partiels ne sont pas autorisés. » |
| T04 | RG31 | Dossier déjà payé ; nouveau paiement. | Refus : « Un paiement valide existe déjà. » |
| T05 | RG32 | Appareil réparé non payé ; demande de restitution. | Refus : « Le paiement intégral est requis. » |
| T06 | RG04 | Client A tente de consulter le dossier du client B. | Refus : « Vous n'êtes pas autorisé à consulter ce dossier. » |
| T07 | RG18 | Modification directe d'un devis accepté. | Refus : « Une nouvelle version du devis est nécessaire. » |
| T08 | RG12 | Tests non validés ; passage au statut réparé. | Refus : « Les tests techniques doivent être validés. » |

Ces scénarios sont des critères à implémenter ; aucun test n'a été exécuté.

## Registre des risques

| ID | Risque | Probabilité | Impact | Prévention |
|---|---|---|---|---|
| R01 | Périmètre trop ambitieux | Élevée | Fort | MVP complet en priorité. |
| R02 | Incohérence des statuts | Moyenne | Fort | Transitions explicites, tests. |
| R03 | Incohérence du stock | Moyenne | Fort | Contrôles des quantités et mouvements. |
| R04 | Erreurs financières | Moyenne | Fort | Calcul centralisé, montant exact et unicité. |
| R05 | Accès non autorisé | Moyenne | Fort | Contrôle serveur, tests par rôle. |
| R06 | Conflits Git | Moyenne | Moyen | Branches dédiées, répartition et relecture. |
| R07 | Déploiement difficile | Moyenne | Fort | Première version en ligne tôt. |
| R08 | Retard | Élevée | Fort | Priorisation et suivi des tâches. |

Les niveaux de risque sont des estimations, non des mesures.

## Décisions et points ouverts

- Les six décisions D01–D06 sont validées ; le paiement intégral remplace définitivement le paiement partiel.
- Nom RepairFlow, matrice détaillée, priorités et règles complémentaires : propositions à valider.
- À préciser : facturation d'un diagnostic, réparation gratuite, annulation, remboursement, restitution d'appareils non réparés, traitement des pièces consommées après échec, modification du montant après acceptation ou paiement, fiscalité et remises.
- À arbitrer : choix de l'API, niveau de sécurité réellement réalisable, modalités de gestion du stock, droits de lecture par acteur, planification et autorisation de travail individuel.
- Atelier fictif : aucune observation terrain, durée moyenne, coût ou baseline vérifiés.
- Documents Word et Markdown v0.2 conservés ; la phase de découverte est désormais documentée dans ce dossier, mais le document de conception académique final reste à rédiger/synchroniser.

## Bilan et suite

Phase 1 documentée : 6 décisions, 5 acteurs applicatifs, 38 règles, 12 modules, 8 KPI, 8 risques et 8 scénarios proposés.

Étapes suivantes : phase 2 EF/ENF et traçabilité ; conception UML ; architecture et état Redux ; maquettes ; WBS/Gantt/PERT et planification ; développement ; tests ; déploiement ; document final et soutenance. Aucun de ces travaux n'est déclaré terminé.

