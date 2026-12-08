# DCU-04 — Devis — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/04-devis.puml) · [SVG](../use-case-diagrams/04-devis.svg)

## CU-13 — Établir un devis

| Champ | Description |
| --- | --- |
| Objectif | Établir un devis calculé. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Après diagnostic, demande de devis. |
| Préconditions | Gérant/réceptionniste ; dossier ouvert diagnostiqué, montant historique. Conditions communes applicables. |
| EF | EF-10, EF-32 |
| CA | CA-10, CA-32 |

**Scénario nominal**

1. Sélectionne dossier.
2. Système reprend diagnostic une fois.
3. Acteur ajoute pièces, quantités et prestations.
4. AUX-06 valide et calcule total.
5. Enregistre brouillon.

**Scénarios alternatifs :** Aucune pièce ; modification brouillon ; remise gérant CU-19.

**Exceptions :** Diagnostic absent, prix négatif, quantité non entière/positive, remise non autorisée, total négatif. Exceptions communes applicables.

**Postconditions :** Brouillon calculé sans réservation, paiement ou travaux.

**Règles métier / contraintes :** RG14, RG15, RG16, RG19, RG39, RG41, RG55, RG56.

**Critères vérifiables :** 100 + 350 + 150 = 600 MAD ; diagnostic une fois ; prix/quantités invalides refusés.

**Tests proposés :** T12, T45.

**Précisions résiduelles :** Format remise à préciser.

---

**Consolidation v0.11 :** D34/RG75 : créer le devis logique uniquement s'il n'existe pas ; sinon travailler dans la version modifiable ou CU-17. Un devis possède au moins une version ; diagnostic unique.

## CU-14 — Soumettre un devis

| Champ | Description |
| --- | --- |
| Objectif | Soumettre le devis valide au propriétaire. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Demande de soumission. |
| Préconditions | Gérant/réceptionniste ; devis brouillon valide et en vigueur ; diagnostic réalisé. Conditions communes applicables. |
| EF | EF-11, EF-15, EF-41 |
| CA | CA-11, CA-15, CA-41 |

**Scénario nominal**

1. Sélectionne version.
2. Système valide contenu et état.
3. AUX-07 fixe échéance serveur selon durée.
4. Marque soumis et trace.
5. Rend visible au client propriétaire.

**Scénarios alternatifs :** Durée configurée différente de 15 jours ; notification facultative CU-39.

**Exceptions :** Version obsolète, contenu invalide, diagnostic absent, clôture. Exceptions communes applicables.

**Postconditions :** Devis soumis avec échéance figée ; décision attendue.

**Règles métier / contraintes :** RG10, RG14, RG19, RG34, RG36, RG54.

**Critères vérifiables :** Date d'expiration fixée et non modifiée par changement de configuration.

**Tests proposés :** T44, T56.

**Précisions résiduelles :** Convention de fuseau/instant à définir.

---

**Complément normatif v0.11 :** D41/RG82 : figer contenu commercial dès soumission ainsi que date/échéance ; modification ultérieure impose nouvelle version, même avant décision.

## CU-15 — Accepter un devis

| Champ | Description |
| --- | --- |
| Objectif | Autoriser travaux et déclencher réservation complète. |
| Acteurs | Client |
| Priorité | M |
| Déclencheur | Confirmation d'acceptation. |
| Préconditions | Client propriétaire vérifié ; version soumise, en vigueur, non expirée ; dossier ouvert non annulé. Conditions communes applicables. |
| EF | EF-12, EF-15, EF-38, EF-41 |
| CA | CA-12, CA-15, CA-38, CA-41 |

**Scénario nominal**

1. Client lit version et confirme.
2. AUX-08 contrôle droit, version, statut, échéance serveur.
3. Enregistre accord immuable daté.
4. Déclenche CU-21 pour tous besoins restants.
5. Si complet, réserve.
6. sinon attente sans nouvelle réserve partielle.
7. Affiche issue sans modifier physique.

**Scénarios alternatifs :** Aucune pièce requise : traitement sans réservation. Stock insuffisant : accord reste valide, nouvelle tentative après approvisionnement.

**Exceptions :** Tiers/personnel, expiré, remplacé, déjà décidé, transition interdite : refus. Exceptions communes applicables.

**Postconditions :** Devis accepté ; réservations complètes ou attente ; aucun décrément physique.

**Règles métier / contraintes :** RG11, RG17, RG18, RG19, RG34, RG36, RG37, RG42, RG50, RG54, RG68.

**Critères vérifiables :** Physique 10, besoin 3 : réservé 3, disponible 7 ; manque d'une référence : aucune nouvelle réservation et accord conservé.

**Tests proposés :** T27, T29, T44, T50, T56.

**Précisions résiduelles :** Coordination transactionnelle à détailler.

---

**Consolidation v0.11 :** D34/RG75 : une décision terminale par version, vérifier atomiquement l'absence d'une décision antérieure.

**Complément normatif v0.11 :** D41/RG82 : décision strictement avant échéance serveur ; à l'échéance exacte refus. D40 : après fin explicite aucune décision. D44 : réservation à durée configurable ; accord valide conservé.

## CU-16 — Refuser un devis

| Champ | Description |
| --- | --- |
| Objectif | Refuser les travaux proposés. |
| Acteurs | Client |
| Priorité | M |
| Déclencheur | Confirmation du refus. |
| Préconditions | Client propriétaire vérifié ; version soumise en vigueur non expirée. Conditions communes applicables. |
| EF | EF-12, EF-15 |
| CA | CA-12, CA-15 |

**Scénario nominal**

1. Consulte devis.
2. Confirme refus.
3. AUX-08 valide droit/version/état.
4. Enregistre décision datée.
5. Empêche travaux non autorisés.

**Scénarios alternatifs :** Nouvelle version possible ; renoncement définitif ; version révisée refusée : dernier devis réellement accepté reste plafond historique.

**Exceptions :** Tiers/personnel, devis obsolète, expiré ou déjà accepté. Exceptions communes applicables.

**Postconditions :** Refus tracé ; aucun nouveau travail/réservation ; si fin, CU-29 ou annulation autorisée CU-42.

**Règles métier / contraintes :** RG11, RG17, RG34, RG36, RG39, RG40, RG67.

**Critères vérifiables :** Refus ne déclenche pas réparation ; devis refusé 850 ne remplace pas plafond 600 accepté.

**Tests proposés :** T62, T63.

**Précisions résiduelles :** Pas de nouvel accord implicite.

---

**Consolidation v0.11 :** D34/RG75 : une décision terminale par version ; le refus ne peut être remplacé par acceptation sur la même version.

**Complément normatif v0.11 :** D40/RG81 : refus n'est pas une clôture automatique ; avant travaux, gérant/réceptionniste peut constater fin explicite (CU-29) ou réviser ; après début arrêt définitif exclusivement CU-42/D24. D41 : échéance exacte exclue.

## CU-17 — Réviser un devis

| Champ | Description |
| --- | --- |
| Objectif | Réviser devis en conservant autorisations historiques. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Nouvelle panne, besoin ou prix modifié. |
| Préconditions | Gérant/réceptionniste ; dossier ouvert, devis existant, modification financière autorisée. Conditions communes applicables. |
| EF | EF-13, EF-15, EF-39 |
| CA | CA-13, CA-15, CA-39 |

**Scénario nominal**

1. Sélectionne version.
2. Conserve contenu et acceptation historique.
3. Suspend travaux concernés.
4. Crée nouvelle version et recalcule total.
5. Au remplacement libère restant réservé via CU-22 sans effacer sorties.
6. Soumet via CU-14 et attend CU-15.

**Scénarios alternatifs :** Version refusée/expirée ; remise par gérant ; aucune réserve à libérer. Refus de révision : dernier accepté demeure plafond.

**Exceptions :** Écrasement accepté, dossier payé modifié directement, reprise avant nouvel accord. Exceptions communes applicables.

**Postconditions :** Nouvelle version en vigueur ; ancien accord conservé ; aucun travail nouveau autorisé.

**Règles métier / contraintes :** RG11, RG18, RG19, RG34, RG36, RG51, RG54, RG55, RG67.

**Critères vérifiables :** Version 600 acceptée inchangée après v2 850 ; réserve non sortie libérée ; reprise avant accord refusée.

**Tests proposés :** T07, T26, T45, T49, T62.

**Précisions résiduelles :** Instant du remplacement et détails de coûts à préciser.

---

**Consolidation v0.11 :** D34/D35/RG75–76 : version numérotée unique au sein du même devis logique ; nouvelle intervention si nouvelle autorisation nécessaire, même technicien ; aucun doublon de sortie.

**Complément normatif v0.11 :** D41/RG82 : création effective de nouvelle version en vigueur, remplacement ancien, suspension concernée et libération non-sorti inutile coordonnés atomiquement ; échec ne confirme pas remplacement. Contenu soumis immuable, accords historiques conservés.

## CU-18 — Configurer la durée de validité des devis

| Champ | Description |
| --- | --- |
| Objectif | Configurer durée de validité future. |
| Acteurs | Gérant |
| Priorité | M |
| Déclencheur | Modification de paramètre. |
| Préconditions | Gérant. Conditions communes applicables. |
| EF | EF-41 |
| CA | CA-41 |

**Scénario nominal**

1. Consulte durée par défaut 15 jours.
2. Saisit valeur valide.
3. Système valide.
4. Enregistre pour soumissions futures.

**Scénarios alternatifs :** Conserver valeur existante.

**Exceptions :** Durée invalide ou acteur non autorisé. Exceptions communes applicables.

**Postconditions :** Configuration actualisée ; échéances historiques intactes.

**Règles métier / contraintes :** RG54.

**Critères vérifiables :** Changement de durée ne modifie pas devis déjà soumis ; accepté valide ne devient pas invalide rétroactivement.

**Tests proposés :** T44, T56.

**Précisions résiduelles :** Bornes de configuration à définir.

---

**Complément normatif v0.11 :** D41/RG82 : échéance serveur exacte exclut décision ; expiration sans décision, jamais rétroactive sur accord acquis.

## CU-19 — Appliquer une remise

| Champ | Description |
| --- | --- |
| Objectif | Appliquer une remise autorisée. |
| Acteurs | Gérant |
| Priorité | M |
| Déclencheur | Demande de réduction lors création/révision. |
| Préconditions | Gérant ; version modifiable. Conditions communes applicables. |
| EF | EF-42 |
| CA | CA-42 |

**Scénario nominal**

1. Sélectionne devis.
2. Saisit réduction.
3. Système contrôle droit et total.
4. Recalcule.
5. Enregistre sur version modifiable.

**Scénarios alternatifs :** Devis accepté : nouvelle version CU-17 et nouvel accord.

**Exceptions :** Réceptionniste, total négatif, modification directe après accord. Exceptions communes applicables.

**Postconditions :** Remise tracée ; historique accepté inchangé.

**Règles métier / contraintes :** RG15, RG18, RG55, RG56.

**Critères vérifiables :** Remise réceptionniste refusée ; remise post-accord impose nouvelle version.

**Tests proposés :** T45.

**Précisions résiduelles :** Montant fixe ou pourcentage et effet diagnostic à fixer.

**Consolidation v0.11 :** D38/RG79 complétés en v0.15 : remise fixe MAD hors diagnostic, au plus sous-total réparation ; gérant seul. Remise par gérant et nouvelle version après accord restent requis.

**Complément normatif v0.11 :** D41/RG82 : remise sur brouillon uniquement ; après soumission, nouvelle version et accord requis, même si pas encore accepté. D38-A–D fixent format, portée et arrondis ; modalités résiduelles D45 ouvertes.


**Consolidation v0.15 :** D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. [D38](../../04-architecture/backend-design/06-arbitrages-D38.md).
