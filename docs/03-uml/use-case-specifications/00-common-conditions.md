# Conditions communes — v0.11

Source : [référentiel métier v0.11](../../02-requirements/00-decisions-regles-metier.md) (D01–D45), [catalogue](../03-use-case-catalog.md), [matrice UML](../04-traceability-matrix.md). La v0.6 reste l'instantané historique. Les cas décrivent des résultats attendus, pas des fonctionnalités implémentées.

| ID | Précondition transversale |
|---|---|
| PC01 | Session authentifiée pour toute opération protégée. |
| PC02 | Compte actif. |
| PC03 | Rôle unique autorisé ; phase métier contrôlée si nécessaire (D24). |
| PC04 | Droit sur ressource, recontrôlé côté serveur. |
| PC05 | Client vérifié avant accès métier ; propriétaire actif vérifié avant nouveau dossier (D25). |
| PC06 | Données et références valides. |
| PC07 | Transition autorisée, aucune modification directe de dossier clôturé ; correction financière distincte D29. |

CU-01 (connexion), CU-02 et CU-03 sont publics selon leurs conditions propres ; un client non vérifié peut uniquement accéder au parcours de confirmation autorisé. Les conditions pertinentes s'appliquent à toutes les fiches même non répétées. Une inclusion automatique ne délègue pas les droits de stock/finance au client.

| ID | Exception commune | Résultat attendu |
|---|---|---|
| EX01 | Session absente/expirée | Refus accès protégé. |
| EX02 | Droit insuffisant | Refus sans fuite. |
| EX03 | Donnée invalide | Validation et message clair. |
| EX04 | Ressource inexistante | Erreur adaptée sans fuite. |
| EX05 | Serveur indisponible | Pas de succès fictif ; relecture de l'état si issue incertaine. |
| EX06 | Concurrence | Recontrôler conditions et garantir invariants/atomicité ; refuser conflit incompatible. |
| EX07 | Transition interdite | Refuser et conserver état cohérent. |

Échec d'une opération atomique : aucune écriture partielle. L'insuffisance métier de stock lors d'un accord valide n'annule pas l'accord : attente sans nouvelle réserve partielle. Les étapes physiques (diagnostic, remise de pièces, argent, appareil) sont effectuées par les acteurs, puis enregistrées. Les exceptions de messagerie ne doivent pas simuler l'échec d'une opération métier déjà persistée. Toutes les références CA pointent vers [critères](../../02-requirements/04-acceptance-criteria.md) ; T vers [plan de validation](../../02-requirements/06-test-plan.md). EF-02/CA-02 transversal aux cas protégés.


## Compléments v0.11

D32–D38 validées (D38 = report). Voir [référentiel métier](../../02-requirements/00-decisions-regles-metier.md) et [modèle de classes](../class-diagrams/README.md). D33 interdit la réaffectation ; D36 crée la situation financière à finalisation seulement ; D37 ajoute INTERROMPU. D38 ne valide aucune précision interne, arrondi ou barème nouveau.

D39 : acteur actif requis pour vérification et accès protégé. D40 : fin explicite interdit opérations incompatibles. D41/D43/D44 : recontrôler atomiquement décision/version, rectification/paiement/restitution et validité des réserves ; paramètres techniques ouverts.
