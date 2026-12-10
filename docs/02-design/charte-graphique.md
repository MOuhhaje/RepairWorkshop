# Charte graphique — RepairFlow v2.0

**CG-01–08 validées explicitement — 10 décembre 2026.** [v1.1 historique](charte-graphique-v1.1.md). Nom technique RepairWorkshop, nom commercial RepairFlow. Slogan : **Repair smarter. Work better.** Les textes métier UI restent français ; le slogan ne change pas la langue d'interface. Identité Industrial SaaS, précision technique, surfaces sobres, bleu électrique et accent cuivre. Inspiration structurelle : sidebar rétractable, navigation, design tokens et thèmes du projet SGFRMHB ; aucun logo ou couleur institutionnelle repris.

![Logo RepairFlow v2](assets-v2/logo-horizontal.svg)

## 1. Palette et thèmes
| Couleur | Hex | Usage |
| --- | --- | --- |
| Electric Blue | #1D4ED8 | Action principale, identité |
| Industrial Navy | #14243A | Sidebar et texte |
| Copper Orange | #F4A261 | Repère actif, accent |
| Steel Gray | #526175 | Texte secondaire |
| Cloud White | #F6F8FB | Fond |
| Pure White | #FFFFFF | Cartes |
Light, Dark et System validés ; [tokens, statuts, contraste](design-tokens-v2.md). Pas d'usage du cuivre comme couleur de succès. Le thème est une préférence locale sans effet métier. 
### 2.3 Statuts métier : correspondance visuelle — codes conservés

Synchronisation avec les [énumérations v0.14](../04-architecture/database-design/03-domaines-enumerations.md) et les [invariants métier](../03-uml/state-diagrams/02-invariants-et-arbitrages.md). Les dimensions restent indépendantes ; les couleurs ne changent aucun code, transition ou permission.

| Dimension | Code / source | Libellé | Texte | Fond |
|---|---|---|---|---|
| Avancement | RECU | Reçu | #475569 | #F1F5F9 |
| Avancement | ATTENTE_ACCORD_DIAGNOSTIC | Attente accord diagnostic | #92400E | #FEF3C7 |
| Avancement | DIAGNOSTIC | En diagnostic | #6D28D9 | #F3E8FF |
| Avancement | ATTENTE_DEVIS | Attente devis | #92400E | #FEF3C7 |
| Avancement | ATTENTE_DECISION | Attente décision | #92400E | #FEF3C7 |
| Avancement | ATTENTE_PIECES | Attente pièces | #92400E | #FEF3C7 |
| Avancement | PRET_TRAVAUX | Prêt pour travaux | #1D4ED8 | #DBEAFE |
| Avancement | EN_REPARATION | En réparation | #1D4ED8 | #DBEAFE |
| Avancement | SUSPENDU | Suspendu | #92400E | #FEF3C7 |
| Avancement | EN_TEST | En test | #6D28D9 | #F3E8FF |
| Avancement | A_RESTITUER | À restituer | #1D4ED8 | #DBEAFE |
| Avancement | ANNULE | Annulé | #B91C1C | #FEE2E2 |
| Avancement | CLOTURE | Clôturé | #1D4ED8 | #DBEAFE |
| Résultat technique | NON_DETERMINE | Non déterminé | #475569 | #F1F5F9 |
| Résultat technique | SUCCES | Succès | #047857 | #D1FAE5 |
| Résultat technique | ECHEC | Échec définitif | #B91C1C | #FEE2E2 |
| Résultat technique | NON_REALISE | Non réalisé | #475569 | #F1F5F9 |
| Résultat technique | INTERROMPU | Interrompu | #92400E | #FEF3C7 |
| Situation financière | NON_FINALISE | Non finalisée | #475569 | #F1F5F9 |
| Situation financière | NON_FACTURABLE | Non facturable | #475569 | #F1F5F9 |
| Situation financière | A_REGLER | À régler | #92400E | #FEF3C7 |
| Situation financière | REGLE | Réglée | #047857 | #D1FAE5 |
| Situation financière | DETTE_ABANDONNEE | Dette abandonnée | #475569 | #F1F5F9 |
| Restitution (projection) | Absence | Non restitué | #475569 | #F1F5F9 |
| Restitution (projection) | Existence | Restitué | #1D4ED8 | #DBEAFE |
| Version devis | BROUILLON | Brouillon | #475569 | #F1F5F9 |
| Version devis | SOUMIS | Soumis | #1D4ED8 | #DBEAFE |
| Version devis | ACCEPTE | Accepté | #047857 | #D1FAE5 |
| Version devis | REFUSE | Refusé | #B91C1C | #FEE2E2 |
| Version devis | EXPIRE | Expiré | #92400E | #FEF3C7 |
| Version devis | REMPLACE | Remplacé | #475569 | #F1F5F9 |
| Intervention | PLANIFIEE | Planifiée | #475569 | #F1F5F9 |
| Intervention | EN_COURS | En cours | #1D4ED8 | #DBEAFE |
| Intervention | SUSPENDUE | Suspendue | #92400E | #FEF3C7 |
| Intervention | TERMINEE | Terminée | #475569 | #F1F5F9 |
| Intervention | ARRETEE | Arrêtée | #B91C1C | #FEE2E2 |
| Test | REUSSI | Réussi | #047857 | #D1FAE5 |
| Test | ECHOUE | Échoué | #B91C1C | #FEE2E2 |
| Abandon | EN_ATTENTE | En attente | #92400E | #FEF3C7 |
| Abandon | ABANDON_CONFIRME | Abandon confirmé | #475569 | #F1F5F9 |
| Abandon | NON_CONFIRME | Non confirmé | #475569 | #F1F5F9 |

Restitution : projection du fait historique, pas une nouvelle énumération. Aucun paiement partiel. NON_FINALISE ne signifie pas zéro dû ; NON_FACTURABLE représente une situation finalisée à zéro. Une intervention terminée n'est pas nécessairement un succès. La décision d'abandon ne clôture pas le dossier. Les projections devis et finance restent calculées, pas des colonnes autonomes. Les autres énumérations (types de mouvements, motifs, etc.) restent des libellés de données, pas des statuts de dossier. Les libellés et couleurs restent des propositions graphiques.


## 3. Typographie et identité
Geist pour interface (400/500/600/700), Geist Mono pour identifiants/références (tabular nums si montants). Fallback Arial / monospace. H1 32/700, page 24/600, section 20/600, carte 16/600, texte 14/400, label 13/500, secondaire 12/400. Hauteur de ligne 1,5. Logo clé historique recoloré en bleu ; [horizontal](assets-v2/logo-horizontal.svg), [wordmark](assets-v2/logo-wordmark.svg), [symbole](assets-v2/logo-symbol.svg), [sombre](assets-v2/logo-dark.svg). SVG texte non vectorisé, police locale si disponible. Pas de logo SGFRMHB ni slogan ancien dans nouvelle identité.
## 4. Système de composants et layout
[Design system v2](design-system-v2.md). Sidebar 256/72 px, header sticky 64px, drawer mobile ; groupes par rôle, actif visible et texte accessible en mode compact. Carte 12px, bouton 8px, champs 40–44px. SettingsDropdown, confirmation de déconnexion et notifications Sonner à l'intégration. Pas de nouveau lien métier ou endpoint.
## 5. Outils autorisés
Tailwind CSS v4, shadcn/ui, Base UI (CG-05) remplacent Bootstrap/React Bootstrap dans RepairWorkshop. Lucide, Sonner, Recharts, TanStack Table, React Hook Form, Zod, Motion et Fontsource (CG-06) retenus pour les usages documentés, ajout selon besoin réel ; versions et compatibilité à contrôler. Aucun changement React Router, Redux/thunks, Axios, Sanctum, API, MPD. 
## 6. Maquettes et recette
[27 maquettes v2](../05-ux-ui/mockups-v2/README.md), [8 variantes](../05-ux-ui/ux-finalization/variants-v2/README.md), [prototype autonome v0.8](../05-ux-ui/prototype-v0.8/README.md). Maquettes recolorées avec géométrie et données historiques conservées ; ne pas les prendre pour validation du nouveau drawer. 36 RUX à exécuter sur v0.8, contrôle dark/system, responsive et clavier à ajouter à RUX-35. Pas de clôture 5.9. [Registre CG](cg-decisions-v2.md). Les contraintes OFPPT originales restent documentées ; le projet simplifié est déclaré séparé, conformité du livrable académique hors de cette révision. Aucun changement métier, ni implémentation Laravel/React.
