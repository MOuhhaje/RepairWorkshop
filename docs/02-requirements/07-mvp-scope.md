# MVP, KPI et arbitrages — v0.11

## Priorités

41 Must, 3 Should, 2 Could. Les priorités sont des propositions d'organisation ; MVP ambitieux, parcours complet avant enrichissements.

- Must : cinq rôles, inscription client vérifiée, réception avec compte vérifié, accord diagnostic numérique, devis avec durée et remises, approbation, réservation/sortie effective/CUMP, interventions, annulation contrôlée, consommation présumée, frais d'échec plafonnés, paiement intégral en espèces, corrections financières gérant, restitution, devis/reçus, KPI, recherche et filtres.
- Should : alertes stock, consultation des historiques, traitement du dossier abandonné (aucune disposition automatique même si interface différée).
- Could : notifications métier et export Excel ; vérification e-mail obligatoire indépendante des notifications facultatives.
- Won't : paiement partiel, acompte, carte/virement/paiement en ligne, rattachement d'anciens dossiers, multi-rôles, calcul automatique TVA, comptabilité générale, paie, multi-ateliers, app native, IA de diagnostic.

## KPI proposés

| ID | Indicateur | Définition de travail |
|---|---|---|
| KPI01 | Dossiers actifs | Dossiers ouverts non clôturés, attente règlement/restitution incluse. |
| KPI02 | Réparations réussies | Résultat technique succès, restitué ou non ; échecs, interruptions et non réalisés exclus. |
| KPI03 | Encaissements nets | Encaissements réels moins remboursements réels ; annulations d'erreurs exclues sans double déduction. |
| KPI04 | Montant à encaisser | Somme des dettes finales exigibles non soldées ; diagnostic seul et frais d'échec inclus. |
| KPI05 | Durée moyenne | Réception → validation technique réussie. |
| KPI06 | Taux d'acceptation | Versions acceptées / versions ayant reçu une réponse × 100 ; zéro réponse : non applicable. |
| KPI07 | Stock faible | Références au seuil minimal ou moins, sur disponible (convention proposée). |
| KPI08 | Charge techniciens | Dossiers affectés nécessitant du travail technique. |

KPI01–04 prioritaires. Périodes, fuseau et population exacte : O12.

## Arbitrages

O01–O09 validés sous D15–D23 ; UML-O01–O08 validés sous D24–D31 ; CL-O01–O07 arbitrés sous D32–D38 (D38 = report historique, résolu pour D38-A–F en v0.15). Voir [décisions](00-decisions-regles-metier.md) et [politiques](08-business-policies.md).

| ID | Reste à traiter | Phase |
|---|---|---|
| O10 | Partiellement résolu : branches, MySQL 8.4 LTS, Sanctum SPA, domaine commun et outils validés sous AT-01–AT-16 ; architecture globale AG-01–AG-12 validée en v0.13 ; modèle relationnel BD-01–BD-12 validé en v0.14 ; API-01–API-12 validées en v0.16 ; hébergeur, configurations Apache/PHP/Compose, FE-01–12 validées en v0.17 ; conformité CT-09, autres écarts frontend et mécanismes transactionnels ouverts. | Architecture |
| O11 | Taille MVP, répartition, planning et autorisation de travail individuel par formateur. | Planification |
| O12 | Seuils performance, conservation des données, périodes KPI et environnement de test. | Architecture/qualité |

### Précisions résiduelles (ne rouvrent pas D01–D45)

- Taux chiffrés, unités commerciales, preuves de temps, frais avant début et pertes non atelier ; D38-E/D fixent calcul net et remise hors diagnostic ; D27 fixe plafond.
- CUMP/arrondis validés D38-A–C ; durée configurable de réservation, expiration/renouvellement et relance automatique D44 (modalités ouvertes), modalités de retour réel et motif de perte ; D28 et D30 sont fixées.
- Motifs/justificatifs précis des corrections et abandon de dette, preuve remise espèces, audit ; D29 impose décision explicite sans réouverture technique.
- Instant serveur/fuseau, durée du lien e-mail, format/version de preuve numérique, accès documentaire détaillé, traitement d'un abandon sans restitution ; aucun acte de disposition automatique.
- Conformité fiscale et droit de rétention non établis : politique de simulation académique, pas validation juridique.

## Risques

Conserver R01–R08. Risques spécifiques : surréservation, coûts historiques erronés, contestation des frais, double remboursement et récupération d'anciennes données. Mitigations : transactions, invariants, coûts figés, accords et justificatifs, droits par ressource et tests concurrents.

## Statut

Référentiel métier v0.11 ; UML documenté et publié (séquences et états-transitions inclus) ; choix technologiques v0.12, architecture globale v0.13 et modèle relationnel v0.14 et architecture backend v0.15 et API REST v0.16 validés, architecture frontend v0.17, sécurité v0.18, transactions v0.19 et conception opérationnelle v0.20 validées. Aucun test applicatif exécuté, aucune fonctionnalité de production implémentée. Prototype UX/UI v0.6 distinct. Word/Markdown v0.2 historiques.


## Compléments D39–D45 (normatifs)

- **D39** : ET-O01 — Gérant seul pour activation/désactivation des comptes internes et clients ; conserver historique et vérification si adresse inchangée.
- **D40** : ET-O02 — Gérant ou réceptionniste constate explicitement la fin sans réparation avant début effectif ; après début, arrêt définitif via CU-42 et D24.
- **D41** : ET-O03 — Remplacement atomique dès création effective de nouvelle version en vigueur ; contenu commercial figé dès soumission.
- **D42** : ET-O04 — Intervention terminée ou arrêtée non réouvrable ; nouvelle intervention pour reprise admissible après terminaison ; même intervention après suspension admissible, même technicien.
- **D43** : ET-O05 — Gérant seul rectifie montant finalisé avec motif et preuves, avant tout paiement historique et avant restitution/clôture ; situation unique et historique des rectifications conservés.
- **D44** : ET-O06 — Durée de réservation configurable et relance automatique à détailler en phase 4 ; tests requis validés avant succès.
- **D45** : ET-O07 — Reporter les choix techniques en phase 4 et maintenir explicitement ouverts les détails métier/opérationnels non résolus.

D44-A–F (v0.19) : 48 h par défaut configurable, échéance UTC depuis création effective du lot, expiration/libération, nouveau lot, relance chaque minute et reprise explicite ; catalogue tests requis et modalités résiduelles ouvertes. Aucune perte d'accord ni double sortie, réservation complète seulement. D43 ne remplace pas CorrectionPaiement ; preuve historique distincte. D40 est une étape de fin explicite dans le parcours de CU-29, distincte de CU-42 et CU-33. D45 conserve D38, O10–O12, catalogue des tests par catégorie, délais d'abandon, droits de lecture détaillés, protection dernier gérant, changement d'adresse et rapprochement physique ouverts.

## Architecture v0.12

[Registre AT-01–AT-16](../04-architecture/01-technology-decisions.md) · [Arbitrages ouverts](../04-architecture/04-open-architecture-decisions.md). Aucun périmètre métier modifié.

[Architecture globale v0.13](../04-architecture/05-global-architecture.md) · [Arbitrages ouverts](../04-architecture/04-open-architecture-decisions.md). Périmètre métier inchangé.

[Conception MySQL v0.14](../04-architecture/database-design/README.md). Aucun périmètre métier modifié ; D38-A–F validés, modalités résiduelles et D44 ouvertes.

[Architecture backend v0.15](../04-architecture/backend-design/README.md).

[Conception API REST v0.17](../04-architecture/api-design/README.md). Périmètre et priorités métier inchangés.

[Conception frontend v0.17](../04-architecture/frontend-design/README.md). Périmètre et priorités inchangés ; seul complément API-E93.


[Conception transactionnelle v0.19](../04-architecture/transaction-design/README.md) et [opérationnelle v0.20](../04-architecture/operational-design/README.md). O10 partiellement résolu au niveau documentaire ; O11 taille MVP/équipe/planning et O12 périodes/populations KPI, rétention et objectifs chiffrés demeurent ouverts. Aucune modification des priorités ni des exigences.
