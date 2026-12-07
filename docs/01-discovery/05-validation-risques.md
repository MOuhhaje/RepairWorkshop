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
