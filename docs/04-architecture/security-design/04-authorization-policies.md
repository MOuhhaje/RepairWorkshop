# Autorisation et projections — SEC-08/09

Le modèle RBAC (cinq rôles uniques) + périmètre ressource + Policy + garde métier est validé. Aucun Gate::before universel pour G : jamais signer à la place du client. Référentiel normatif : [permissions](../../02-requirements/08-business-policies.md), [Policies](../backend-design/04-dto-policies.md), [matrice API](../api-design/04-traceabilite.md). Cette synthèse n'étend aucun endpoint.

| Domaine / action | G | R | T | S | C |
|---|---|---|---|---|---|
| Gestion comptes / activité | Oui | — | — | — | — |
| Session propre | Soi | Soi | Soi | Soi | Soi |
| Gestion clients/appareils | Oui | Oui | — | — | Portail propre, lecture prévue |
| Dossiers internes | Tous | Tous | Affectés | — | Portail propres |
| Diagnostic : communication | Oui | Oui | — | — | Conditions propres |
| Diagnostic : consentement | — | — | — | — | Propriétaire vérifié |
| Diagnostic / intervention / test | — | — | Affecté | — | — |
| Devis rédaction/soumission | Oui | Oui | — | — | — |
| Remise / décision devis | Remise | — | — | — | Décision propre |
| Pièces/stock gestion | Oui | — | Demande + lecture limitée | Oui | — |
| Frais/finance/paiement | Oui | Oui selon action | — | — | Projection propre |
| Rectification/correction/remboursement | Oui | — | — | — | — |
| Restitution | Oui | Oui | — | — | — |
| Documents E76/E77 | Oui | Oui | — | — | Propres vérifiés |
| KPI global / export facultatif | Oui | — | — | — | — |

Les accès techniques complémentaires (ex. statut accord pour T, lecture de tests, historique, logistique dossier pour S, données financières précises pour C) restent ouverts ; « — » signifie pas de permission ajoutée ici, pas une révocation d'un droit déjà validé. Vérifier la matrice API pour chaque opération.

## Projections
G/R : uniquement champs nécessaires et autorisés par opération ; T : dossier affecté et références nécessaires, pas de coordonnées privées ni accès générique comptes/finance ; S : informations logistiques et références autorisées, pas de données privées client ; C : projections propriétaires, jamais modèle interne, coût CUMP, brouillon, note interne ou preuves brutes. Pas de champ caché simplement en CSS. Autoriser champs via Resources/listes blanches et scope SQL avant recherche/count/page ; vérifier parent/enfant pour toute ULID, y compris docs, export et téléchargement. Éviter la jointure par nom ou identifiant interne. Tous les clients actifs vérifiés pour opérations métier ; compte inactif bloqué.

## Pipeline et refus
Session → compte actif → vérification → rôle → scope objet/collection → forme → Policy d'action → gardes et relecture sous transaction → projection. Ordre exact middleware/validation à vérifier pour éviter l'oracle d'existence ; aucune erreur de champ/état ne révèle une ressource confidentielle. 401 session absente/expirée ; 403 rôle incompatible/non vérifié/inactif session encore détectée ; 404 absent ou hors scope ; 409 état métier ; 422 forme ; 419 CSRF. Référence : [codes v0.17](../api-design/03-erreurs.md).

Exemple E39 : seul C propriétaire actif vérifié, dossier et version liés, version soumise en vigueur, avant échéance serveur, une décision terminale ; transaction TX09 décision + preuve + réservation complète ou ATTENTE_PIECES. Aucun G/R/T ne décide. L'insuffisance stock ne supprime pas l'accord.

FE-O03–12 et CT-09 restent ouverts. Toute extension de projection ou d'endpoint est à valider séparément.
