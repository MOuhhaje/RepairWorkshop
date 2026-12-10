# 5.5 — Revue UX documentaire (v0.4)

Revue du 8 décembre 2026 sur la base [architecture v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355/docs) et référentiel métier v0.11. 27 gabarits référencés dans la galerie ; lecture ciblée des SVG WF-09/14/18/20/21/25/26 et comparaison documentaire du catalogue avec CU/EF et politiques. Tentative de lecture globale des 27 fichiers en un appel limitée par le connecteur ; pas de contrôle visuel exhaustif ni de rendu navigateur. Pas de validation utilisateur, de test ou d'implémentation.

## Constats et décisions UX proposées

| ID | Constat | Action | État |
|---|---|---|---|
| UX-R01 | Ancienne charte avec statuts phase 1 | Séparer Avancement / ResultatTechnique / EtatFinancier / restitution ; devis/intervention/test distincts | Charte v1.1 synchronisée, choix graphiques à valider |
| UX-R02 | WF-14 remise D38 précédemment ouverte | Remise fixe MAD hors diagnostic, gérant seul ; exemple 700 − 50 = 650 | SVG et spécification actualisés |
| UX-R03 | WF-18 historique fictif incohérent et CUMP non précisé | Entrée 13 puis sortie 3 = physique 10 ; CUMP 100,000000, coûts historiques et zéro stock | SVG et spécification actualisés |
| UX-R04 | WF-20 base calcul et frais D38 ouverts | Base versionnée, frais nets sans marge, plafond sans troncature, pas de double remise | SVG et spécification actualisés ; variante frais/avant finalisation à dessiner |
| UX-R05 | WF-09 actions contextuelles insuffisamment détaillées | Dessiner annulation avant/après début, fin explicite sans travaux, affectation unique, signalement/décision abandon | Ouvert |
| UX-R06 | WF-05/06/17 CRUD et appareils | Formulaires et confirmations de suppression conditionnelle, liste globale appareils | Ouvert |
| UX-R07 | WF-21 correction/rectification | Formulaire admissible avant paiement historique, preuve/base ancienne et nouvelle ; lecture R | Ouvert |
| UX-R08 | WF-19/15/16 | États réserve invalide, lot disponible, intervention suspendue, tests requis manquants | Ouvert ; D44 et catalogue requis à préciser |
| UX-R09 | WF-25/26 décisions | Confirmation explicite, après décision lecture seule, version obsolète/expirée, montant changé | Ouvert |
| UX-R10 | Tous écrans chargés | États et responsive selon [contrat UI](06-ui-states-responsive.md) | Spécification proposée ; planches représentatives, pas toutes variantes |
| UX-R11 | O12 et droits fins | KPI périodes, fuseau, droits documentaires et de lecture, codes erreurs | Architecture 4.5–4.7 / O12 |
| UX-R12 | Routes et props candidats | Consolider avec architecture React/Redux 4.6 ; arbre et props non définitifs | Ouvert |
| UX-R13 | Périmètre académique | O11 : taille MVP, travail individuel soumis à autorisation formateur | Ouvert |

## Vérifications de conception avant approbation

- Tous les rôles ont un point d'entrée autorisé ; le dashboard global est G seul. Vérifier aussi les liens directs côté serveur.
- Aucun acteur interne ne valide accord diagnostic/devis. Le technicien ne voit que les dossiers affectés ; stock ne voit que les informations nécessaires aux pièces ; client ne voit que ses données.
- Annulation, résultat, finance et restitution sont indépendants. Absence de situation distincte de zéro ; jamais de succès avant tous tests requis.
- Refus métier à démontrer : création sans compte vérifié, diagnostic sans accord, réservation partielle, paiement incorrect, restitution avec dette.
- Aucun bouton arbitraire de changement de statut, aucun remboursement/encaissement fictif. Conflit ou réponse incertaine après acte physique : rapprocher avant réessai.
- D38-A–F validés : montant à 2 décimales, coût à 6, HALF_UP par poste, remise fixe, frais nets, base versionnée. Détails résiduels et D44 restent ouverts.

La revue ne vaut pas approbation du propriétaire du projet. [Matrice CU/EF](05-traceability-matrix.md). [Charte](../02-design/charte-graphique.md).

## Complément du 10 décembre 2026
Revue complémentaire v0.7 : [audit UX](ux-finalization/01-ux-audit.md), [UX-A01–15](ux-finalization/12-anomaly-register.md), [rapport](ux-finalization/15-acceptance-report.md) ; D44-A–F et UX-01–14 validées, aucune anomalie P0 réputée close.
