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
