# RepairFlow v0.9 — stabilisation autonome, charte v2.0

Ouvrir index.html comme auparavant. Aucun Laravel/React, serveur de production ni installation requise pour le prototype. La v0.8 reste intacte.

Corrections : isolation des jetons fictifs par compte, doublons normalisés, abandon non écrasable, ancienneté d'attente fictive conservée ; focus modal/drawer, arrière-plan inerte, fermeture, noms accessibles, états couleur exacts, menu compte/thème, confirmation enrichie et verrou avant ouverture du dialogue, historique visible, impression claire. Le comportement est une simulation, pas une sécurité serveur.

Tests : 24 groupes du moteur exécutés dans JS isolé, 37 chaînes HTML de vues contrôlées. Syntaxe JavaScript contrôlée. Le fichier browser-test.py contient une suite Playwright Chromium ciblée ; elle ne certifie pas la totalité des 36 RUX, ni WCAG, ni Firefox/Edge, ni tous les cas métier. Les résultats réels sont à consulter dans les logs/artefacts du workflow lorsqu'il est exécuté. Aucun succès navigateur n'est revendiqué sans résultat.

Limites métier préexistantes : besoins de pièces variables, sortie partielle, suspension D44 automatique, éditeur de devis et révision après travaux, rectification de base complète, frais/preuves, projections détaillées, pagination, catalogue tests et autres arbitrages ouverts. Police Geist non embarquée (fallback autorisé), pas d'installation de bibliothèques UI. Phase 5.9 ouverte. Voir [rapport](../ux-finalization/17-stabilization-report.md). 
