# Périmètre MVP, KPI et arbitrages — v0.4

## Priorités

29 Must, 4 Should, 2 Could. Priorités proposées : le MVP conserve les 14 décisions validées mais reste ambitieux.

- Must : parcours réception → diagnostic payant → devis → réparation ou échec/refus → montant dû → paiement intégral sur place → restitution ; cinq rôles, inscription client, stock, KPI et filtres.
- Should : alertes de stock, consultation d'historique, impression et annulation tracée de paiement sous politique à définir.
- Could : notifications et export Excel ; QR code facultatif non spécifié.
- Won't : paiement partiel, acompte, paiement en ligne, application mobile native, comptabilité générale, paie, multi-ateliers et IA de diagnostic.

## KPI proposés

| ID | Indicateur | Définition de travail |
|---|---|---|
| KPI01 | Dossiers actifs | Dossiers ouverts non clôturés, y compris attente de règlement ou restitution ; règle exacte des annulations à confirmer. |
| KPI02 | Réparations réussies | Dossiers avec résultat technique succès, restitués ou non ; échecs exclus. |
| KPI03 | Encaissements | Somme des paiements valides, diagnostics et frais compris. |
| KPI04 | Montant à encaisser | Somme des montants finaux exigibles non réglés, y compris diagnostic seul ou frais d'échec. Les devis non finalisés ne sont pas des créances. |
| KPI05 | Durée moyenne | Moyenne réception → validation technique réussie ; population à confirmer. |
| KPI06 | Acceptation des devis | Versions soumises ayant reçu acceptation / versions ayant reçu une réponse × 100 ; convention par dossier/version à confirmer ; zéro réponse : non applicable. |
| KPI07 | Stock faible | Références au seuil minimal ou en dessous. |
| KPI08 | Charge des techniciens | Dossiers actifs affectés nécessitant encore du travail technique ; définition à confirmer. |

KPI01–04 en priorité. Dates, périodes et conventions à valider.

## Points ouverts (ne pas confondre avec décisions validées)

| ID | Question | Proposition ou effet |
|---|---|---|
| O01 | Tarif du diagnostic : fixe, par catégorie ou variable ? Quand est-il communiqué et exigible ? Inclus dans devis réussi ou ajouté ? | Tarif annoncé avant diagnostic ; ligne distincte, sans double comptage. Aucun tarif réel fixé. |
| O02 | Frais réels en cas d'échec : pièces utilisées, main-d'œuvre, temps, frais externes, marge, prix coûtant, plafond ? | Justificatifs par ligne, validation du montant, information/accord du client et plafonds à définir ; pas de devis intégral automatique. |
| O03 | Refus, annulation, appareil irréparable, abandon, absence de diagnostic réalisé, réparation gratuite, restitution avant paiement ? | Paiement des frais dus avant restitution proposé, exceptions à décider. Pas de statut succès artificiel. |
| O04 | Paiement erroné, remboursement, correction après clôture, moyen sur place et annulation ? | Autorisation spécifique, journal et règlement de remplacement ; pas d'effacement ni de paiement partiel. |
| O05 | Stock : réservation, sorties concurrentes, pièces sorties non utilisées, retours, pertes et coût historique ? | Sortie effective uniquement ; retour traçable si autorisé ; politique de réservation et valorisation à fixer. |
| O06 | Inscription et fiches clients préexistantes : validation e-mail/téléphone, preuve de possession, doublons ? | Aucun lien automatique non vérifié ; méthode à définir avant mise en production. |
| O07 | Devis révisé après début du travail ou paiement, ancien devis refusé, délai de réponse ? | Suspension des travaux concernés, nouvelle acceptation ; cas financiers à décider. |
| O08 | Taxe, remise, arrondi, nature du reçu ou de la facture ? | Montants décimaux exacts ; aucune règle fiscale supposée. |
| O09 | Permissions détaillées, lectures internes, partage de dossiers, possibilité de plusieurs rôles ? | Matrice v0.3 proposée, D10 confirmée, inscription réservée au rôle client. |
| O10 | Architecture Laravel : base de données, versions, auth/session, hébergement ; pagination et sélecteurs ? | Choix en phase architecture ; exigences académiques inchangées. |
| O11 | Taille du MVP, dates de soutenance, répartition, autorisation de travail individuel ? | Binôme exigé, trinôme sur dérogation ; travail individuel à faire autoriser par le formateur. |
| O12 | Seuils de performance, taux limites, conservation des données, périodes KPI ? | Critères proposés dans ENF, environnement de test à définir. |

## Risques

Conserver R01–R08 de la découverte (périmètre, statuts, stock, finance, sécurité, Git, déploiement, retard). D07–D08 ajoutent un risque de frais contestés ou double facturation ; D12 ajoute un risque d'association frauduleuse de comptes ; D11 ajoute un risque de concurrence ou retour mal tracé. Mitigations : politique tarifaire, preuves et tests ; contrôle d'identité ; transactions et contrôles serveur.

## Statut

Phase 2 documentée, non validée dans tous ses détails. Aucun test exécuté. Conception UML peut commencer sur le parcours nominal et les décisions validées, en gardant les arbitrages tarifaires et les exceptions explicitement ouverts. Les documents de conception v0.2 restent historiques ; leur synthèse académique finale (3–6 pages) est à produire.
