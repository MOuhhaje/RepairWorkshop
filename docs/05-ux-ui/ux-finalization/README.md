# Phase 5.8 — Recette UX/UI v0.7
UX-01–14 validées explicitement le 10 décembre 2026. Base [architecture v0.20](https://github.com/MOuhhaje/RepairWorkshop/tree/49a6bbfcbf19fb5514c5ae8244721b0c39dd3a25). 179 décisions métier/techniques, PT-01–10 et 14 UX séparées ; OpenAPI v0.19, MPD et UML préservés. 27 WF, 27 MF, 14 UF, 12 PX et 36 RUX ; les variantes ne sont pas de nouveaux gabarits. [v0.6 historique](../prototype/README.md) intacte ; [v0.7 autonome](../prototype-v0.7/README.md) enrichie. Phase 5.8 consolidée en partie, phase 5.9 ouverte ; 14 groupes moteur réussis et 35 générations HTML contrôlées en JS isolé, 0 RUX navigateur et 0 test applicatif. Aucun P0 déclaré clos sans recette. 
- [01-ux-audit](01-ux-audit.md)
- [02-screen-coverage](02-screen-coverage.md)
- [03-px-coverage](03-px-coverage.md)
- [04-visual-identity](04-visual-identity.md)
- [05-role-navigation](05-role-navigation.md)
- [06-critical-variants](06-critical-variants.md)
- [07-d44-stock-variants](07-d44-stock-variants.md)
- [08-financial-variants](08-financial-variants.md)
- [09-responsive-accessibility](09-responsive-accessibility.md)
- [10-confirmation-patterns](10-confirmation-patterns.md)
- [11-ux-test-plan](11-ux-test-plan.md)
- [12-anomaly-register](12-anomaly-register.md)
- [13-traceability-matrix](13-traceability-matrix.md)
- [14-ux-decisions](14-ux-decisions.md)
- [15-acceptance-report](15-acceptance-report.md)
## Variantes critiques
- [VX-01-auth](variants/VX-01-auth.svg)
- [VX-02-workspace](variants/VX-02-workspace.svg)
- [VX-03-crud](variants/VX-03-crud.svg)
- [VX-04-technique](variants/VX-04-technique.svg)
- [VX-05-d44](variants/VX-05-d44.svg)
- [VX-06-finance](variants/VX-06-finance.svg)
- [VX-07-portail](variants/VX-07-portail.svg)
- [VX-08-etats-confirmation](variants/VX-08-etats-confirmation.svg)
Les planches sont des variantes statiques représentatives, pas un contrôle exhaustif des 54 gabarits. Les choix graphiques UX-01 sont approuvés, pas la conformité AA. Pas de modification de contrat, permissions, tarifs, catalogue tests ou règles métier ; aucun code Laravel/React, installation ou réseau.


## Révision CG
[Charte v2.0](../../02-design/charte-graphique.md), [prototype v0.8](../prototype-v0.8/README.md), [variantes v2](variants-v2/README.md), [rapport visuel](16-visual-revision-report.md). UX-01 est révisée par CG-01/02/04/07 ; UX-02/11/14 complétées graphiquement. Les 36 RUX restent non exécutés ; les anomalies et limitations fonctionnelles ne sont pas closes.


## Stabilisation UX — prototype v0.9
[Prototype autonome v0.9](https://github.com/MOuhhaje/RepairWorkshop/tree/main/docs/05-ux-ui/prototype-v0.9) · [rapport](https://github.com/MOuhhaje/RepairWorkshop/blob/main/docs/05-ux-ui/ux-finalization/17-stabilization-report.md). Corrections focus/drawer, confirmations, compte/thème, statuts, historique et jetons fictifs ; 24 groupes moteur et 37 générations HTML vérifiés hors navigateur. Suite Playwright ciblée ajoutée pour automatiser les contrôles ; pas de certification des 36 RUX. Recette ouverte, limites fonctionnelles conservées, aucune modification Laravel/React, API ou MPD.
