# Stabilisation v0.9 — 10 décembre 2026

Base v0.8 36f31ad. Corrections de simulation et d'interface sur une version distincte. Aucun changement du MPD, OpenAPI v0.19, règle métier ou décision AT/FE/CG. Les choix techniques de simulation (jeton en mémoire par compte, conservation de l'ancienneté d'attente, refus d'écrasement d'une décision d'abandon plutôt que nouvelle procédure non validée, drawer inert + trap, menu details natif, focus rétabli, détail des dialogues) n'introduisent pas de nouveaux endpoints.

## Preuves exécutées
- 14 groupes historiques moteur rejoués + 10 groupes complémentaires : 24/24 réussis en environnement JavaScript isolé.
- 37 générations de vues HTML avec document simulé : chaînes produites sans exception ; non tests DOM.
- Syntaxe JS contrôlée. Tests complémentaires couvrent RUX03/04/05/06/09/10/11/12/13/16/21/23/24/25/26/29. Pas d'assimilation à une recette navigateur complète.
- Suite Playwright Chromium ciblée ajoutée (navigation, droits simulés, thèmes et drawer, D44, interventions, paiements, états, impression CSS et filtres), résultats distincts dans l'exécution QA. Aucun résultat de navigateur déclaré ici.

## Registre de traitement
| Anomalie | Traitement | Statut de clôture |
|---|---|---|
| A01 | Paramètre D44 existant | Ouvert |
| A02 | Ancienneté de file simulée ; lot fixe et sorties partielles non couvertes | Ouvert P0 |
| A03 | Garde D43 et recalcul existants, base complète absente | Ouvert P0 |
| A04 | Correction et dette couvertes par tests moteur supplémentaires ; rapprochement réel hors simulation | Ouvert P0 |
| A05 | Signalement et décision non écrasables, annulation après début testée | À recetter |
| A06 | Tests échoués et historique interventions visibles, reprise testée | À recetter |
| A07 | Version en lecture seule, expiration projetée | À recetter |
| A08 | CRUD minimal, tests supplémentaires appareil | À recetter |
| A09 | Filtres URL et focus préservé, pagination réelle absente | Ouvert |
| A10 | Verrou du dialogue, détails cible/montant/version/quantité, relecture | À recetter |
| A11 | Calcul exact fixture, tests retour/perte | À recetter |
| A12 | États génériques existants ; couverture non exhaustive | Ouvert |
| A13 | Tokens d'impression clairs | À recetter |
| A14/A16 | Drawer inert, trap clavier, fermeture et focus | À recetter |
| A15 | Dernier G testé avec deux comptes | À recetter |
| A17 | Restauration focus sur rerender, fallback titre | À recetter |
| A18 | Print light tokens | À recetter |
| A19 | Fallback police maintenu, Fontsource à intégration | Report proposé |
| A20 | Menu compte natif et thème/déconnexion | À recetter |
| A21 | Lien portail unique vers réparations/documents | À recetter |
| A22 | Correspondance codes/couleurs exacte selon charte | À recetter |

Les A16–22 restent des références d'écarts proposées ; aucune priorité nouvelle n'est imposée. Aucune anomalie déclarée close par seule lecture de code. Le plan RUX-01–36 reste intact. La suite navigateur est une couverture ciblée, pas un audit WCAG exhaustif. Le prototype n'est pas la future app ; les fonctionnalités non couvertes sont à conserver au backlog. Aucune nouvelle décision métier ni clôture de phase 5.9.
