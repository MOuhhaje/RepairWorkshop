# Diagrammes de cas d'utilisation — v0.6

Huit diagrammes, sources PlantUML éditables reprises du dossier de phase 3.2. Les aperçus SVG sont reconstruits à partir des mêmes déclarations et relations (mise en page différente des rendus Graphviz de l'archive locale). Les sources n'ont pas été exécutées avec PlantUML. Les vues partagent les identifiants CU-08, CU-21, CU-22. Les associations sont des lignes pleines ; include/extend pointillés orientés vers le cas inclus/de base ; généralisation orientée vers le parent avec triangle vide.

Préconditions transversales : authentification si protégée, droit par rôle et ressource, vérification e-mail pour le client. Pas de include « se connecter » systématique. Les relations ne représentent pas simplement l'ordre chronologique. Les extensions sont exécutées si leurs conditions sont satisfaites.

## DCU-01 — Authentification et administration

![01 — Authentification et administration](01-authentification.svg)

[Source PlantUML](01-authentification.puml) · [SVG](01-authentification.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| G | Généralisation | U | — |
| R | Généralisation | U | — |
| T | Généralisation | U | — |
| S | Généralisation | U | — |
| C | Généralisation | U | — |
| CU-02 | include | AUX-01 | — |

L'inscription valide déclenche obligatoirement l'envoi du lien ; la vérification est une action ultérieure autonome. Les cinq rôles héritent des interactions communes de l'utilisateur inscrit, sans cumul de permissions. Scénario : visiteur crée un compte CLIENT, reçoit le lien, vérifie l'e-mail puis accède à son espace après connexion. Rôle interne injecté, doublon ou lien invalide : refus.

**Contraintes :** RG01–RG04, RG43, RG44, RG57, RG58.

## DCU-02 — Clients, appareils et réception

![02 — Clients, appareils et réception](02-reception.svg)

[Source PlantUML](02-reception.puml) · [SVG](02-reception.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-07 | include | AUX-02 | — |
| CU-09 | include | AUX-03 | — |

La création du dossier contrôle toujours l'appareil et l'absence de dossier actif ; l'affectation contrôle le rôle et l'activité du technicien. Créer une fiche n'est pas systématique : elle peut déjà exister. Scénario : sélectionner client/appareil, créer dossier, affecter un technicien actif. Doublon ou affectation invalide : refus.

**Contraintes :** RG05–RG09, RG58.

## DCU-03 — Diagnostics et tarification

![03 — Diagnostics et tarification](03-diagnostic.svg)

[Source PlantUML](03-diagnostic.puml) · [SVG](03-diagnostic.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-11 | include | AUX-04 | — |
| CU-12 | include | AUX-05 | — |

L'accord fige le tarif ; le diagnostic vérifie un accord déjà obtenu, sans inclure une nouvelle demande d'accord. Scénario : tarif 100 MAD accepté, changement à 120, diagnostic conserve 100 MAD ; refus si accord manquant.

**Contraintes :** RG10, RG39, RG49.

## DCU-04 — Gestion des devis

![04 — Gestion des devis](04-devis.svg)

[Source PlantUML](04-devis.puml) · [SVG](04-devis.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-13 | include | AUX-06 | — |
| CU-17 | include | AUX-06 | — |
| CU-14 | include | AUX-07 | — |
| CU-15 | include | AUX-08 | — |
| CU-16 | include | AUX-08 | — |
| CU-15 | include | CU-21 | — |
| CU-19 | extend | CU-13 | remise autorisée |
| CU-19 | extend | CU-17 | remise révisée |
| CU-22 | extend | CU-17 | réserve restante |

Établir/réviser calcule le total ; soumettre fixe l'échéance ; décider vérifie la version et le propriétaire. L'acceptation déclenche le traitement de la réservation, même sans pièce nécessaire ou en cas d'insuffisance. Remise facultative par gérant et libération d'une réserve restante : extensions conditionnelles. Scénario : devis v1 accepté 600 MAD, nouvelle panne, v2 850 MAD ; suspendre travaux concernés jusqu'à réacceptation. Plafond après refus de v2 à préciser.

**Contraintes :** RG11, RG14–RG19, RG51, RG54–RG56.

## DCU-05 — Stock et réservations

![05 — Stock et réservations](05-stock.svg)

[Source PlantUML](05-stock.puml) · [SVG](05-stock.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-21 | include | AUX-09 | — |
| CU-22 | include | AUX-10 | — |
| CU-24 | include | AUX-10 | — |
| AUX-11 | extend | CU-24 | entrée / retour valorisé |
| AUX-12 | extend | CU-24 | sortie physique |

Réserver ne signifie pas sortir ; disponibilité et invariants sont contrôlés. Le CUMP est recalculé lors d'une entrée valorisée (retour au coût historique proposé) ; le coût historique est figé lors de la sortie. Ces extensions deviennent obligatoires lorsque leur condition est satisfaite. Exemple : physique 10, réserver 4 → disponible 6 ; sortir 3 → physique 7, réservé 1, disponible 6 ; libérer 1 puis retourner 1 non consommée → physique 8. Réservation tout ou rien proposée.

**Contraintes :** RG20–RG26, RG37, RG42, RG50–RG53.

## DCU-06 — Interventions techniques

![06 — Interventions techniques](06-interventions.svg)

[Source PlantUML](06-interventions.puml) · [SVG](06-interventions.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-26 | include | AUX-13 | — |
| CU-27 | include | AUX-14 | — |

Démarrer/reprendre vérifie les préconditions. Les tests peuvent être répétés ultérieurement : pas d'include entre intervention et tests. Scénario : devis accepté, pièces requises réservées ou sorties, intervention, tests ; échec entraîne reprise autorisée ou fin technique échouée.

**Contraintes :** RG09–RG12, RG34–RG37, RG46.

## DCU-07 — Gestion financière et restitution

![07 — Gestion financière et restitution](07-finance.svg)

[Source PlantUML](07-finance.puml) · [SVG](07-finance.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-29 | include | AUX-15 | — |
| CU-30 | include | AUX-16 | — |
| CU-33 | include | AUX-17 | — |
| AUX-18 | Généralisation | CU-31 | — |
| AUX-19 | Généralisation | CU-31 | — |
| CU-22 | extend | CU-33 | réserve restante |

Finaliser calcule selon l'issue et le plafond. Encaisser contrôle le montant exact positif et l'absence de paiement valide. Restituer vérifie les conditions, sans obliger un nouvel encaissement : paiement antérieur ou zéro dû possible. Annulation d'erreur et remboursement réel sont des spécialisations distinctes de CU31. Réserve restante libérée à la clôture. Scénario : échec, frais autorisés 250 sous plafond 850, espèces 250 puis restitution sans déclarer succès.

**Contraintes :** RG27–RG33, RG38, RG40, RG41, RG45, RG47, RG48, RG59–RG61.

## DCU-08 — Espace client et pilotage

![08 — Espace client et pilotage](08-pilotage.svg)

[Source PlantUML](08-pilotage.puml) · [SVG](08-pilotage.svg)

| Source | Relation | Destination | Condition |
| --- | --- | --- | --- |
| CU-37 | extend | CU-08 | critères saisis |
| CU-22 | extend | CU-41 | abandon validé et réserve restante |

La recherche et les filtres complètent facultativement la consultation ; leur combinaison est conservée dans l'URL. L'abandon validé libère les réservations restantes si nécessaire ; aucune disposition automatique. Notifications métier facultatives, distinctes de l'e-mail obligatoire de vérification. Scénario : gérant filtre par statut et technicien ; client n'accède qu'à ses documents ; technicien filtre ses dossiers affectés.

**Contraintes :** RG02, RG04, RG24, RG36, RG44, RG46, RG51, RG56–RG58, RG62.

## Synthèse

| Diagramme | include | extend | Généralisation |
| --- | --- | --- | --- |
| 01-authentification | 1 | 0 | 5 |
| 02-reception | 2 | 0 | 0 |
| 03-diagnostic | 2 | 0 | 0 |
| 04-devis | 6 | 3 | 0 |
| 05-stock | 3 | 2 | 0 |
| 06-interventions | 2 | 0 | 0 |
| 07-finance | 3 | 1 | 2 |
| 08-pilotage | 0 | 2 | 0 |
| Total | 19 | 8 | 7 |

Les 19 AUX ne sont pas des exigences nouvelles. Les règles de réservation complète, libération à la révision, coût du retour, échéances et permissions opérationnelles non validées restent des conventions de modélisation. Les opérations internes déclenchées par CU-15/CU-17/CU-33/CU-41 ne permettent pas au client/réceptionniste d'exécuter directement un CU réservé au stock.
