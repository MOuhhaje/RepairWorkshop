# RepairWorkshop — Phase 3.4 : diagrammes d'activités (v0.9)

Base : [référentiel v0.9](../../02-requirements/00-decisions-regles-metier.md), D01–D38, 79 RG, 42 CU. Les dix workflows couvrent les processus principaux ; les CRUD, consultations, statistiques, notifications et export restent décrits dans les fiches textuelles. Ils ne sont pas tous modélisés dans un DA autonome.

## Lecture

Partitions verticales par rôle ; le système est une partition, pas un acteur UML. Les gardes sont entre crochets. Le cercle final termine l'activité locale, pas nécessairement le dossier. Les renvois DA/CU indiquent des activités à effectuer selon leur propre garde. PC01–PC07 et EX01–EX07 des spécifications s'appliquent à chaque action protégée ; toute erreur transactionnelle entraîne rollback des écritures liées ; si l'issue d'une opération physique est incertaine, relire l'état et régulariser, sans recommencer la remise d'argent/pièce/appareil. Les attentes impliquent une nouvelle action ou événement ; elles ne sont pas des boucles de polling automatique.

Les sources PlantUML sont éditables, produites à partir des mêmes structures que les SVG/PNG. PlantUML n'est pas installé dans l'environnement : le rendu SVG indépendant n'est pas un rendu PlantUML, les sources n'ont pas été compilées. Aucune exécution de tests. Les diagrammes sont des modèles de conception publiés en v0.8 ; le référentiel métier est consolidé en v0.9. Les sources et SVG concernés sont actualisés en v0.9 à partir de la phase 3.4.

## Traçabilité

[Consulter la matrice complète DA → CU → EF → RG → tests](01-traceability-matrix.md).

| DA | Processus | CU | RG | Tests proposés |
|---|---|---|---|---|
| DA-01 | Inscription et vérification du compte | CU-02, CU-03 (CU-01 en sortie) | RG01–04, RG43–44, RG57–58, RG65 | T21, T22, T46, T60 |
| DA-02 | Réception et affectation | CU-05 à CU-09 ; renvoi DA-01 | RG05–09, RG36, RG58, RG65 | T11, T28, T47, T60 |
| DA-03 | Accord numérique et diagnostic | CU-10 à CU-12 ; renvois CU-42, CU-29 | RG09–10, RG39, RG49, RG56, RG66 | T23, T33, T34, T61, T70 |
| DA-04 | Création et décision sur un devis | CU-13 à CU-16, CU-18–19 ; renvoi CU-21 | RG10–11, RG14–19, RG39, RG50, RG54–56, RG68 | T12, T27, T44, T45, T50, T56 |
| DA-05 | Révision et nouvelle acceptation | CU-17 à CU-19, CU-14 à CU-16, CU-22 | RG11, RG18–19, RG51, RG54–55, RG67–68 | T07, T26, T45, T49, T62 |
| DA-06 | Réservation, mouvements, retours et pertes | CU-20 à CU-24 (CU-15 en déclencheur) | RG20–24, RG37, RG42, RG50–53, RG68, RG70–71 | T02, T13, T27, T29, T32, T41–43, T49–51, T53, T66–67, T71 |
| DA-07 | Intervention et tests techniques | CU-26, CU-27 ; renvois CU-17, CU-24, CU-42 | RG09–13, RG23, RG34–37, RG46, RG63, RG68, RG70 | T01, T08, T26, T31, T58, T59, T69 |
| DA-08 | Calcul des frais et encaissement | CU-28 à CU-30, CU-35 ; renvoi CU-42 | RG15–16, RG27–31, RG39–41, RG45–48, RG55–56, RG59, RG67 | T03–04, T12, T19, T23–25, T30, T35–38, T55, T62–63, T71–73 |
| DA-09 | Correction, remboursement et dette | CU-31, CU-32 ; lien CU-30, CU-36 | RG13, RG31, RG33, RG60–61, RG69 | T39, T40, T54, T64, T65 |
| DA-10 | Annulation, abandon, restitution et clôture | CU-42, CU-41, CU-33, CU-22 ; renvoi CU-29–30 | RG12–13, RG32–36, RG38, RG46–48, RG51, RG59, RG63–64, RG69, RG72 | T05, T20, T31, T36–37, T52, T57–59, T65, T68–69, T72–73 |

## DA-01 — Inscription et vérification du compte

Compte CLIENT autonome ; accès métier après vérification, aucun rattachement historique.

![Diagramme DA-01.svg](DA-01.svg)

[SVG](DA-01.svg) · [PlantUML](DA-01.puml)

## DA-02 — Réception et affectation

La réception ne peut créer un nouveau dossier pour une ancienne fiche non liée ou un compte non vérifié.

![Diagramme DA-02.svg](DA-02.svg)

[SVG](DA-02.svg) · [PlantUML](DA-02.puml)

## DA-03 — Accord numérique et diagnostic

Le tarif est figé uniquement par accord du propriétaire ; aucune facturation du diagnostic non réalisé.

![Diagramme DA-03.svg](DA-03.svg)

[SVG](DA-03.svg) · [PlantUML](DA-03.puml)

## DA-04 — Création et décision sur un devis

Un devis accepté déclenche le traitement de réservation, pas une sortie physique ; refus ou expiration n’autorise pas les travaux.

![Diagramme DA-04.svg](DA-04.svg)

[SVG](DA-04.svg) · [PlantUML](DA-04.puml)

## DA-05 — Révision et nouvelle acceptation

Chaque nouvelle version doit être acceptée ; les coûts et accords anciens sont conservés.

![Diagramme DA-05.svg](DA-05.svg)

[SVG](DA-05.svg) · [PlantUML](DA-05.puml)

## DA-06 — Réservation, mouvements, retours et pertes

Réservation complète atomique ; consommation présumée = sorties − retours − pertes liées. Le workflow de stock peut être repris indépendamment.

![Diagramme DA-06.svg](DA-06.svg)

[SVG](DA-06.svg) · [PlantUML](DA-06.puml)

## DA-07 — Intervention et tests techniques

Contrôle de l’accord et des pièces à chaque démarrage/reprise ; succès uniquement après tests.

![Diagramme DA-07.svg](DA-07.svg)

[SVG](DA-07.svg) · [PlantUML](DA-07.puml)

## DA-08 — Calcul des frais et encaissement

Montant final selon issue ; aucun encaissement à zéro, aucun acompte ; frais dépassant plafond bloqués.

![Diagramme DA-08.svg](DA-08.svg)

[SVG](DA-08.svg) · [PlantUML](DA-08.puml)

## DA-09 — Correction, remboursement et dette

Annulation fictive ≠ remboursement réel ; dette et encaissement net distincts, clôture inchangée.

![Diagramme DA-09.svg](DA-09.svg)

[SVG](DA-09.svg) · [PlantUML](DA-09.puml)

## DA-10 — Annulation, abandon, restitution et clôture

Trois entrées métier indépendantes : annuler, signaler/décider abandon, restituer ; aucune clôture automatique.

![Diagramme DA-10.svg](DA-10.svg)

[SVG](DA-10.svg) · [PlantUML](DA-10.puml)

## Conventions résiduelles

- D24 : début des travaux = réparation effective, distincte du diagnostic (interprétation explicite RG63). Annulation et démarrage concurrents sont recontrôlés ; états exacts à modéliser en phase états-transitions.
- D25/D26 : aucune liaison historique, compte actif vérifié, preuve horodatée côté serveur ; modalités de renvoi e-mail, preuve et fuseau à préciser.
- D27 : dernier devis effectivement accepté, frais réellement engagés et préautorisés ; catégories et arrondis à fixer. Sans devis accepté, seul diagnostic réalisé et accepté est facturable.
- D28 : aucune réservation partielle ; relance après réapprovisionnement, si impossible dossier reste en attente. Les sorties antérieures restent conservées.
- D29 : correction d'erreur et remboursement distincts ; motif et dette explicites. Réconciliation après échec d'écriture d'une remise physique à définir en architecture, sans double remise.
- D30 : aucune action de consommation séparée ; sortie moins retours/pertes ; perte déjà sortie ne diminue pas à nouveau le physique.
- D31 : le gérant seul décide de l'abandon ; le réceptionniste peut signaler et restituer sous conditions.
- Les étapes de contrôle/confirmation, le choix des partitions et les branchements de reprise sont des choix de modélisation. D01–D31 conservées ; compléments D32–D38 validés. O10–O12 restent ouverts ; aucun contrôle de conformité juridique/fiscale.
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
