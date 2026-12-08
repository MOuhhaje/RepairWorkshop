# Diagrammes de cas d'utilisation — v0.11

Huit vues actualisées, 42 CU et 20 AUX. Sources PlantUML et aperçus SVG reconstruits ; pas de rendu par PlantUML exécuté. Les associations étiquetées limitent la participation. EF-02 transversal.

## DCU-01 — Authentification et administration

![Authentification et administration](01-authentification.svg)

[PlantUML](01-authentification.puml) · [SVG](01-authentification.svg)

Inscription inclut l'envoi du lien, vérification ultérieure autonome ; généralisation des cinq rôles inscrits.

**Contraintes :** D20/D23/D25 : rôle CLIENT unique, e-mail vérifié avant accès métier et nouveau dossier ; aucun rattachement historique.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| G | Généralisation | U | — |
| R | Généralisation | U | — |
| T | Généralisation | U | — |
| S | Généralisation | U | — |
| C | Généralisation | U | — |
| CU-02 | include | AUX-01 | <<include>> |

## DCU-02 — Clients, appareils, réception et annulation

![Clients, appareils, réception et annulation](02-reception.svg)

[PlantUML](02-reception.puml) · [SVG](02-reception.svg)

CU-07 inclut le contrôle du compte vérifié et de l'appareil. CU-09 contrôle le technicien. CU-42 inclut AUX-20 : recontrôle phase et rôle ; CU-22 étend CU-42 si réserve restante. Le réceptionniste ne peut annuler après début de travaux.

**Contraintes :** D24/D25 : compte propriétaire actif vérifié ; un dossier actif par appareil. Annulation avant travaux G/R, après démarrage G seul ; interdite après succès/clôture.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-07 | include | AUX-02 | <<include>> |
| CU-09 | include | AUX-03 | <<include>> |
| CU-42 | include | AUX-20 | <<include>> |
| CU-22 | extend | CU-42 | <<extend>> [réserve restante] |

## DCU-03 — Diagnostics et tarification

![Diagnostics et tarification](03-diagnostic.svg)

[PlantUML](03-diagnostic.puml) · [SVG](03-diagnostic.svg)

CU-11 fige tarif et preuve numérique horodatée ; personnel communique seulement. CU-12 contrôle l'accord antérieur, ne le crée pas.

**Contraintes :** D15/D26 : accord numérique horodaté du client propriétaire seul avant diagnostic ; personnel communique le tarif, sans valider.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-11 | include | AUX-04 | <<include>> |
| CU-12 | include | AUX-05 | <<include>> |

## DCU-04 — Gestion des devis

![Gestion des devis](04-devis.svg)

[PlantUML](04-devis.puml) · [SVG](04-devis.svg)

Calcul/échéance et droit de décision obligatoires ; acceptation inclut traitement de réservation tout ou rien. Remise et libération de réserves conditionnelles ; dernier devis accepté conservé comme plafond historique.

**Contraintes :** D21/D27/D28 : accord client seul ; 15 jours par défaut ; dernier devis accepté historique comme plafond ; réservation complète ou attente, accord conservé.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-13 | include | AUX-06 | <<include>> |
| CU-17 | include | AUX-06 | <<include>> |
| CU-14 | include | AUX-07 | <<include>> |
| CU-15 | include | AUX-08 | <<include>> |
| CU-16 | include | AUX-08 | <<include>> |
| CU-15 | include | CU-21 | <<include>> |
| CU-19 | extend | CU-13 | <<extend>> [remise autorisée] |
| CU-19 | extend | CU-17 | <<extend>> [remise révisée] |
| CU-22 | extend | CU-17 | <<extend>> [réserve restante] |

## DCU-05 — Stock et réservations

![Stock et réservations](05-stock.svg)

[PlantUML](05-stock.puml) · [SVG](05-stock.svg)

Réservation contrôle tous les besoins ; sortie et libération vérifient invariants. CUMP pour entrée/retour ; coût historique à la sortie ; consommation présumée déduite des retours/pertes, pas de mouvement de consommation.

**Contraintes :** D28/D30 : réservation tout ou rien ; sortie présumée consommée, sauf retour/perte liée. Perte déjà sortie : aucun second décrément ; coût historique.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-21 | include | AUX-09 | <<include>> |
| CU-22 | include | AUX-10 | <<include>> |
| CU-24 | include | AUX-10 | <<include>> |
| AUX-11 | extend | CU-24 | <<extend>> [entrée / retour valorisé] |
| AUX-12 | extend | CU-24 | <<extend>> [sortie physique] |

## DCU-06 — Interventions techniques

![Interventions techniques](06-interventions.svg)

[PlantUML](06-interventions.puml) · [SVG](06-interventions.svg)

Contrôler accord/affectation/pièces et état avant travaux ; succès après tests. Le technicien ne reprend pas un annulé et ne crée pas de consommation séparée.

**Contraintes :** D24/D30 : aucune reprise d'un annulé ; travaux autorisés seulement ; sortie présumée consommée, retour/perte enregistrés au stock ; tests avant succès.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-26 | include | AUX-13 | <<include>> |
| CU-27 | include | AUX-14 | <<include>> |

## DCU-07 — Gestion financière et restitution

![Gestion financière et restitution](07-finance.svg)

[PlantUML](07-finance.puml) · [SVG](07-finance.svg)

Calcul du dernier plafond accepté, vérification espèces intégrales et contrôle de restitution. Correction et remboursement sont spécialisations ; dette selon motif explicite ; libération conditionnelle. Restitution n'inclut pas paiement : zéro ou paiement antérieur possible.

**Contraintes :** D17/D18/D27/D29 : plafond dernier accepté ; espèces ; zéro sans paiement ; correction gérant avec dette maintenue/abandonnée motivée ; restitution historique intacte.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-29 | include | AUX-15 | <<include>> |
| CU-30 | include | AUX-16 | <<include>> |
| CU-33 | include | AUX-17 | <<include>> |
| AUX-18 | Généralisation | CU-31 | — |
| AUX-19 | Généralisation | CU-31 | — |
| CU-22 | extend | CU-33 | <<extend>> [réserve restante] |

## DCU-08 — Espace client et pilotage

![Espace client et pilotage](08-pilotage.svg)

[PlantUML](08-pilotage.puml) · [SVG](08-pilotage.svg)

Filtrage étend consultation ; libération conditionnelle lors abandon décidé. Réceptionniste signale seulement ; décision gérant. Notifications facultatives indépendantes de vérification.

**Contraintes :** D31 : réceptionniste signale, gérant décide abandon ; restitution CU-33 par gérant/réceptionniste ; pas de clôture automatique. Lecture selon ressource.

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-37 | extend | CU-08 | <<extend>> [critères saisis] |
| CU-22 | extend | CU-41 | <<extend>> [abandon validé et réserve restante] |

Les include ne donnent pas de droits directs au déclencheur ; les extensions s'exécutent lorsque leur garde est vraie. Les diagrammes ne sont pas des workflows. D24–D31 validées ; conventions techniques résiduelles dans le référentiel.


## Consolidation v0.11

D32–D38 validées. Les 42 CU et 20 AUX sont conservés ; gardes complémentaires dans les vues concernées et les spécifications. D33 interdit la réaffectation, D36 crée la situation financière à la finalisation uniquement, D37 distingue INTERROMPU, D38 reporte les détails tarifaires. Voir [classes et contraintes](../class-diagrams/README.md).

D39–D45 : CU-04 activation/désactivation comptes clients et internes ; CU-29 fin explicite préalable et rectification (gérant seul). D41/D42/D44 renforcent les gardes des CU existants, pas de nouveaux CU. Les diagrammes de cas d'utilisation restent des objectifs, les détails dans les fiches et DET.
