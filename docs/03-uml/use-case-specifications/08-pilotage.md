# DCU-08 — Espace client et pilotage — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/08-pilotage.puml) · [SVG](../use-case-diagrams/08-pilotage.svg)

## CU-34 — Consulter son espace client

| Champ | Description |
| --- | --- |
| Objectif | Consulter l'espace personnel du client. |
| Acteurs | Client vérifié |
| Priorité | M |
| Déclencheur | Ouverture espace client. |
| Préconditions | Compte CLIENT actif vérifié et authentifié. Conditions communes applicables. |
| EF | EF-24 |
| CA | CA-24 |

**Scénario nominal**

1. Système récupère fiche propre.
2. Affiche appareils et dossiers autorisés.
3. Client sélectionne dossier.
4. Recontrôle propriété.
5. Affiche avancement, devis, montants et paiements.

**Scénarios alternatifs :** Aucun dossier ; dossier clôturé ; accès aux accords/devis/document propres.

**Exceptions :** Autre client, ancien dossier non lié, non vérifié ou session expirée. Exceptions communes applicables.

**Postconditions :** Lecture autorisée sans modification.

**Règles métier / contraintes :** RG04, RG43, RG44, RG57, RG58, RG65.

**Critères vérifiables :** Client A ne voit jamais dossiers B ni anciens dossiers non liés.

**Tests proposés :** T06, T22, T46.

**Précisions résiduelles :** Champs affichés à détailler.

---

## CU-35 — Consulter et imprimer les devis et reçus

| Champ | Description |
| --- | --- |
| Objectif | Consulter/imprimer devis et reçu interne. |
| Acteurs | Personnel autorisé, client propriétaire |
| Priorité | M |
| Déclencheur | Demande document. |
| Préconditions | Personnel autorisé selon rôle/ressource ou client propriétaire vérifié ; document disponible. Conditions communes applicables. |
| EF | EF-28 |
| CA | CA-28 |

**Scénario nominal**

1. Sélectionne dossier/document.
2. Système vérifie accès.
3. Récupère version historique/montants.
4. Génère présentation MAD deux décimales sans TVA automatique.
5. Permet impression.

**Scénarios alternatifs :** Ancienne version ; reçu d'encaissement corrigé avec état actuel ; zéro dû sans reçu de paiement fictif.

**Exceptions :** Document d'autrui, reçu sans encaissement, incohérence. Exceptions communes applicables.

**Postconditions :** Document imprimable, données historiques inchangées.

**Règles métier / contraintes :** RG04, RG19, RG27, RG30, RG33, RG56, RG69.

**Critères vérifiables :** 600 MAD affiché 600,00 ; reçu seulement après paiement ; accès hors périmètre refusé.

**Tests proposés :** T48.

**Précisions résiduelles :** Droits documentaires fins et modèle de reçu à définir ; conformité fiscale non établie.

---

## CU-36 — Consulter le tableau de bord

| Champ | Description |
| --- | --- |
| Objectif | Consulter indicateurs de pilotage calculés. |
| Acteurs | Gérant |
| Priorité | M |
| Déclencheur | Ouverture tableau de bord. |
| Préconditions | Gérant actif. Conditions communes applicables. |
| EF | EF-25 |
| CA | CA-25 |

**Scénario nominal**

1. Récupère données autorisées.
2. Calcule dossiers ouverts, succès techniques, encaissements nets et dette exigible.
3. Affiche au moins quatre KPI.
4. Permet contrôle manuel.

**Scénarios alternatifs :** Aucune donnée ; actualisation après remboursement/annulation ; périodes si retenues.

**Exceptions :** Rôle interdit, erreur réseau ou calcul incohérent. Exceptions communes applicables.

**Postconditions :** KPI calculés sans écriture source.

**Règles métier / contraintes :** RG02, RG46, RG60, RG61, RG69.

**Critères vérifiables :** Échec restitué exclu succès ; remboursement réel déduit une fois, faux encaissement exclu, dette selon décision.

**Tests proposés :** T18, T31, T64.

**Précisions résiduelles :** Périodes et population O12.

---

**Consolidation v0.11 :** D36/D37/RG77–78 : absence de situation financière = NON_FINALISE en lecture, exclue du montant à encaisser ; INTERROMPU n'est ni succès ni échec technique établi.

## CU-37 — Rechercher et filtrer les dossiers

| Champ | Description |
| --- | --- |
| Objectif | Rechercher et combiner filtres sur dossiers autorisés. |
| Acteurs | Personnel autorisé |
| Priorité | M |
| Déclencheur | Saisie recherche ou filtre. |
| Préconditions | Acteur autorisé CU-08 ; données dans son périmètre. Conditions communes applicables. |
| EF | EF-26 |
| CA | CA-26 |

**Scénario nominal**

1. Saisit terme.
2. Sélectionne statut et technicien.
3. Système combine critères.
4. Synchronise URL.
5. Sélecteur produit résultat sans liste dérivée stockée.
6. Affiche.

**Scénarios alternatifs :** Sans filtre, aucun résultat, URL copiée/actualisée, retrait filtre.

**Exceptions :** Paramètre invalide, accès hors périmètre, erreur chargement. Exceptions communes applicables.

**Postconditions :** Liste dérivée et URL synchronisées, aucune modification métier.

**Règles métier / contraintes :** RG02, RG58, CT-08, CT-09, CT-18.

**Critères vérifiables :** Recherche + deux filtres intersection exacte ; F5/URL conserve critères.

**Tests proposés :** T14, T15.

**Précisions résiduelles :** Pagination/filtrage complet O10.

---

## CU-38 — Consulter les historiques

| Champ | Description |
| --- | --- |
| Objectif | Consulter événements de statut et mouvements. |
| Acteurs | Personnel autorisé |
| Priorité | S |
| Déclencheur | Ouverture historique. |
| Préconditions | Personnel autorisé sur dossier/pièce. Conditions communes applicables. |
| EF | EF-27 |
| CA | CA-27 |

**Scénario nominal**

1. Sélectionne ressource.
2. Système contrôle droit.
3. Récupère événements.
4. Trie chronologiquement.
5. Affiche date, auteur, motif et informations permises.

**Scénarios alternatifs :** Aucun événement ; historique clôturé ; réservations et corrections selon droit.

**Exceptions :** Accès interdit ou ressource absente. Exceptions communes applicables.

**Postconditions :** Lecture seule ; audit obligatoire même si interface Should.

**Règles métier / contraintes :** RG02, RG24, RG36, RG42, RG58, RG64, RG71.

**Critères vérifiables :** Ordre chronologique, date/auteur présents ; stock ne voit pas finance privée.

**Tests proposés :** À spécifier.

**Précisions résiduelles :** Droits détaillés d'historique à préciser.

---

## CU-39 — Recevoir des notifications métier

| Champ | Description |
| --- | --- |
| Objectif | Informer destinataires autorisés d'événements facultatifs. |
| Acteurs | Destinataires autorisés, service de messagerie envisagé |
| Priorité | C |
| Déclencheur | Événement configuré. |
| Préconditions | Fonction activée ; destinataire autorisé ; canal configuré. Conditions communes applicables. |
| EF | EF-29 |
| CA | CA-29 |

**Scénario nominal**

1. Identifie événement.
2. Détermine destinataires et contenu.
3. Vérifie confidentialité.
4. Transmet au service envisagé.
5. Trace résultat d'envoi si disponible.

**Scénarios alternatifs :** Désactivée : aucun envoi ; devis soumis ou restitution disponible selon paramétrage.

**Exceptions :** Service indisponible, destinataire invalide, fuite potentielle : bloquer envoi ; ne pas simuler réussite. Exceptions communes applicables.

**Postconditions :** Notification envoyée ou échec identifié, opération source conservée.

**Règles métier / contraintes :** RG04, RG58.

**Critères vérifiables :** Destinataire autorisé reçoit information sans fuite ; indépendance vérification obligatoire.

**Tests proposés :** À spécifier.

**Précisions résiduelles :** Canal, événements, réessai à définir.

---

## CU-40 — Exporter les données

| Champ | Description |
| --- | --- |
| Objectif | Exporter données autorisées vers Excel. |
| Acteurs | Gérant |
| Priorité | C |
| Déclencheur | Demande export. |
| Préconditions | Gérant authentifié ; périmètre exportable. Conditions communes applicables. |
| EF | EF-30 |
| CA | CA-30 |

**Scénario nominal**

1. Ouvre liste.
2. Applique critères.
3. Demande export.
4. Système recontrôle droits et filtre.
5. Génère fichier Excel.
6. Propose téléchargement.

**Scénarios alternatifs :** Sans filtre ; résultat vide.

**Exceptions :** Accès interdit, génération échouée, données hors périmètre. Exceptions communes applicables.

**Postconditions :** Fichier produit, données métier non modifiées.

**Règles métier / contraintes :** RG02, RG04, RG58.

**Critères vérifiables :** Fichier correspond au filtre et uniquement au périmètre autorisé.

**Tests proposés :** À spécifier.

**Précisions résiduelles :** Colonnes et format à définir.

---

## CU-41 — Traiter un dossier abandonné

| Champ | Description |
| --- | --- |
| Objectif | Traiter situation d'abandon sans clôture automatique. |
| Acteurs | Gérant (décision), réceptionniste (signalement) |
| Priorité | S |
| Déclencheur | Signalement de non récupération. |
| Préconditions | Dossier non clôturé ; gérant décide ; réceptionniste signale seulement. Conditions communes applicables. |
| EF | EF-39, EF-44 |
| CA | CA-39, CA-44 |

**Scénario nominal**

1. Réceptionniste ou gérant signale situation.
2. Gérant consulte historique, résultat, dette et réserves.
3. Décide officiellement et motive.
4. Système trace décision.
5. Libère réserves inutiles via CU-22 si nécessaire.
6. Maintient ouvert tant que fin autorisée non réalisée.

**Scénarios alternatifs :** Client reprend contact ; gérant/réceptionniste restitue via CU-33 après conditions ; absence de décision : ouvert.

**Exceptions :** Réceptionniste décide seul, clôture automatique, suppression/revente/destruction automatique. Exceptions communes applicables.

**Postconditions :** Signalement/décision distincts ; dossier conservé ; restitution et clôture uniquement selon procédure autorisée.

**Règles métier / contraintes :** RG13, RG35, RG36, RG38, RG48, RG51, RG62, RG72.

**Critères vérifiables :** Signalement réceptionniste autorisé, décision refusée ; décision gérant tracée ; restitution réceptionniste autorisée sous conditions.

**Tests proposés :** T52, T68.

**Précisions résiduelles :** Délai d'abandon et procédure hors restitution normale à définir.

