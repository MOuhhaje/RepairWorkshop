# Rapport de vérification v0.7 — 10 décembre 2026
Exécuté dans un environnement JavaScript isolé : syntaxe engine.js/app.js, 8 groupes historiques engine-test.js + 6 nouveaux (D44 échéance/snapshot/relance, CRUD conditionnel, session/dernier G, annulation/abandon, CUMP six décimales, rectification/correction) : 14/14 réussis. Les tests utilisent fixtures et ne sont pas des tests navigateur. 35 appels de la fonction screen avec stub de document et paramètres vides, contrôlant une chaîne HTML non vide et absence d'exception : réussis ; pas 35 routes fonctionnelles validées, certains refus attendus, pas de DOM ni événement. Les huit groupes historiques v0.6 restent distincts du résultat v0.7. Pas de preuve d'impression, clavier, responsive ou contraste.
| Contrôle | État |
| --- | --- |
| RUX navigateur | 0/36 exécutés |
| Tests applicatifs | 0/191 exécutés |
| P0 | Non clos ; voir limitations |
| Charte | Choix approuvés, contraste à vérifier |
| Validation UX finale | En attente |
Limites principales : lot fixe sans sortie partielle ni besoins variables, suspension D44 automatique non démontrée, devis forfaitaire et révision avant début seulement, rectification sans éditeur complet de base, preuves et frais simplifiés, champs CRUD et réception minimaux, pagination/CT-09 non prouvés, états et confirmations non exhaustifs, focus et contrôle visuel non vérifiés. Les valeurs sont fictives et ne ferment aucun arbitrage. La publication est un jalon de travail, pas la clôture de 5.8/5.9.


Rapport historique v0.7 conservé ; la recette v0.8 est séparée dans [16-visual-revision-report.md](16-visual-revision-report.md). Aucun résultat navigateur transféré.
