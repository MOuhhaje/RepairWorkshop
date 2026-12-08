# DCU-07 — Finance et restitution — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/07-finance.puml) · [SVG](../use-case-diagrams/07-finance.svg)

## CU-28 — Enregistrer les frais réellement engagés

| Champ | Description |
| --- | --- |
| Objectif | Recenser frais réels admissibles d'échec/annulation après travaux. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Issue non réussie avec frais. |
| Préconditions | Gérant/réceptionniste ; historique des accords, dépenses et justificatifs accessible. Conditions communes applicables. |
| EF | EF-33 |
| CA | CA-33 |

**Scénario nominal**

1. Consulte diagnostic réalisé, coûts de sortie et exceptions.
2. Identifie dernier devis réellement accepté.
3. Enregistre frais effectivement engagés avec preuve et autorisation historique.
4. Exclut retours et perte non automatiquement imputable.
5. Contrôle doublons et plafond.
6. Enregistre frais admissibles.

**Scénarios alternatifs :** Aucun devis accepté : seul diagnostic réalisé accepté ; devis révisé refusé : plafond dernier accepté ; frais externes seulement si préautorisés selon politique.

**Exceptions :** Fictif, non justifié, non autorisé, doublon ou dépassement : refus/finalisation bloquée. Exceptions communes applicables.

**Postconditions :** Frais admissibles tracés, aucun transfert automatique de dépassement.

**Règles métier / contraintes :** RG39, RG40, RG41, RG47, RG53, RG67, RG70, RG71.

**Critères vérifiables :** 600 accepté, 850 refusé : 450 admissible si justifié, 650 bloqué ; sans devis accepté seulement diagnostic.

**Tests proposés :** T24, T25, T35, T55, T62, T63, T71.

**Précisions résiduelles :** Catégories exactes de frais et main-d'œuvre à préciser.

---

**Consolidation v0.11 :** D38/RG79 complétés par D38-A–F ; taux chiffrés et modalités résiduelles ouverts. D27 et D30 maintenus ; pas de forfait ou marge supplémentaire automatiquement imposés. INTERROMPU suit le parcours frais admissibles si travaux commencés.

## CU-29 — Finaliser ou rectifier le montant dû

| Champ | Description |
| --- | --- |
| Objectif | Calculer et figer la dette initiale finale. |
| Acteurs | Gérant, réceptionniste (personnel autorisé) |
| Priorité | M |
| Déclencheur | Fin technique, refus définitif ou annulation. |
| Préconditions | Gérant/réceptionniste autorisé ; issue connue ; données et justificatifs disponibles. Conditions communes applicables. |
| EF | EF-34 |
| CA | CA-34 |

**Scénario nominal**

1. Identifie issue.
2. Récupère montant/accords historiques.
3. AUX-15 calcule selon issue et dernier plafond accepté si applicable.
4. Vérifie frais/diagnostic/remise et absence de doublon.
5. Crée atomiquement la situation financière unique avec montant finalisé et date ; aucune instance avant cette étape.

**Scénarios alternatifs :** Succès : devis accepté ; sans devis accepté, diagnostic réalisé accepté seul ; échec/annulation après travaux : frais réels plafonnés ; avant diagnostic sans frais : zéro.

**Exceptions :** Issue inconnue, frais non justifiés, dépassement, dossier payé modifié directement. Exceptions communes applicables.

**Postconditions :** Dette exigible ou non facturable zéro ; aucun encaissement fictif.

**Règles métier / contraintes :** RG15, RG30, RG39, RG40, RG41, RG46, RG47, RG48, RG55, RG56, RG59, RG64, RG67.

**Critères vérifiables :** Refus initial après diagnostic 100 → 100 ; frais 650 plafond 600 bloqués ; annulation avant diagnostic sans frais → zéro.

**Tests proposés :** T24, T35, T36, T55, T62, T63, T72, T73.

**Précisions résiduelles :** Effet remises sur diagnostic et précision frais à fixer ; représentation technique de la preuve de rectification et concurrence à définir.

---

**Consolidation v0.11 :** D36/RG77 : avant première finalisation réussie aucune SituationFinanciere. Créer une seule instance atomiquement au montant calculé (y compris zéro), date et base historique conservées. Relance/concurrence ne duplique pas ; échec laisse absence. D37 : INTERROMPU est une issue connue distincte d'ECHEC, frais autorisés sous plafond si travaux commencés.

**Complément normatif v0.11 :** D40/RG81 — sous-parcours distinct préalable : gérant/réceptionniste constate fin explicite avant premier début, refus/expiration ou réparation non pertinente, motif et état admissibles ; système préserve issue établie sinon NON_REALISE, bloque décisions/travaux incompatibles, arrête planifiées, libère non-sorti inutile et trace ; finalisation normale ensuite. Après début arrêt définitif uniquement CU-42. D43/RG84 — sous-parcours de rectification (après première finalisation) : gérant actif sélectionne situation, saisit motif, preuves et base de recalcul ; système recontrôle absence de tout paiement historique, de restitution/clôture et admissibilité montant (issue, frais, plafond et accord), enregistre ancien/nouveau/date/auteur/preuves dans journal distinct, actualise même situation et solde atomiquement ; zéro/positif admis. Refus si réceptionniste, paiement même corrigé, restitution, clôture, preuves insuffisantes, calcul non conforme ou conflit. Aucun second objet ni CorrectionPaiement. Après paiement seules corrections CU-31 selon D29. D45 : taux chiffrés, représentation du temps et preuves, dépenses avant début et pertes non atelier ouverts.

## CU-30 — Enregistrer un paiement intégral en espèces

| Champ | Description |
| --- | --- |
| Objectif | Enregistrer règlement intégral en espèces réellement reçu. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Remise des espèces. |
| Préconditions | Gérant/réceptionniste ; dette positive finalisée/exigible ; aucun encaissement valide concurrent. Conditions communes applicables. |
| EF | EF-21 |
| CA | CA-21 |

**Scénario nominal**

1. Ouvre dossier.
2. Affiche solde dû.
3. Confirme espèces effectivement reçues pour montant exact dû.
4. AUX-16 vérifie montant, mode, unicité.
5. Enregistre transaction datée et auteur.
6. Actualise situation financière.
7. Reçu disponible CU-35.

**Scénarios alternatifs :** Après correction, nouvel encaissement uniquement si dette maintenue et exigible.

**Exceptions :** Partiel, acompte, carte/virement, zéro, excédent, doublon ou conflit : refus. Exceptions communes applicables.

**Postconditions :** Encaissement valide unique et situation payée ; trace conservée.

**Règles métier / contraintes :** RG27, RG28, RG29, RG30, RG31, RG45, RG56, RG59, RG60, RG69.

**Critères vérifiables :** 850 dû : 850 espèces seulement, aucun doublon ; dette nulle interdit nouvel encaissement.

**Tests proposés :** T03, T04, T19, T30, T38, T64.

**Précisions résiduelles :** Traitement de monnaie rendue hors saisie du montant net exact.

---

**Consolidation v0.11 :** D36/RG77 : situation financière existante avec montant finalisé positif obligatoire ; absence n'est pas zéro et bloque l'encaissement.

**Complément normatif v0.11 :** D43/RG84 : consulter solde courant avant remise, recontrôler montant et concurrence rectification à l'écriture ; refus montant périmé, rapprochement physique à définir.

## CU-31 — Corriger un paiement ou enregistrer un remboursement intégral

| Champ | Description |
| --- | --- |
| Objectif | Corriger erreur ou rembourser intégralement avec décision de dette explicite. |
| Acteurs | Gérant |
| Priorité | M |
| Déclencheur | Erreur d'encaissement ou remboursement autorisé. |
| Préconditions | Gérant ; original existant ; pas de correction incompatible ; motif explicite. Conditions communes applicables. |
| EF | EF-22, EF-43 |
| CA | CA-22, CA-43 |

**Scénario nominal**

1. Sélectionne original.
2. Choisit correction fictive ou remboursement réel.
3. Saisit motif et décision de dette.
4. Système vérifie montant/absence double correction.
5. Pour remboursement confirme remise effective de totalité espèces.
6. Enregistre correction liée et recalcule net/dette.
7. Préserve restitution/clôture historique.

**Scénarios alternatifs :** AUX-18 annulation fictive : aucune sortie d'espèces, dette maintenue. AUX-19 remboursement réel : dette maintenue ou abandon intégral explicitement motivé.

**Exceptions :** Réceptionniste, remboursement partiel, motif absent, annulation masquant argent reçu, double correction/concurrence. Exceptions communes applicables.

**Postconditions :** Original/correction conservés ; net et dette cohérents ; aucun cycle technique rouvert.

**Règles métier / contraintes :** RG13, RG31, RG33, RG60, RG61, RG69.

**Critères vérifiables :** 850 fictif annulé : net 0 dette 850 ; 850 réel remboursé : net 0, dette 850 ou 0 selon décision ; second remboursement refusé.

**Tests proposés :** T39, T40, T54, T64, T65.

**Précisions résiduelles :** Catégories de motifs et justificatifs à définir.

---

**Complément normatif v0.11 :** D43/RG84 : correction de paiement ne permet jamais de rectifier montant finalisé, même après annulation fictive ou remboursement.

## CU-32 — Consulter l'historique des corrections financières

| Champ | Description |
| --- | --- |
| Objectif | Consulter historique financier et situation de dette. |
| Acteurs | Gérant, réceptionniste en lecture |
| Priorité | M |
| Déclencheur | Ouverture détail financier. |
| Préconditions | Gérant ou réceptionniste en lecture ; ressource autorisée. Conditions communes applicables. |
| EF | EF-43 |
| CA | CA-43 |

**Scénario nominal**

1. Sélectionne dossier.
2. Récupère original et corrections.
3. Affiche type, montant, motif, auteur/date et décision de dette.
4. Présente net et solde exigible.
5. Permet vérifier calcul.

**Scénarios alternatifs :** Sans paiement/correction ; dossier restitué corrigé après clôture.

**Exceptions :** Accès interdit, données incohérentes ou erreur réseau. Exceptions communes applicables.

**Postconditions :** Lecture seule ; aucune dette modifiée.

**Règles métier / contraintes :** RG33, RG60, RG61, RG69.

**Critères vérifiables :** Remboursement intégral et décision dette lisibles ; historique restitution préservé.

**Tests proposés :** T40, T64, T65.

**Précisions résiduelles :** Champs de lecture à détailler.

---

**Complément normatif v0.11 :** D43/RG84 : présenter distinctement rectifications de montant (ancien/nouveau, auteur, date, motif, preuve selon droits) et corrections de paiement ; aucun droit d'écriture supplémentaire.

## CU-33 — Restituer un appareil et clôturer son dossier

| Champ | Description |
| --- | --- |
| Objectif | Restituer physiquement et clôturer le dossier. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Récupération par client. |
| Préconditions | Gérant/réceptionniste ; dossier ouvert à restituer, issue connue, montant finalisé ; succès exige tests réussis ; dette réglée ou nulle. Conditions communes applicables. |
| EF | EF-15, EF-23, EF-35, EF-39 |
| CA | CA-15, CA-23, CA-35, CA-39 |

**Scénario nominal**

1. Ouvre dossier.
2. AUX-17 contrôle issue, tests si succès, paiement/solde et droits.
3. Identifie réserves restantes.
4. Libère via CU-22 si nécessaire.
5. Confirme remise réelle de l'appareil.
6. Enregistre date/auteur et clôture sans changer issue.

**Scénarios alternatifs :** Échec/refus/annulation avec solde réglé ; zéro dû sans paiement ; abandon décidé par gérant puis récupération ; aucune réserve restante.

**Exceptions :** Dette due non réglée, succès sans tests, issue inconnue, déjà restitué ou transition interdite. Exceptions communes applicables.

**Postconditions :** Restitué et clôturé ; historique technique intact ; aucune réserve inutile ; correction financière séparée possible.

**Règles métier / contraintes :** RG12, RG13, RG32, RG34, RG35, RG36, RG38, RG46, RG48, RG51, RG59, RG64, RG69, RG72.

**Critères vérifiables :** Échec réglé restitue sans devenir succès ; zéro dû sans transaction ; succès non payé refusé ; réceptionniste restitue abandon sous conditions.

**Tests proposés :** T05, T20, T31, T36, T37, T65, T68, T73.

**Précisions résiduelles :** Procédure physique de remise à préciser.

**Consolidation v0.11 :** D36/D37/RG77–78 : situation financière existante, solde exigible nul et issue connue obligatoires. INTERROMPU admissible sous autres conditions ; absence de situation bloque restitution même si aucun paiement n'est présent.

**Complément normatif v0.11 :** D43/D44/RG84,RG86 : contrôler tous tests requis si succès ; recontrôler solde courant contre rectification concurrente avant remise et écriture ; aucune rectification après restitution/clôture.


**Consolidation normative v0.15 :** D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. Frais de main-d’œuvre = minutes effectives × taux horaire historique autorisé / 60 ; pièces nettes au coût historique, retours et pertes atelier exclus. Pas de seconde remise automatique ; dernier devis effectivement accepté comme plafond, dépassement bloquant. Sans devis accepté seul diagnostic réalisé accepté. D43 inchangée. [D38](../../04-architecture/backend-design/06-arbitrages-D38.md).
