# Phase 5 — UX/UI (v0.9 — recette ouverte)

Consolidation : [v0.15](https://github.com/MOuhhaje/RepairWorkshop/tree/aed95c372f9faa00f71b47f2feda8e391936a355/docs), notamment D38-A–F. Base documentaire initiale : [v0.14](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs), exigences métier v0.11. Les décisions PT-01–10 et UX-01–14 sont validées ; les autres choix UX restent à recetter ; aucune nouvelle règle métier, permission ou décision d'architecture n'est validée implicitement.

| Sous-phase | Livrable | État |
|---|---|---|
| 5.1 | [Architecture de l'information et sitemap](01-information-architecture.md) | Proposition documentée |
| 5.2 | [Parcours utilisateurs](02-user-flows.md) | Proposition documentée |
| 5.3 | [Inventaire des écrans et composants préliminaires](03-screen-inventory.md) | Proposition documentée |
| 5.4 | Wireframes basse fidélité | [Galerie et spécifications](wireframes/README.md) ; 27/27 premiers croquis desktop ; variantes à compléter |
| 5.5 | [Revue UX](04-ux-validation.md), [traçabilité](05-traceability-matrix.md), [états et responsive](06-ui-states-responsive.md) | Revue documentaire publiée ; validation utilisateur et variantes restantes ouvertes |
| 5.6 | [Galerie haute fidélité et bibliothèque visuelle](mockups/README.md) | 27/27 gabarits desktop ; validation et variantes ouvertes |
| 5.7 | [PT-01–10 validées et scénarios PX](07-prototype-proposals.md) · [Prototype v0.6](prototype/README.md) | Historique intact |
| 5.8 | [UX-01–14, audit, variantes et recette](ux-finalization/README.md) · [Prototype v0.7](prototype-v0.7/README.md) | Décisions validées, prototype enrichi partiellement, recette ouverte |
| 5.9 | [Charte v2.0](../02-design/charte-graphique.md), [maquettes v2](mockups-v2/README.md), [prototype v0.8](prototype-v0.8/README.md) | Recette ouverte, aucun RUX navigateur exécuté |

Charte : [v2.0](../02-design/charte-graphique.md), synchronisée avec les [codes v0.14](../04-architecture/database-design/03-domaines-enumerations.md), approuvée par CG-01–08 (révision UX-01) ; maquettes à recetter. La phase 4 est clôturée documentaire v0.20. Les routes FE-02/03 et OpenAPI v0.19 sont validés ; props, projections et permissions fines résiduelles restent ouvertes. O11 (taille MVP) reste ouvert ; 27 gabarits ne constituent pas un engagement de livraison.

27 maquettes haute fidélité statiques et une bibliothèque visuelle publiées. Prototype HTML/CSS/JS autonome publié ; huit groupes d'assertions du moteur réussis. Aucun code de production, test applicatif ni validation UX finale réalisé. Le document académique 3–6 pages sera synchronisé après conception.

14 groupes moteur v0.7 réussis, 35 générations HTML contrôlées sans DOM, 36 RUX non exécutés. [Rapport et limites](ux-finalization/15-acceptance-report.md).

CG-01–08 validées : v0.6 et v0.7 préservées. Les 27 maquettes v2 et 8 variantes sont des adaptations de palette/typographie, pas une refonte géométrique. [Avenant frontend](../04-architecture/frontend-design/09-cg-revision.md) ; [rapport v0.8](ux-finalization/16-visual-revision-report.md). 36 RUX à reprendre sur v0.8, aucun résultat navigateur hérité.


## Stabilisation UX — prototype v0.9
[Prototype autonome v0.9](https://github.com/MOuhhaje/RepairWorkshop/tree/main/docs/05-ux-ui/prototype-v0.9) · [rapport](https://github.com/MOuhhaje/RepairWorkshop/blob/main/docs/05-ux-ui/ux-finalization/17-stabilization-report.md). Corrections focus/drawer, confirmations, compte/thème, statuts, historique et jetons fictifs ; 24 groupes moteur et 37 générations HTML vérifiés hors navigateur. Suite Playwright ciblée ajoutée pour automatiser les contrôles ; pas de certification des 36 RUX. Recette ouverte, limites fonctionnelles conservées, aucune modification Laravel/React, API ou MPD.
