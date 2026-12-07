# Décisions et règles métier — v0.5

Référentiel courant — 7 décembre 2026. D01–D23 validées. Les conventions d'implémentation et détails non explicitement arbitrés sont signalés comme propositions ; voir 07-mvp-scope.md. Les documents v0.3 et les commits v0.4 restent historiques.

## Décisions validées

| ID | Décision |
| --- | --- |
| D01 | Tous les appareils électroniques. |
| D02 | Gérant, réceptionniste, technicien et gestionnaire de stock. |
| D03 | Acceptation du devis par le client obligatoire avant réparation. |
| D04 | Gestion du stock de pièces. |
| D05 | Espace client authentifié. |
| D06 | Paiement intégral en une fois, sans acompte ni paiement partiel. |
| D07 | Diagnostic payant, même sans réparation. |
| D08 | En cas d'échec de réparation, facturation des frais réellement engagés. |
| D09 | Modification du devis accepté : nouvelle version et nouvelle acceptation obligatoires. |
| D10 | Affectation des techniciens par le gérant et le réceptionniste. |
| D11 | Décrémentation du stock à la sortie effective des pièces, jamais à la seule acceptation du devis. |
| D12 | Inscription autonome du client. |
| D13 | Paiement sur place enregistré par le personnel ; pas de paiement en ligne. |
| D14 | API Laravel. |
| D15 | O01 — Tarif du diagnostic configurable par catégorie, accepté avant diagnostic et inclus dans le devis. |
| D16 | O02 — Frais réels justifiés et autorisés en cas d'échec, diagnostic compris, plafonnés au devis accepté. |
| D17 | O03 — Restitution après règlement intégral des frais dus ; restitution sans paiement lorsque le montant est nul. |
| D18 | O04 — Espèces uniquement ; annulation et remboursement intégral réservés au gérant. |
| D19 | O05 — Réservation des pièces après acceptation du devis, sortie effective et valorisation CUMP. |
| D20 | O06 — Inscription autonome avec vérification e-mail ; aucun rattachement aux anciennes fiches ou anciens dossiers dans le MVP. |
| D21 | O07 — Versionnement, nouvelle acceptation et validité configurable de 15 jours par défaut. |
| D22 | O08 — MAD, deux décimales, remises par gérant, devis et reçus, sans calcul automatique de TVA. |
| D23 | O09 — Un rôle par utilisateur et matrice des permissions validée. |

## Règles consolidées

| ID | Règle |
| --- | --- |
| RG01 | Chaque utilisateur possède une adresse e-mail unique. |
| RG02 | Un utilisateur possède un seul rôle ; les droits sont limités par la matrice de permissions et la ressource (D23). |
| RG03 | Un utilisateur désactivé ne peut pas se connecter. |
| RG04 | Un client ne peut accéder qu'à ses propres données. |
| RG05 | Un client possédant un historique de réparation ne peut pas être supprimé définitivement. |
| RG06 | Chaque appareil appartient à un client. |
| RG07 | Chaque dossier concerne un seul appareil. |
| RG08 | Un appareil peut avoir plusieurs réparations successives, mais un seul dossier actif à la fois. |
| RG09 | Une réparation nécessite un technicien affecté par le gérant ou le réceptionniste (D10). |
| RG10 | Le diagnostic requiert l'accord préalable du client sur son tarif ; le diagnostic réalisé précède la soumission du devis (D15). |
| RG11 | Le démarrage ou la reprise des travaux concernés exige le devis en vigueur accepté dans sa période de validité ; une version expirée non acceptée ne peut être acceptée (D03,D09,D21). |
| RG12 | Une réparation ne peut être déclarée réussie sans validation des tests techniques. |
| RG13 | Un dossier clôturé ne peut plus être modifié directement. |
| RG14 | Chaque devis est associé à un dossier de réparation. |
| RG15 | Total du devis = diagnostic accepté + pièces + main-d'œuvre et autres lignes autorisées − remises autorisées ; diagnostic inclus une seule fois, montants MAD à deux décimales, sans calcul TVA (D15,D22). |
| RG16 | Les prix sont positifs ou nuls ; les quantités sont des entiers strictement positifs. |
| RG17 | Seul le client concerné peut accepter ou refuser son devis. |
| RG18 | Un devis accepté est immuable ; sa modification requiert une nouvelle version et une nouvelle acceptation. Les travaux concernés sont suspendus jusqu'à réacceptation (D09,D21). |
| RG19 | Un seul devis en vigueur par dossier ; les versions, dates et décisions antérieures sont conservées. Un devis payé ne se modifie pas directement. |
| RG20 | Chaque pièce possède une référence unique. |
| RG21 | Le stock physique, le stock réservé et le stock disponible ne peuvent être négatifs ; réservé ≤ physique et disponible = physique − réservé (D19). |
| RG22 | Une réservation ne dépasse pas le disponible ; une sortie liée à une réparation ne dépasse pas la quantité réservée restante ni le physique, sous contrôle atomique. |
| RG23 | Toute sortie pour réparation est liée à la réservation, au dossier et à l'intervention concernée ; sortie et consommation réelle sont distinctes (D11,D19). |
| RG24 | Chaque mouvement conserve sa date, sa quantité et son responsable. |
| RG25 | Une alerte est déclenchée lorsque le stock atteint ou descend sous le seuil minimal. |
| RG26 | Une pièce ayant un historique de mouvements ne peut pas être supprimée définitivement. |
| RG27 | Chaque paiement est associé à un dossier de réparation. |
| RG28 | Le montant d'un paiement est strictement positif. |
| RG29 | Les acomptes et paiements partiels sont interdits. |
| RG30 | Un paiement en espèces correspond exactement au montant final dû (diagnostic, devis accepté ou frais réels plafonnés) ; aucun paiement fictif pour montant nul (D06,D15–D18). |
| RG31 | Un dossier payant ne peut posséder qu'un seul paiement valide. |
| RG32 | Après succès, restitution seulement si tests validés et montant dû intégralement réglé, ou montant nul (D17). |
| RG33 | Seul le gérant peut annuler un encaissement erroné ou enregistrer un remboursement intégral effectif ; conserver l'original, motif, montant, date et auteur ; aucune suppression ni double correction (D18). |
| RG34 | Tout changement de statut respecte les transitions autorisées. |
| RG35 | Une réparation annulée ne peut pas être poursuivie directement. |
| RG36 | Tout changement de statut est traçable. |
| RG37 | Si les pièces indispensables ne peuvent être réservées après acceptation, le dossier attend les pièces ; une reprise nécessite les pièces requises sorties ou réservées pour le dossier selon son étape. |
| RG38 | La restitution est enregistrée avec sa date et son responsable. |
| RG39 | Tarif du diagnostic configuré par catégorie, communiqué et accepté avant diagnostic ; valeur historique conservée ; facturable une fois réalisé même sans réparation ; inclus dans le devis (D15). |
| RG40 | En cas d'échec, seuls frais effectivement engagés, justifiés et préalablement autorisés, diagnostic compris, sont facturables, plafonnés au devis accepté applicable (D16). |
| RG41 | Aucun coût compté deux fois, notamment le diagnostic ; une pièce retournée non consommée n'est pas facturable. |
| RG42 | L'acceptation du devis déclenche la réservation selon disponibilité, sans diminution du physique ; seule la sortie effective diminue le physique et consomme la réservation correspondante (D19). |
| RG43 | L'inscription autonome crée seulement un compte de rôle client unique ; vérification e-mail obligatoire avant accès à l'espace client (D20,D23). |
| RG44 | Aucun rattachement, fusion ou récupération d'une ancienne fiche ou de ses dossiers par un nouveau compte dans le MVP, même si e-mail ou téléphone concordent (D20). |
| RG45 | Encaissement en espèces uniquement, sur place, enregistré par gérant ou réceptionniste ; aucun paiement bancaire, carte ou virement (D18). |
| RG46 | Résultat technique, restitution, avancement et état financier restent distincts ; un échec restitué n'est pas un succès. |
| RG47 | Frais non justifiés, non autorisés, non engagés, ou dépassant le plafond applicable ne peuvent être imputés au client ; le dépassement bloque la finalisation jusqu'à correction conforme (D16). |
| RG48 | Après refus, annulation ou échec, restitution possible avec résultat technique conservé, montant dû intégralement réglé ou nul ; un diagnostic non réalisé sans autres frais autorisés ne donne lieu à aucun paiement (D17). |
| RG49 | Le gérant configure le tarif par catégorie ; le dossier conserve le tarif et la preuve de l'accord préalable ; une modification de tarif ne change pas l'accord historique (D15). |
| RG50 | Après acceptation, réserver atomiquement les quantités requises disponibles par référence ; si insuffisance, aucune réservation partielle dans le MVP (convention proposée), dossier en attente ; nouvelle tentative possible (D19). |
| RG51 | Une réservation est liée au dossier et à la version du devis ; annulation, abandon validé, remplacement ou clôture libèrent les quantités réservées non sorties. Après remplacement, réserver à nouveau sur la version acceptée (convention proposée). |
| RG52 | Le retour d'une pièce non consommée réintègre le physique à partir de la sortie d'origine, sans dépasser la quantité sortie non consommée/non retournée ; aucune réservation recréée automatiquement. |
| RG53 | Les entrées valorisent le stock par CUMP ; la sortie conserve son coût unitaire historique ; le retour reprend le coût de sortie. Une réservation n'affecte pas le CUMP. Précision interne et arrondi à fixer en architecture. |
| RG54 | Tout devis soumis enregistre une date d'expiration calculée à partir de sa durée configurable (15 jours par défaut) ; seules les versions en vigueur, soumises et non expirées peuvent être acceptées. Une acceptation valide reste valable pour les travaux convenus. |
| RG55 | Seul le gérant applique une remise ; après acceptation, toute remise exige une nouvelle version et un nouvel accord. Le total ne peut être négatif ; la remise ne supprime pas le diagnostic dû en cas de refus/échec sans politique explicite. |
| RG56 | Montants client en MAD, deux décimales ; aucun calcul automatique de TVA dans le MVP. Les devis et reçus sont imprimables ; le reçu est un document interne, non une garantie de conformité fiscale. |
| RG57 | Une inscription publique vérifie l'e-mail avant accès aux données métier ; un e-mail de compte déjà utilisé ne crée pas un deuxième compte ; aucune ancienne fiche n'est automatiquement liée. |
| RG58 | Les comptes internes sont gérés par le gérant ; technicien limité aux dossiers affectés, stock limité aux données nécessaires aux pièces, client limité à ses propres ressources ; aucune exception pour l'accord du devis. |
| RG59 | Un dossier au montant nul a un état financier non facturable/soldé sans encaissement ; aucune transaction de 0 DH n'est enregistrée. |
| RG60 | Annulation d'une erreur d'enregistrement et remboursement réel sont distincts ; remboursement en espèces intégral, unique, enregistré après remise effective ; annulation ne doit pas effacer un encaissement réel non remboursé. Une nouvelle perception n'est possible que si une dette reste exigible. |
| RG61 | Après remboursement ou correction, le solde exigible est recalculé à partir de la dette corrigée et des encaissements nets ; un dossier déjà restitué reste historiquement restitué. Procédure de correction après clôture à préciser. |
| RG62 | Le gérant ou réceptionniste peut clôturer un dossier abandonné uniquement selon procédure autorisée ; aucune destruction/revente ni suppression automatique ; jusqu'à décision le dossier reste ouvert. |

## Processus cible

```mermaid
flowchart TD
 A[Réception et affectation] --> B[Tarif diagnostic annoncé]
 B --> C{Accord préalable ?}
 C -->|Non| Z[Fin sans diagnostic]
 C -->|Oui| D[Diagnostic réalisé]
 D --> E[Devis avec diagnostic inclus et échéance]
 E --> F{Acceptation valide ?}
 F -->|Refus définitif| G[Diagnostic dû]
 F -->|Révision ou expiration| E
 F -->|Oui| H{Réservation possible ?}
 H -->|Non| I[Attente pièces]
 I --> H
 H -->|Oui| J[Réservation sans sortie physique]
 J --> K[Sortie effective et intervention]
 K --> L{Tests réussis ?}
 L -->|Oui| M[Total devis accepté]
 L -->|Échec définitif| N[Frais réels autorisés plafonnés]
 L -->|Reprise autorisée| K
 G --> P{Montant dû positif ?}
 M --> P
 N --> P
 Z --> P
 P -->|Oui| Q[Encaissement intégral en espèces]
 P -->|Non| R[Restitution et clôture]
 Q --> R
```

En cas de version révisée, suspendre les travaux concernés, conserver les frais et sorties historiques, libérer les réservations non sorties selon convention et réserver sur la version nouvellement acceptée. Le plafond applicable aux dépenses déjà autorisées après révision/refus nécessite une précision métier. Annulation/abandon : conserver le résultat et libérer les réservations non nécessaires ; appareil abandonné sans décision reste ouvert.

## Modèle d'états proposé

- Avancement : réception, accord diagnostic, diagnostic, attente devis, accepté, attente pièces, intervention, tests, fin technique, clôture.
- Résultat technique : non déterminé, succès, échec, non réalisé.
- Devis : brouillon, soumis, accepté, refusé, expiré, remplacé ; expiration seulement pour une version encore en attente d'accord.
- Situation financière : non payé, payé, non facturable (zéro dû), à recalculer après correction. Transactions : encaissement, annulation d'erreur, remboursement intégral effectif ; historiques indépendants.
- Restitution : non restitué, restitué, avec date et responsable.

Voir [politique métier et permissions](08-business-policies.md) et [périmètre](07-mvp-scope.md).
