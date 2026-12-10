# Stratégie de tests — OP-04/06
| Niveau | Outil | Cible |
| --- | --- | --- |
| Unitaire | PHPUnit | D38, CUMP, dette, calculs, gardes pures |
| Feature/HTTP | PHPUnit Laravel | Policies, session, validation, 94 opérations et workflows |
| Intégration | MySQL 8.4 | Contraintes, transactions, rollback, courses |
| Unitaire UI | Vitest | Reducers, selectors, fonctions |
| Composants | Vitest + RTL | Hooks, formulaires, états UI, routing |
| Contrat | Outils OP-05 candidats | Validation OpenAPI, génération et conformité HTTP |
| E2E progressif | Playwright | Parcours nominaux, refus, F5 et panne |
| Recette | Manuelle documentée | CT, accessibilité, mobile, gestes simulés |
P0 : autorisation, argent, stock, preuve, concurrence ; P1 : CRUD, transitions, URL, KPI ; P2 : UX/accessibilité/navigateurs ; P3 : exploitation (obligatoire pour release déployée si applicable). T01–100, FET01–16, SEC-T01–20, TRT01–27 et OPT01–28 sans renumérotation. Les recouvrements n'imposent pas 191 tests uniques. Couverture de lignes candidate 80% backend/70% frontend, 100% des tests critiques applicables réussis, zéro erreur TS/contrôle bloquant et zéro vulnérabilité critique non traitée. ≥6 tests réussis CT-15 ne suffit pas à prouver tout le système. MySQL réel, connexions indépendantes/barrières pour TRT ; SQLite/mock pas preuve. Fixtures fictives déterministes, temps serveur contrôlé, montants exacts, cinq rôles et deux clients, données distinctes. Rapports par SHA/environnement, contrôle DB après rollback, cas négatifs, pas de tests production. Les huit assertions prototype ne comptent pas comme tests applicatifs. DOP-01.

## Stratégie professionnelle — phase 7.6
Les références historiques CT et seuils académiques ne sont pas des portes du produit. Conserver les exigences professionnelles et la traçabilité T/FET/SEC/TR/OPT/RUX. Pas de couverture globale imposée avant mesure ; évaluer couverture par risque, ajouter les tests négatifs et de concurrence avant chaque livraison. Porte de PR : analyse statique, tests applicables, audit, génération sans dérive, conformité spec ; revue recommended avec triage explicite et aucun ignore-file automatique. Pour chaque opération implémentée : validation des requêtes/réponses contre le contrat actif, méthode/statut/content-type, cas autorisé et refus par rôle/propriété/état, contraintes d'idempotence, rollback et concurrence si concernés. Aucun mock ne remplace MySQL réel pour les transactions. E2E et accessibilité au fur et à mesure des parcours ; production uniquement après contrôles sécurité, sauvegarde/restauration, rollback et exploitation. La phase 7.6 ne prétend pas implémenter ces tests métier. Preuves par SHA, versions, environnement et résultats ; distinguer testé, bloqué et non applicable.
