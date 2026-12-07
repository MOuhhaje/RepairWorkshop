# MVP, KPI et arbitrages — v0.5

## Priorités

39 Must, 3 Should, 2 Could. Les priorités sont des propositions d'organisation ; MVP ambitieux, parcours complet avant enrichissements.

- Must : cinq rôles, inscription client vérifiée, réception, accord diagnostic, devis avec durée et remises, approbation, réservation/sortie effective/CUMP, interventions, frais d'échec plafonnés, paiement intégral en espèces, corrections financières gérant, restitution, devis/reçus, KPI, recherche et filtres.
- Should : alertes stock, consultation des historiques, traitement du dossier abandonné (aucune disposition automatique même si interface différée).
- Could : notifications métier et export Excel ; vérification e-mail obligatoire indépendante des notifications facultatives.
- Won't : paiement partiel, acompte, carte/virement/paiement en ligne, rattachement d'anciens dossiers, multi-rôles, calcul automatique TVA, comptabilité générale, paie, multi-ateliers, app native, IA de diagnostic.

## KPI proposés

| ID | Indicateur | Définition de travail |
|---|---|---|
| KPI01 | Dossiers actifs | Dossiers ouverts non clôturés, attente règlement/restitution incluse. |
| KPI02 | Réparations réussies | Résultat technique succès, restitué ou non ; échecs exclus. |
| KPI03 | Encaissements nets | Encaissements réels moins remboursements réels ; annulations d'erreurs exclues sans double déduction. |
| KPI04 | Montant à encaisser | Somme des dettes finales exigibles non soldées ; diagnostic seul et frais d'échec inclus. |
| KPI05 | Durée moyenne | Réception → validation technique réussie. |
| KPI06 | Taux d'acceptation | Versions acceptées / versions ayant reçu une réponse × 100 ; zéro réponse : non applicable. |
| KPI07 | Stock faible | Références au seuil minimal ou moins, sur disponible (convention proposée). |
| KPI08 | Charge techniciens | Dossiers affectés nécessitant du travail technique. |

KPI01–04 prioritaires. Périodes, fuseau et population exacte : O12.

## Arbitrages

O01–O09 validés sous D15–D23. Voir [décisions](00-decisions-regles-metier.md) et [politiques](08-business-policies.md).

| ID | Reste à traiter | Phase |
|---|---|---|
| O10 | SGBD, versions, auth Laravel, hébergement, pagination/sélecteurs et mécanismes transactionnels. | Architecture |
| O11 | Taille MVP, répartition, planning et autorisation de travail individuel par formateur. | Planification |
| O12 | Seuils performance, conservation des données, périodes KPI et environnement de test. | Architecture/qualité |

### Précisions résiduelles à valider (ne rouvrent pas les choix principaux)

- Tarifs réels et preuve d'accord diagnostic pour une fiche sans compte ; procédure de dépôt et d'acceptation si client non inscrit.
- Plafond applicable après refus d'une version révisée, coût déjà engagé sous versions anciennes, catégories exactes de frais, convention de main-d'œuvre et remises touchant le diagnostic.
- Réservation tout ou rien, reprise automatique/manuelle, délai de conservation, libération lors de remplacement et pièces sorties mais non consommées ; précision interne CUMP, retour au coût de sortie et arrondis.
- Motifs de remboursement, dette éventuellement rétablie ou abandonnée, correction exceptionnelle d'un dossier clôturé ; traiter l'abandon sans disposition automatique.
- Durée de vérification e-mail, convention d'heure d'expiration du devis, paramètres de configuration par gérant et accès à la consultation des documents.
- Conformité fiscale ou droit de rétention dans un atelier réel non établis ; la politique validée est une règle de simulation académique.

## Risques

Conserver R01–R08. Risques spécifiques : surréservation, coûts historiques erronés, contestation des frais, double remboursement et récupération d'anciennes données. Mitigations : transactions, invariants, coûts figés, accords et justificatifs, droits par ressource et tests concurrents.

## Statut

Phase 2 : référentiel documentaire consolidé, prêt pour conception UML sous conventions explicites. Aucun test exécuté, aucune fonctionnalité implémentée dans cette révision. Documents Word/Markdown v0.2 historiques ; synthèse académique finale à synchroniser.
