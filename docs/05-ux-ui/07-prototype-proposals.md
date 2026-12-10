# Phase 5.7 — Conception du prototype interactif (PT-01–10 validées)

Base vérifiée : commit [7f89869](https://github.com/MOuhhaje/RepairWorkshop/commit/7f898690c900c336ec799ebc5700f1b3a50b0424), architecture v0.18, frontend v0.17, 27 MF et charte v1.1. PT-01–10 explicitement validées par le porteur du projet le 8 décembre 2026. Cette phase prépare une expérimentation UX, pas le développement applicatif.

## Registre des décisions validées

| ID | Décision validée | Justification |
|---|---|---|
| PT-01 | Prototype HTML/CSS/JavaScript autonome dans docs/05-ux-ui/prototype/, sans installation ni serveur métier. | Séparer l'essai UX des choix AT/FE de production, préserver les maquettes SVG. |
| PT-02 | Couvrir les 27 gabarits via la navigation ; rendre interactifs les parcours prioritaires UF-01–12 et contrôles critiques. | 27 écrans nominalement accessibles selon rôle, sans prétendre couvrir tous les CU ou variantes. |
| PT-03 | Respecter les chemins et rôles de FE-02/03 ; navigation simulée par fragment URL, sans prétendre implémenter React Router. | Démontrer le parcours, distinguer le prototype du vrai routing. |
| PT-04 | Cinq comptes fictifs distincts ; sélection de scénario/compte dans un panneau explicitement réservé à la démo ; aucun identifiant réel. | Tester G/R/T/S/C et la séparation des données ; rôle unique par compte, aucun sélecteur de rôle dans le login réel. |
| PT-05 | Données fictives en mémoire, scénario initial reproductible, reset explicite ; aucune persistance, requête réseau ou secret. | Rejouer les essais sans toucher au futur backend ; aucun stockage de session réelle. |
| PT-06 | Parcours nominal partagé entre comptes : réception → accord diagnostic → diagnostic → devis → accord → réservation complète → sortie et travaux → tests → finalisation → espèces → restitution. | Respecter D25/D26/D28/D33/D36/D44 ; changements de comptes démo explicites. |
| PT-07 | Simuler refus de rôle/ressource/phase, devis refusé/expiré, lot incomplet, tests non validés, paiement inexact, dette et doublon de restitution. | Gardes illustratives fondées sur RG ; aucune preuve de sécurité serveur. |
| PT-08 | Dialogues de confirmation explicite pour décisions et faits physiques ; état en attente et réponse incertaine simulables ; pas de replay automatique. | Respecter SEC, FE-05/07 et invariants ; séparer précontrôle, acte physique et confirmation. |
| PT-09 | Appliquer charte v1.1 et layout 360/768/1440, prioriser portail mobile, quatre états de données, focus et libellés accessibles. | CT-12/16, ENF-10–14 ; charte reste à approuver formellement. |
| PT-10 | Plan de recette UX distinct du plan T/FET/SEC-T ; retours, anomalies et validation explicite avant clôture. | Aucun test de production déduit d'un scénario prototype. |

## Périmètre des essais

| Scénario | Acteurs | Maquettes | Résultat attendu |
|---|---|---|---|
| PX-01 Accès | V/C/G/R/T/S | MF-01–03,04,07,12,17,23 | Accueil selon compte ; compte non vérifié limité au parcours vérification |
| PX-02 Réception | G/R | MF-05–09 | Refus compte non vérifié et doublon ; affectation initiale unique |
| PX-03 Diagnostic | C/T | MF-25/13 | Consentement propriétaire, refus de diagnostic sans accord, diagnostic unique |
| PX-04 Devis | G/R/C | MF-14/26 | Remise fixe G seule hors diagnostic ; décision unique sur version courante soumise valide |
| PX-05 Stock | S/G/T | MF-15/17–19 | Besoin, lot complet, disponibilité insuffisante sans nouvelle réservation partielle ; sortie réelle liée à réserve/intervention |
| PX-06 Technique | T | MF-12/15/16 | Démarrage explicite, gardes, tous tests requis avant succès ; échec distinct |
| PX-07 Finance | G/R | MF-20/21 | Finalisation préalable, montant exact espèces, aucun paiement zéro ; corrections G distinctes et historique préservé |
| PX-08 Restitution | G/R | MF-22 | Solde nul après finalisation, issue connue, tests si succès ; remise confirmée une seule fois |
| PX-09 Portail | C | MF-23–27 | Données propres uniquement, aucun paiement en ligne ; documents autorisés par dossier |
| PX-10 Pilotage | G | MF-04/10/11 | Quatre KPI de démo et administration G seulement ; valeurs/périodes définitives O12 ouvertes |
| PX-11 UX | Tous | Gabarits de liste/formulaire | Chargement/erreur/vide/rempli, refus, confirmation et navigation mobile |
| PX-12 Recherche | G/R/T | MF-07/12 | Recherche et deux filtres pour G/R, périmètre affecté pour T ; critères synchronisés avec fragment du prototype |

Les essais ci-dessus sont proposés, pas exécutés. Le périmètre exact des parcours secondaires (annulation, abandon, révision, rectification, retour/perte) fera l'objet de variantes, en préservant la revue UX. Les délais de réservation D44, catalogue tests, taux et preuves, O11/O12, droits fins, détails de concurrence 4.8 restent ouverts ; aucune valeur nouvelle imposée. Le jeu de test fictif peut utiliser des hypothèses explicitement identifiées, non normatives.

## Livrables après validation des propositions

- prototype/index.html, feuilles de style et scripts de simulation, données fictives, README d'utilisation.
- Navigation reliant MF aux routes FE-02, tableau des interactions et scénarios PX.
- Variantes et anomalies UX recensées ; contrôle navigateur aux largeurs cibles et compte rendu de recette.

Sources : [routes validées](../04-architecture/frontend-design/02-routes-ecrans.md), [FE](../04-architecture/frontend-design/08-arbitrages.md), [sécurité](../04-architecture/security-design/10-security-decisions.md), [charte](../02-design/charte-graphique.md), [parcours](02-user-flows.md), [galerie](mockups/README.md), [revue UX](04-ux-validation.md), [règles](../02-requirements/00-decisions-regles-metier.md).

Statut : PT-01–10 validées. [Première version du prototype v0.6](prototype/README.md) publiée ; huit groupes d'assertions du moteur réussis. Les scénarios PX complets, la recette navigateur et les variantes restent à valider. Aucune modification API/MPD ni test de production.

## Complément du 10 décembre 2026
PT et PX historiques : D44-A–F et UX-01–14 sont désormais validées ; [v0.7](prototype-v0.7/README.md), [matrice PX](ux-finalization/03-px-coverage.md) et [recette](ux-finalization/11-ux-test-plan.md). Aucune validation finale ni test navigateur.
