# Registre des risques R01–17
R01–08 historiques conservés ; R09–17 compléments de planification, cotations proposées non observées. P et I de 1 à 5 ; score=P×I ; critique ≥15, élevé 8–14, faible <8 (convention de suivi). Responsable de suivi proposé : porteur du projet, référent métier/qualifié pour R09/10/17 ; pas de personne externe engagée.
| ID | Risque | P | I | Score | Prévention | Lot | Référence | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | Périmètre trop ambitieux | 4 | 5 | 20 | Prioriser parcours intégral ; 2 Could hors pilote | A | O11 | Ouvert |
| R02 | Incohérence des statuts | 3 | 5 | 15 | Transitions explicites, tests de machine d’état | F/K/L | T/TRT | Ouvert |
| R03 | Surréservation ou stock incohérent | 3 | 5 | 15 | Verrous, lots atomiques et tests MySQL réels | I/J | D44/TR | Ouvert |
| R04 | Montants/frais/corrections erronés | 4 | 5 | 20 | Décimaux exacts, preuves et tests D38/D43 | M/N | D38/D43 | Ouvert |
| R05 | Accès non autorisé / fuite | 3 | 5 | 15 | Policies, scopes et tests négatifs | C/O/Q | SEC | Ouvert |
| R06 | Conflits Git | 2 | 3 | 6 | Petites PR, intégration continue, revues | B | OP-09 | Ouvert |
| R07 | Déploiement difficile | 3 | 4 | 12 | Staging tôt, sauvegarde/restauration, TLS | B/R | OP | Ouvert |
| R08 | Retard / disponibilité | 4 | 4 | 16 | Reprévision chaque sprint, réserve 15 %, limite WIP | A | O11 | Ouvert |
| R09 | Arbitrages métier non levés | 4 | 5 | 20 | Bloquer US dépendantes, revue atelier avant écriture | A/G/H/J/K/M | D38/D44/D45 | Ouvert |
| R10 | Fiscalité / droit de rétention / données | 4 | 5 | 20 | Validation qualifiée avant usage réel ; pilote fictif si non résolu | A/O/R | D45/O12 | Ouvert |
| R11 | Double geste ou réponse incertaine | 3 | 5 | 15 | Idempotence, relecture, rapprochement humain | J/N | TR-09–16 | Ouvert |
| R12 | Perte de données ou sauvegarde inutilisable | 3 | 5 | 15 | Sauvegarde chiffrée hors site, exercice restore | R | OP-17 | Ouvert |
| R13 | Compatibilité versions / dépendances | 3 | 4 | 12 | Spike initial, lockfiles, CI et tests de compatibilité | B/D | OP-O01 | Ouvert |
| R14 | Projections API insuffisantes | 4 | 4 | 16 | Revue FE-O, contrat approuvé avant ajout, droits minimaux | A/F/O/P | FE-O03–09/12 | Ouvert |
| R15 | UX incomplète malgré prototype vert | 3 | 4 | 12 | RUX sur vraie app, WCAG cible, tests navigateur | D/Q | UX-A01–22 | Ouvert |
| R16 | SMTP/queue/scheduler indisponibles | 3 | 4 | 12 | Supervision, outbox, alerte et tests de reprise | C/J/R | OP-O05/TR-O06 | Ouvert |
| R17 | Absence d’atelier pilote et de retour réel | 4 | 4 | 16 | Identifier un référent, UAT données fictives puis autorisées | A/R | Découverte | Ouvert |
Revoir à chaque sprint ; inscrire déclencheur, responsable effectif, mesure de réduction et risque résiduel avant fermeture. Si concurrence, sécurité ou exactitude échoue, bloquer release ; si capacité insuffisante, replanifier sans diminuer garanties. Réserve 29 JH pour imprévus ; ne remplace pas les validations métier/juridiques.
