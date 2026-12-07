# Décisions et règles métier — v0.4

Référentiel courant, 7 décembre 2026. Remplace les passages concernés de v0.3, qui reste un historique. Les décisions D01–D14 sont validées ; règles dérivées et détails non explicitement décidés restent proposés. D14 est une décision technique.

## Décisions

| ID | Décision validée |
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

## Catalogue consolidé

| ID | Règle |
| --- | --- |
| RG01 | Chaque utilisateur possède une adresse e-mail unique. |
| RG02 | Chaque utilisateur ne peut effectuer que les opérations autorisées par son rôle. |
| RG03 | Un utilisateur désactivé ne peut pas se connecter. |
| RG04 | Un client ne peut accéder qu'à ses propres données. |
| RG05 | Un client possédant un historique de réparation ne peut pas être supprimé définitivement. |
| RG06 | Chaque appareil appartient à un client. |
| RG07 | Chaque dossier concerne un seul appareil. |
| RG08 | Un appareil peut avoir plusieurs réparations successives, mais un seul dossier actif à la fois. |
| RG09 | Une réparation nécessite un technicien affecté par le gérant ou le réceptionniste (D10). |
| RG10 | Un diagnostic doit être réalisé avant la soumission du devis. |
| RG11 | Le démarrage ou la reprise des travaux concernés par un devis révisé exige l'acceptation du devis en vigueur par le client (D03, D09). |
| RG12 | Une réparation ne peut être déclarée réussie sans validation des tests techniques. |
| RG13 | Un dossier clôturé ne peut plus être modifié directement. |
| RG14 | Chaque devis est associé à un dossier de réparation. |
| RG15 | Le devis calcule les lignes de pièces et de main-d’œuvre ; le diagnostic payant est présenté distinctement. L'inclusion de son prix dans le forfait et les taxes/remises restent à arbitrer (D07). |
| RG16 | Les prix sont positifs ou nuls ; les quantités sont des entiers strictement positifs. |
| RG17 | Seul le client concerné peut accepter ou refuser son devis. |
| RG18 | Un devis accepté est immuable ; toute modification nécessite une nouvelle version et une nouvelle acceptation (D09). Les travaux concernés sont suspendus jusqu'à cette acceptation ; modalités d'abandon à préciser. |
| RG19 | Un seul devis en vigueur par dossier ; les versions et décisions antérieures sont conservées. |
| RG20 | Chaque pièce possède une référence unique. |
| RG21 | Le stock disponible ne peut jamais être négatif. |
| RG22 | Une sortie ne peut pas dépasser la quantité disponible. |
| RG23 | Toute sortie de pièce destinée à une réparation est liée à une intervention ou à son dossier et traçable ; la consommation réelle est distinguée de la sortie (D11). Le mécanisme exact de liaison reste à préciser. |
| RG24 | Chaque mouvement conserve sa date, sa quantité et son responsable. |
| RG25 | Une alerte est déclenchée lorsque le stock atteint ou descend sous le seuil minimal. |
| RG26 | Une pièce ayant un historique de mouvements ne peut pas être supprimée définitivement. |
| RG27 | Chaque paiement est associé à un dossier de réparation. |
| RG28 | Le montant d'un paiement est strictement positif. |
| RG29 | Les acomptes et paiements partiels sont interdits. |
| RG30 | Le paiement correspond exactement au montant final dû (diagnostic, réparation ou frais d'échec selon le cas), jamais automatiquement au devis en cas d'échec (D06–D08). |
| RG31 | Un dossier payant ne peut posséder qu'un seul paiement valide. |
| RG32 | Un appareil réparé ne peut être restitué qu'après validation technique et paiement intégral du montant dû. La restitution sans réparation suit RG48. |
| RG33 | L'annulation d'un paiement conserve une trace de l'opération. |
| RG34 | Tout changement de statut respecte les transitions autorisées. |
| RG35 | Une réparation annulée ne peut pas être poursuivie directement. |
| RG36 | Tout changement de statut est traçable. |
| RG37 | Les pièces indispensables indisponibles entraînent une attente de pièces ; la reprise exige la disponibilité des pièces nécessaires. La réservation éventuelle est à préciser. |
| RG38 | La restitution est enregistrée avec sa date et son responsable. |
| RG39 | Tout diagnostic réalisé est payant même si le devis est refusé ou la réparation impossible (D07). Tarif et moment d'exigibilité à préciser. |
| RG40 | En cas d'échec, seuls les frais réellement engagés sont facturés selon D08 ; chaque ligne de frais doit être justifiée et rattachée au dossier. Les catégories facturables et leur plafond restent ouverts. |
| RG41 | Le montant final distingue le diagnostic et les frais applicables ; le même coût ne peut être compté deux fois. Convention proposée à valider. |
| RG42 | Le stock diminue à la sortie effective, jamais lors du seul devis accepté (D11). Les retours de pièces non utilisées sont tracés séparément si autorisés. |
| RG43 | L'inscription publique crée exclusivement un compte client (D12) ; aucun rôle interne ne peut être choisi ou injecté par le client. |
| RG44 | Le rattachement d'un compte client à une fiche existante ou à un dossier doit être vérifié ; une simple connaissance de l'identifiant ne suffit pas. Procédure proposée à préciser. |
| RG45 | Le paiement est réalisé sur place et enregistré par le gérant ou le réceptionniste (D13 ; rôles proposés) ; aucune transaction bancaire en ligne n'est initiée par l'application. |
| RG46 | Le résultat technique (succès, échec, non réalisé), la restitution et l'état du paiement sont distincts ; la restitution ne transforme pas un échec en succès. Proposition de conception. |
| RG47 | Une ligne de frais non justifiée ou non autorisée par la politique tarifaire applicable ne peut être ajoutée au montant dû. Les modalités d'information et d'accord du client restent ouvertes. |
| RG48 | La restitution après refus ou échec doit permettre de clôturer le dossier sans le déclarer réparé. Le paiement intégral des frais dus avant restitution est une proposition à valider, ainsi que les exceptions et l'absence de diagnostic réalisé. |

## Processus cible actualisé

```mermaid
flowchart TD
 A[Réception et affectation] --> B[Diagnostic payant]
 B --> C[Devis soumis]
 C --> D{Accepté ?}
 D -->|Non| E[Réviser ou renoncer]
 E -->|Réviser| C
 E -->|Renoncer| F[Montant final diagnostic et frais applicables]
 D -->|Oui| G{Pièces nécessaires disponibles ?}
 G -->|Non| H[Attente]
 H --> G
 G -->|Oui| I[Sortie effective des pièces puis réparation]
 I --> J{Tests réussis ?}
 J -->|Oui| K[Montant final selon devis accepté]
 J -->|Non et échec définitif| L[Diagnostic et frais réels justifiés]
 J -->|Reprise autorisée| I
 L --> M[Paiement intégral sur place]
 F --> M
 K --> M
 M --> N[Restitution et clôture selon issue]
```

En cas de changement du devis accepté : suspendre les travaux concernés, créer une nouvelle version et attendre l'acceptation. Le diagramme représente une politique proposée de restitution après règlement ; les cas d'échec et de refus nécessitent validation de ses exceptions.

### États distincts (proposition)
- Avancement : réception, diagnostic, attente devis, approuvé, attente pièces, intervention, tests, fin technique, clôture.
- Résultat technique : non déterminé, succès, échec, non réalisé.
- Devis : brouillon, soumis, accepté, refusé, remplacé.
- Paiement : non payé, payé ; annulation tracée. Aucun paiement partiel.
- Restitution : non restitué, restitué ; conserver date et responsable. Un dossier échoué restitué n'est pas une réussite.

La modélisation exacte des statuts et des transitions sera réalisée en phase UML.
