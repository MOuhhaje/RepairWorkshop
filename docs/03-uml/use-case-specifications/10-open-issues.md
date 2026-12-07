# Arbitrages et précisions résiduelles — v0.7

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

- D24 : définition de début de travaux comme début effectif de réparation (diagnostic distinct) et historique de démarrage ; mapping états/issue lors annulation, réaffectation après intervention.
- D26 : contenu/version des conditions, modalités de preuve et horodatage, durée lien e-mail ; parcours d'inscription et récupération de compte.
- D27 : coûts exacts facturables, main-d'œuvre, remises et arrondis ; aucun devis accepté = diagnostic réalisé et accepté seul ; plafond dernier accepté. Pas de marge/frais non autorisés ajoutés automatiquement.
- D28/D30 : durée des réservations, détails de relance et de remplacement, preuve d'un retour utilisable et motif de perte ; CUMP interne et précision d'arrondi. Perte déjà sortie n'entraîne jamais deuxième décrément et n'est pas automatiquement facturable.
- D29 : catalogue des motifs, justificatifs d'abandon intégral de dette et preuve remise effective espèces ; correction financière distincte post-clôture, sans réouverture.
- D31 : délai de signalement et éventuelle procédure exceptionnelle hors restitution normale ; aucune disposition automatique. Droits de lecture des historiques et documents à détailler.
- O10 architecture (SGBD/auth/API/pagination/déploiement), O11 planification et autorisation formateur pour travail individuel, O12 qualité/performance/KPI.
- Le projet est une simulation académique, sans validation juridique de la rétention ni fiscale des documents.

Les décisions D24–D31 sont validées ; les conventions résiduelles sont clairement séparées. Elles ne doivent pas être interprétées comme nouvelles décisions validées.
