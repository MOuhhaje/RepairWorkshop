# MVP, KPI et arbitrages — v0.9

## Priorités

41 Must, 3 Should, 2 Could. Les priorités sont des propositions d'organisation ; MVP ambitieux, parcours complet avant enrichissements.

- Must : cinq rôles, inscription client vérifiée, réception avec compte vérifié, accord diagnostic numérique, devis avec durée et remises, approbation, réservation/sortie effective/CUMP, interventions, annulation contrôlée, consommation présumée, frais d'échec plafonnés, paiement intégral en espèces, corrections financières gérant, restitution, devis/reçus, KPI, recherche et filtres.
- Should : alertes stock, consultation des historiques, traitement du dossier abandonné (aucune disposition automatique même si interface différée).
- Could : notifications métier et export Excel ; vérification e-mail obligatoire indépendante des notifications facultatives.
- Won't : paiement partiel, acompte, carte/virement/paiement en ligne, rattachement d'anciens dossiers, multi-rôles, calcul automatique TVA, comptabilité générale, paie, multi-ateliers, app native, IA de diagnostic.

## KPI proposés

| ID | Indicateur | Définition de travail |
|---|---|---|
| KPI01 | Dossiers actifs | Dossiers ouverts non clôturés, attente règlement/restitution incluse. |
| KPI02 | Réparations réussies | Résultat technique succès, restitué ou non ; échecs, interruptions et non réalisés exclus. |
| KPI03 | Encaissements nets | Encaissements réels moins remboursements réels ; annulations d'erreurs exclues sans double déduction. |
| KPI04 | Montant à encaisser | Somme des dettes finales exigibles non soldées ; diagnostic seul et frais d'échec inclus. |
| KPI05 | Durée moyenne | Réception → validation technique réussie. |
| KPI06 | Taux d'acceptation | Versions acceptées / versions ayant reçu une réponse × 100 ; zéro réponse : non applicable. |
| KPI07 | Stock faible | Références au seuil minimal ou moins, sur disponible (convention proposée). |
| KPI08 | Charge techniciens | Dossiers affectés nécessitant du travail technique. |

KPI01–04 prioritaires. Périodes, fuseau et population exacte : O12.

## Arbitrages

O01–O09 validés sous D15–D23 ; UML-O01–O08 validés sous D24–D31 ; CL-O01–O07 arbitrés sous D32–D38 (D38 = report des détails tarifaires). Voir [décisions](00-decisions-regles-metier.md) et [politiques](08-business-policies.md).

| ID | Reste à traiter | Phase |
|---|---|---|
| O10 | SGBD, versions, auth Laravel, hébergement, pagination/sélecteurs et mécanismes transactionnels. | Architecture |
| O11 | Taille MVP, répartition, planning et autorisation de travail individuel par formateur. | Planification |
| O12 | Seuils performance, conservation des données, périodes KPI et environnement de test. | Architecture/qualité |

### Précisions résiduelles (ne rouvrent pas D24–D38)

- Tarifs réels, catégories exactes de frais, convention de main-d'œuvre et effet des remises sur le diagnostic ; plafond dernier accepté fixé par D27.
- Précision interne CUMP/arrondis, durée de réservation, reprise de réservation par personnel, modalités de retour réel et motif de perte ; D28 et D30 sont fixées.
- Motifs/justificatifs précis des corrections et abandon de dette, preuve remise espèces, audit ; D29 impose décision explicite sans réouverture technique.
- Instant serveur/fuseau, durée du lien e-mail, format/version de preuve numérique, accès documentaire détaillé, traitement d'un abandon sans restitution ; aucun acte de disposition automatique.
- Conformité fiscale et droit de rétention non établis : politique de simulation académique, pas validation juridique.

## Risques

Conserver R01–R08. Risques spécifiques : surréservation, coûts historiques erronés, contestation des frais, double remboursement et récupération d'anciennes données. Mitigations : transactions, invariants, coûts figés, accords et justificatifs, droits par ressource et tests concurrents.

## Statut

Référentiel consolidé v0.9 ; modèle de classes v0.9 ; séquences à faire. Aucun test exécuté, aucune fonctionnalité implémentée. Word/Markdown v0.2 historiques.
