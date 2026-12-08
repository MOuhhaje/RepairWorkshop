# RepairWorkshop — 02-Graphic-Design

Git commit: `d33fc6d9be4135cebc8e4e9c4604f85e2df85416`

Original source content, grouped for project import. Relative links in the original text refer to the original repository paths.

## Original file: `docs/02-design/assets/logo-dark.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-design/assets/logo-dark.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 355 88" role="img" aria-label="RepairFlow — logo sur fond sombre"><title>RepairFlow — logo sur fond sombre</title><rect width="355" height="88" rx="12" fill="#0F172A"/><g transform="translate(8 12)"><rect width="64" height="64" rx="15" fill="#1F6F5C"/><path d="M17 46 L34 29 M33 29 L29 20 L34 14 L38 23 L46 25 L51 17 Q55 31 44 36 L27 53 Q22 57 17 52 Q14 49 17 46Z" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="21" cy="49" r="1.9" fill="#FFFFFF"/></g><text x="84" y="57" font-family="Manrope, Arial, sans-serif" font-size="42" font-weight="700" fill="#FFFFFF">Repair<tspan fill="#6EE7B7">Flow</tspan></text></svg>
```


---

## Original file: `docs/02-design/assets/logo-horizontal.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-design/assets/logo-horizontal.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 355 88" role="img" aria-label="RepairFlow — logo horizontal"><title>RepairFlow — logo horizontal</title><g transform="translate(8 12)"><rect width="64" height="64" rx="15" fill="#1F6F5C"/><path d="M17 46 L34 29 M33 29 L29 20 L34 14 L38 23 L46 25 L51 17 Q55 31 44 36 L27 53 Q22 57 17 52 Q14 49 17 46Z" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="21" cy="49" r="1.9" fill="#FFFFFF"/></g><text x="84" y="57" font-family="Manrope, Arial, sans-serif" font-size="42" font-weight="700" fill="#0F172A">Repair<tspan fill="#1F6F5C">Flow</tspan></text></svg>
```


---

## Original file: `docs/02-design/assets/logo-symbol.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-design/assets/logo-symbol.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="RepairFlow — symbole"><title>RepairFlow — symbole</title><rect width="64" height="64" rx="15" fill="#1F6F5C"/><path d="M17 46 L34 29 M33 29 L29 20 L34 14 L38 23 L46 25 L51 17 Q55 31 44 36 L27 53 Q22 57 17 52 Q14 49 17 46Z" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="21" cy="49" r="1.9" fill="#FFFFFF"/></svg>
```


---

## Original file: `docs/02-design/assets/logo-wordmark.svg`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-design/assets/logo-wordmark.svg)

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 70" role="img" aria-label="RepairFlow — logotype"><title>RepairFlow — logotype</title><text x="5" y="50" font-family="Manrope, Arial, sans-serif" font-size="42" font-weight="700" fill="#0F172A">Repair<tspan fill="#1F6F5C">Flow</tspan></text></svg>
```


---

## Original file: `docs/02-design/charte-graphique.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-design/charte-graphique.md)

# Charte graphique — RepairFlow

**Version 1.1 — Proposition à valider · 8 décembre 2026**  
Mini-projet OFPPT M204/C12 — Gestion d'un atelier de réparation.

![Logo horizontal RepairFlow](assets/logo-horizontal.svg)

## 1. Direction artistique

RepairFlow est le nom commercial proposé pour RepairWorkshop, une application de gestion d'ateliers de réparation d'appareils électroniques. L'identité évoque fiabilité, précision technique, organisation et simplicité. Style : SaaS B2B moderne, minimaliste et fonctionnel.

Utilisateurs : gérant, réceptionniste, technicien, gestionnaire de stock et client authentifié, conformément au [référentiel métier](../02-requirements/08-business-policies.md).

Slogan proposé : **Réparez mieux. Gérez simplement.**

## 2. Palette

### 2.1 Couleurs principales

| Nom | Hex | Usage |
|---|---|---|
| Forest Green | `#1F6F5C` | Identité, boutons principaux, navigation active |
| Midnight Navy | `#0F172A` | Titres, structure, sidebar |
| Slate | `#334155` | Textes secondaires |
| Soft Mint | `#F6F9F8` | Fond général |
| Pure White | `#FFFFFF` | Surfaces, cartes, tableaux |
| Soft Border | `#DCE5E1` | Bordures décoratives et séparateurs |

Quatre couleurs de la palette initiale sont retenues. Les couleurs #0284C7, #10B981, #192421 et #F8FAFC ne font pas partie de la palette principale, pour éviter les redondances. Des variantes peuvent être utilisées dans le thème sombre.

Répartition indicative : 60 % surfaces neutres, 30 % structure et textes, 10 % accent vert. Les proportions ne sont pas des contraintes strictes.

### 2.2 Couleurs fonctionnelles

| Fonction | Texte / accent | Fond doux | Cas |
|---|---|---|---|
| Succès | `#047857` | `#D1FAE5` | Validation, confirmation |
| Avertissement | `#B45309` | `#FEF3C7` | Attente, stock faible |
| Danger | `#B91C1C` | `#FEE2E2` | Erreur, action destructive |
| Information | `#0369A1` | `#E0F2FE` | Traitement, information |
| Diagnostic | `#6D28D9` | `#F3E8FF` | Analyse technique |
| Neutre | `#475569` | `#F1F5F9` | Reçu, brouillon, archivé |
| Placeholder / texte neutre | `#64748B` | `#FFFFFF` | Indication de saisie |

Pour les avertissements sur fond doux, utiliser #92400E en texte. Ne pas utiliser les accents de statut comme couleurs de navigation.

### 2.3 Statuts métier : correspondance visuelle proposée

Synchronisation avec les [énumérations v0.14](../04-architecture/database-design/03-domaines-enumerations.md) et les [invariants métier](../03-uml/state-diagrams/02-invariants-et-arbitrages.md). Les dimensions restent indépendantes ; les couleurs ne changent aucun code, transition ou permission.

| Dimension | Code / source | Libellé | Texte | Fond |
|---|---|---|---|---|
| Avancement | RECU | Reçu | #475569 | #F1F5F9 |
| Avancement | ATTENTE_ACCORD_DIAGNOSTIC | Attente accord diagnostic | #92400E | #FEF3C7 |
| Avancement | DIAGNOSTIC | En diagnostic | #6D28D9 | #F3E8FF |
| Avancement | ATTENTE_DEVIS | Attente devis | #92400E | #FEF3C7 |
| Avancement | ATTENTE_DECISION | Attente décision | #92400E | #FEF3C7 |
| Avancement | ATTENTE_PIECES | Attente pièces | #92400E | #FEF3C7 |
| Avancement | PRET_TRAVAUX | Prêt pour travaux | #0369A1 | #E0F2FE |
| Avancement | EN_REPARATION | En réparation | #0369A1 | #E0F2FE |
| Avancement | SUSPENDU | Suspendu | #92400E | #FEF3C7 |
| Avancement | EN_TEST | En test | #6D28D9 | #F3E8FF |
| Avancement | A_RESTITUER | À restituer | #0369A1 | #E0F2FE |
| Avancement | ANNULE | Annulé | #B91C1C | #FEE2E2 |
| Avancement | CLOTURE | Clôturé | #1F6F5C | #E0F2E9 |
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
| Restitution (projection) | Existence | Restitué | #1F6F5C | #E0F2E9 |
| Version devis | BROUILLON | Brouillon | #475569 | #F1F5F9 |
| Version devis | SOUMIS | Soumis | #0369A1 | #E0F2FE |
| Version devis | ACCEPTE | Accepté | #047857 | #D1FAE5 |
| Version devis | REFUSE | Refusé | #B91C1C | #FEE2E2 |
| Version devis | EXPIRE | Expiré | #92400E | #FEF3C7 |
| Version devis | REMPLACE | Remplacé | #475569 | #F1F5F9 |
| Intervention | PLANIFIEE | Planifiée | #475569 | #F1F5F9 |
| Intervention | EN_COURS | En cours | #0369A1 | #E0F2FE |
| Intervention | SUSPENDUE | Suspendue | #92400E | #FEF3C7 |
| Intervention | TERMINEE | Terminée | #475569 | #F1F5F9 |
| Intervention | ARRETEE | Arrêtée | #B91C1C | #FEE2E2 |
| Test | REUSSI | Réussi | #047857 | #D1FAE5 |
| Test | ECHOUE | Échoué | #B91C1C | #FEE2E2 |
| Abandon | EN_ATTENTE | En attente | #92400E | #FEF3C7 |
| Abandon | ABANDON_CONFIRME | Abandon confirmé | #475569 | #F1F5F9 |
| Abandon | NON_CONFIRME | Non confirmé | #475569 | #F1F5F9 |

Restitution : projection du fait historique, pas une nouvelle énumération. Aucun paiement partiel. NON_FINALISE ne signifie pas zéro dû ; NON_FACTURABLE représente une situation finalisée à zéro. Une intervention terminée n'est pas nécessairement un succès. La décision d'abandon ne clôture pas le dossier. Les projections devis et finance restent calculées, pas des colonnes autonomes. Les autres énumérations (types de mouvements, motifs, etc.) restent des libellés de données, pas des statuts de dossier. Les libellés et couleurs restent des propositions graphiques.

## 3. Typographie

Police proposée : **[Manrope](https://fonts.google.com/specimen/Manrope)**, sans empattement, géométrique, moderne, adaptée aux interfaces techniques et à la lisibilité des tableaux. Fallback : Arial, sans-serif.

| Élément | Taille | Graisse |
|---|---:|---:|
| H1 | 32 px | 700 |
| H2 / titre de page | 24 px | 700 |
| H3 / section | 20 px | 600 |
| Titre de carte | 16 px | 600 |
| Texte courant | 14 px | 400 |
| Bouton | 14 px | 600 |
| Label | 13 px | 500 |
| Texte secondaire | 12 px | 400 |
| KPI | 32 px | 700 |

Graisses retenues : 400, 500, 600, 700. Une seule famille pour l'interface. Utiliser une hauteur de ligne de 1,5 pour le texte courant. Prévoir une police adaptée si une interface arabe est décidée ultérieurement.

## 4. Design system

### Boutons et formulaires

| Composant | Traitement |
|---|---|
| Primaire | Fond #1F6F5C, texte blanc, rayon 8 px |
| Secondaire | Fond blanc, texte #334155, bordure #64748B |
| Destructif | Fond #B91C1C, texte blanc, confirmation avant suppression |
| Désactivé | Fond #E2E8F0, texte #64748B, attribut disabled |
| Champ normal | Fond blanc, bordure #64748B, rayon 8 px |
| Champ en erreur | Bordure #B91C1C et message explicite |
| Focus | Contour visible #1F6F5C, épaisseur 2 px, décalage 2 px |
| Notification | Fond doux, icône et message textuel |

Exemples : « Intervention enregistrée avec succès. », « Stock de pièces insuffisant. », « Impossible de joindre le serveur. ». Les messages de refus doivent expliquer la règle métier et la solution possible. Le statut ne doit jamais être exprimé par la couleur seule.

### Dimensions et espacement

- Grille de 4 px : 4, 8, 12, 16, 24, 32, 48 px.
- Rayons : boutons et champs 8 px, cartes 12 px.
- Hauteur de champ : 42 px ; sidebar : 248 px ; navbar : 64 px (valeurs desktop indicatives).
- Animations : transitions de 150 à 250 ms ; respecter prefers-reduced-motion.
- Ombres légères : 0 2px 8px rgba(15, 23, 42, 0.06).
- Tableaux lisibles, en-têtes distincts, actions identifiables ; adaptation mobile à définir dans les maquettes.
- Prévoir les quatre états exigés : chargement (skeleton ou spinner), erreur (message et réessayer), vide (message et action appropriée), rempli (contenu normal).

### Iconographie

Bibliothèque proposée : [Lucide](https://lucide.dev/). Style linéaire homogène, 20 à 24 px.

| Fonction | Icône |
|---|---|
| Dashboard | layout-dashboard |
| Clients | users |
| Appareils | smartphone |
| Réparations | wrench |
| Pièces | package |
| Devis | file-text |
| Statistiques | chart-no-axes-combined |
| Paramètres | settings |
| Recherche | search |
| Filtres | list-filter |
| Notifications | bell |
| Déconnexion | log-out |

Les icônes informatives sont accompagnées d'un libellé accessible. Les assets sélectionnés seront importés depuis src/assets lors de l'intégration, conformément au cahier des charges.

## 5. Logo et identité de marque

Le nom combine Repair (activité de réparation) et Flow (fluidité du processus). Le symbole représente une clé stylisée dans un carré vert arrondi.

| Déclinaison | Aperçu | Fichier |
|---|---|---|
| Horizontale | ![Horizontal](assets/logo-horizontal.svg) | [SVG](assets/logo-horizontal.svg) |
| Textuelle | ![Wordmark](assets/logo-wordmark.svg) | [SVG](assets/logo-wordmark.svg) |
| Graphique | ![Symbole](assets/logo-symbol.svg) | [SVG](assets/logo-symbol.svg) |
| Sombre | ![Sombre](assets/logo-dark.svg) | [SVG](assets/logo-dark.svg) |

Le logotype s'utilise dans les documents et la navigation ; le symbole autonome dans le favicon et la sidebar réduite. Préserver une zone de protection d'au moins un quart de la largeur du symbole. Ne pas déformer, ajouter de dégradés ou d'effets 3D. Taille minimale indicative du symbole : 24 px. Prévoir une variante monochrome avant finalisation de la marque.

Les SVG sont des esquisses vectorielles basées sur la proposition initiale. Le texte utilise Manrope avec fallback Arial ; pour une diffusion finale indépendante des polices installées, convertir le logotype validé en tracés. La planche graphique générée initialement n'a pas pu être produite (erreur technique) ; elle n'est pas jointe.

## 6. Thèmes

| Token | Clair (prioritaire) | Sombre (facultatif) |
|---|---|---|
| Fond | #F6F9F8 | #0F172A |
| Surface | #FFFFFF | #1E293B |
| Texte principal | #0F172A | #F8FAFC |
| Texte secondaire | #334155 | #CBD5E1 |
| Bordure décorative | #DCE5E1 | #334155 |
| Action principale | #1F6F5C | #1F6F5C |
| Texte sur action | #FFFFFF | #FFFFFF |
| Accent informatif vert | #047857 | #6EE7B7 |

Le thème sombre n'est pas un engagement de périmètre. Les autres couleurs de statut devront être adaptées et contrôlées si le thème sombre est retenu.

## 7. Accessibilité

Contrastes calculés selon la formule WCAG (texte normal AA : au moins 4,5:1).

| Paire | Ratio |
|---|---:|
| Blanc / Forest Green | 6,02:1 |
| Blanc / Midnight Navy | 17,85:1 |
| Slate / blanc | 10,35:1 |
| Blanc / Danger | 6,47:1 |
| Blanc / Warning | 5,02:1 |
| Blanc / Information | 5,93:1 |
| Blanc / Success | 5,48:1 |

Les paires texte/fond des statuts ci-dessus ont un contraste calculé minimal de 4,84:1. Contrôle arithmétique des couleurs uniquement, pas audit WCAG complet.

Les bordures nécessaires à l'identification des champs doivent être suffisamment contrastées ; #DCE5E1 est réservé aux séparateurs décoratifs. Prévoir navigation clavier, focus visible, labels associés aux champs et libellés textuels des statuts. La conformité globale et les états interactifs devront être vérifiés sur les écrans réalisés.

## 8. Intégration et suite du projet

La charte prépare l'interface React + Bootstrap exigée par le cahier des charges. Les tokens pourront être centralisés en variables CSS et utilisés pour personnaliser les composants Bootstrap.

1. Valider cette charte et les propositions de nom, slogan, logo et typographie.
2. Finaliser la conception fonctionnelle et les exigences.
3. Finaliser les données, entités, relations et diagrammes UML.
4. Définir Redux, sélecteurs, actions, routes et architecture technique.
5. Produire les wireframes des écrans principaux.
6. Appliquer cette charte aux maquettes haute fidélité, puis au prototype.
7. Développer et tester l'application.

Le cahier des charges (section 4.1, page 2) exige les croquis des écrans principaux et l'arbre des composants avec les props. Ces éléments seront intégrés au document de conception de 3 à 6 pages après validation du périmètre. Aucun écran final ni développement n'est attesté par cette charte.

