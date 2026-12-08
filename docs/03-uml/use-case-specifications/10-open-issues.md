# Arbitrages et précisions résiduelles — v0.11

## Résolus

| Point | Décision | Effet |
| --- | --- | --- |
| UML-O01 | D24 | CU-42 ajouté ; annulation selon phase, distincte restitution. |
| UML-O02 | D25 | Compte propriétaire actif vérifié obligatoire pour nouveau dossier. |
| UML-O03 | D26 | Accord numérique horodaté, client propriétaire seul. |
| UML-O04 | D27 | Dernier accepté comme plafond ; frais réels autorisés. |
| UML-O05 | D28 | Réservation complète atomique sans partielle. |
| UML-O06 | D29 | Erreur/argent remboursé distincts ; dette motivée ; clôture intacte. |
| UML-O07 | D30 | Sortie présumée consommée moins retours/pertes ; pas de consommation séparée. |
| UML-O08 | D31 | Gérant décide abandon ; réceptionniste signale et peut restituer. |

## Précisions non encore validées

- D24 : définition de début de travaux comme début effectif de réparation (diagnostic distinct) et historique de démarrage ; D37 fixe les issues d'annulation ; D33 interdit la réaffectation.
- D26 : contenu/version des conditions, modalités de preuve et horodatage, durée lien e-mail ; parcours d'inscription et récupération de compte.
- D27 : taux chiffrés, preuve de temps, dépenses avant début, pertes non atelier (D38-A–F validés) ; aucun devis accepté = diagnostic réalisé et accepté seul ; plafond dernier accepté. Pas de marge/frais non autorisés ajoutés automatiquement.
- D28/D30 : durée des réservations, détails de relance et de remplacement, preuve d'un retour utilisable et motif de perte ; motifs d'ajustement et preuve (CUMP/arrondis validés). Perte déjà sortie n'entraîne jamais deuxième décrément et n'est pas automatiquement facturable.
- D29 : catalogue des motifs, justificatifs d'abandon intégral de dette et preuve remise effective espèces ; correction financière distincte post-clôture, sans réouverture.
- D31 : délai de signalement et éventuelle procédure exceptionnelle hors restitution normale ; aucune disposition automatique. Droits de lecture des historiques et documents à détailler.
- O10 architecture (SGBD/auth/API/pagination/déploiement), O11 planification et autorisation formateur pour travail individuel, O12 qualité/performance/KPI.
- Le projet est une simulation académique, sans validation juridique de la rétention ni fiscale des documents.

Les décisions D24–D38 sont validées (D38 = report historique, D38-A–F validés v0.15) ; les conventions résiduelles sont clairement séparées. Elles ne doivent pas être interprétées comme nouvelles décisions validées.

## CL-O01 à CL-O07

| Point | Décision | Statut |
|---|---|---|
| CL-O01 | D32 | Diagnostic logique unique |
| CL-O02 | D33 | Technicien unique |
| CL-O03 | D34 | Devis logique unique |
| CL-O04 | D35 | Interventions multiples, même technicien |
| CL-O05 | D36 | Situation créée à finalisation |
| CL-O06 | D37 | INTERROMPU |
| CL-O07 | D38 | D38-A–F validés en 4.4, modalités résiduelles ouvertes |

## ET-O01–O07 — arbitrages validés ou reportés

D39–D45 validées ; voir [invariants et arbitrages](../state-diagrams/02-invariants-et-arbitrages.md). D44 : durée configurable, relance automatique ; modalités exactes ouvertes. D45 préserve D38/O10–O12, protection dernier gérant, changement e-mail/renvoi, catalogue de tests, délai et procédure d'abandon, droits de lecture, rapprochement physique. Les décisions nouvelles prévalent sur les anciennes conventions ; aucun paramètre technique imposé.

[D38-A–F](../../04-architecture/backend-design/06-arbitrages-D38.md) prévalent sur les mentions historiques de report.
