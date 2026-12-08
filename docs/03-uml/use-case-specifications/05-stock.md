# DCU-05 — Stock et réservations — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/05-stock.puml) · [SVG](../use-case-diagrams/05-stock.svg)

## CU-20 — Demander des pièces de rechange

| Champ | Description |
| --- | --- |
| Objectif | Communiquer les besoins de pièces. |
| Acteurs | Technicien |
| Priorité | M |
| Déclencheur | Identification d'un besoin. |
| Préconditions | Technicien affecté ; dossier ouvert. Conditions communes applicables. |
| EF | EF-19 |
| CA | CA-19 |

**Scénario nominal**

1. Sélectionne dossier.
2. Indique références/quantités.
3. Système contrôle droits et références.
4. Enregistre demande.
5. Rend visible au stock.

**Scénarios alternatifs :** Modifier besoin avant traitement ; nouvelle panne déclenche révision ; référence indisponible.

**Exceptions :** Quantité invalide, dossier non affecté/clos, pièce inconnue. Exceptions communes applicables.

**Postconditions :** Demande enregistrée sans réservation ni sortie par elle-même.

**Règles métier / contraintes :** RG02, RG11, RG37, RG42, RG58, RG68.

**Critères vérifiables :** Demande seule laisse physique/réservé inchangés ; nouveaux besoins non autorisés ne sont pas sortis.

**Tests proposés :** T27.

**Précisions résiduelles :** Modèle exact de demande à définir.

---

## CU-21 — Traiter les réservations de pièces

| Champ | Description |
| --- | --- |
| Objectif | Réserver tous les besoins restants atomiquement. |
| Acteurs | Gérant, gestionnaire de stock ; déclenchement automatique |
| Priorité | M |
| Déclencheur | Acceptation CU-15 ou nouvelle tentative autorisée. |
| Préconditions | Devis en vigueur accepté ; dossier non annulé/clos ; besoins restants identifiés. Conditions communes applicables. |
| EF | EF-19, EF-38 |
| CA | CA-19, CA-38 |

**Scénario nominal**

1. Système récupère besoins autorisés moins sorties/réserves existantes.
2. Contrôle disponibilité de chaque référence AUX-09.
3. Effectue transaction complète.
4. Crée réservations liées version/dossier.
5. Actualise réservé/disponible, physique et CUMP inchangés.

**Scénarios alternatifs :** Aucun besoin : succès sans écriture. Une référence manque : aucune nouvelle réserve partielle et attente ; personnel autorisé relance après entrée.

**Exceptions :** Devis non accepté/obsolète, surréservation, conflit, doublon ou écriture échouée : aucune nouvelle réserve incohérente. Exceptions communes applicables.

**Postconditions :** Réservation complète ou attente avec accord conservé.

**Règles métier / contraintes :** RG21, RG22, RG37, RG42, RG50, RG51, RG53, RG68.

**Critères vérifiables :** Dernière unité concurrente réservée une fois ; manque d'une référence entraîne rollback/attente sans réserve partielle.

**Tests proposés :** T02, T27, T29, T50.

**Précisions résiduelles :** Durée de réservation et mécanisme de relance à définir.

---

**Complément normatif v0.11 :** D44/RG85 : durée de réserve configurable distincte du devis ; relance automatique à détailler phase 4, garde version applicable et calcul de tous besoins restants ; concurrence sans doublon ni réserve partielle. Aucun accord perdu par expiration réserve. Valeur par défaut, point de départ, traitement expiration/renouvellement/libération et déclencheur ouverts.

## CU-22 — Libérer des réservations

| Champ | Description |
| --- | --- |
| Objectif | Libérer uniquement réservations non sorties devenues inutiles. |
| Acteurs | Gérant, gestionnaire de stock ; déclenchement automatique |
| Priorité | M |
| Déclencheur | Annulation, remplacement, clôture ou abandon validé. |
| Préconditions | Réserve restante liée à dossier/version ; événement autorisé ; ne pas libérer besoin encore nécessaire. Conditions communes applicables. |
| EF | EF-39 |
| CA | CA-39 |

**Scénario nominal**

1. Identifie réserves.
2. Calcule restant non sorti.
3. AUX-10 contrôle invariants.
4. Libère atomiquement.
5. Trace événement et actualise disponible.

**Scénarios alternatifs :** Aucune réserve ou reste zéro : aucun effet ; automatique via CU-17/33/41/42.

**Exceptions :** Libération supérieure au reste, conflit, réserve toujours requise : refus. Exceptions communes applicables.

**Postconditions :** Réservé diminue, disponible augmente, physique inchangé ; sorties historiques conservées.

**Règles métier / contraintes :** RG21, RG42, RG50, RG51, RG64, RG68, RG72.

**Critères vérifiables :** Physique 10, réserve 3 libérée : disponible 10 ; aucune sortie inversée.

**Tests proposés :** T41, T49, T57.

**Précisions résiduelles :** Journal de réservation à détailler.

---

**Complément normatif v0.11 :** D40/D44/RG81,RG85 : fin explicite avant travaux libère non-sorti devenu inutile ; réserve non valide inutilisable, traitement du restant à préciser en phase 4 ; aucun mouvement physique ni reprise implicite.

## CU-23 — Gérer les références des pièces

| Champ | Description |
| --- | --- |
| Objectif | Administrer références de pièces. |
| Acteurs | Gérant, gestionnaire de stock |
| Priorité | M |
| Déclencheur | Création/modification du catalogue. |
| Préconditions | Gérant ou gestionnaire de stock. Conditions communes applicables. |
| EF | EF-17 |
| CA | CA-17 |

**Scénario nominal**

1. Consulte catalogue.
2. Renseigne référence et caractéristiques.
3. Système valide unicité et seuil.
4. Enregistre.
5. Confirme.

**Scénarios alternatifs :** Consulter/modifier ; supprimer seulement sans dépendances/historique ; seuil configuré.

**Exceptions :** Doublon, valeur invalide, suppression avec mouvement/réserve/dépendance. Exceptions communes applicables.

**Postconditions :** Catalogue actualisé ; physique modifiable uniquement par mouvement.

**Règles métier / contraintes :** RG20, RG21, RG25, RG26.

**Critères vérifiables :** Doublon et suppression avec historique refusés.

**Tests proposés :** À spécifier.

**Précisions résiduelles :** Champs et stratégie archivage à définir.

---

## CU-24 — Enregistrer un mouvement de stock

| Champ | Description |
| --- | --- |
| Objectif | Enregistrer mouvements physiques et exceptions de sortie selon D30. |
| Acteurs | Gérant, gestionnaire de stock |
| Priorité | M |
| Déclencheur | Entrée, sortie, retour, perte ou ajustement. |
| Préconditions | Gérant/stock ; référence existante ; quantités valides ; sortie réparation liée à réserve et accord. Conditions communes applicables. |
| EF | EF-18, EF-40, EF-46 |
| CA | CA-18, CA-40, CA-46 |

**Scénario nominal**

1. Sélectionne dossier/réservation et référence.
2. Saisit quantité réellement remise.
3. AUX-10 contrôle invariants et restant réservé.
4. AUX-12 fige CUMP historique.
5. Décrémente physique et réservé dans transaction.
6. Enregistre sortie liée et datée.
7. consommation présumée augmente.
8. Confirme.

**Scénarios alternatifs :** Entrée : physique augmente, AUX-11 recalcule CUMP. Retour réel utilisable lié : physique augmente au coût sortie, consommation présumée baisse. Perte déjà sortie : lien/motif, présumée baisse sans second décrément. Perte en stock/ajustement : variation physique motivée sous invariants.

**Exceptions :** Sortie > réserve/physique, retour+pertes > sortie, double enregistrement, ajustement violant réservé ≤ physique, rollback. Exceptions communes applicables.

**Postconditions :** Mouvement et quantités cohérents ; présumé = sortie − retours − pertes ; aucun événement de consommation séparé obligatoire.

**Règles métier / contraintes :** RG21, RG22, RG23, RG24, RG42, RG52, RG53, RG70, RG71.

**Critères vérifiables :** Sortie 4, retour 1, perte liée 1 → présumé 2 ; physique augmente uniquement au retour ; coût historique inchangé.

**Tests proposés :** T13, T32, T42, T43, T51, T53, T66, T67, T71.

**Précisions résiduelles :** Précision CUMP, évaluation retour et validation motif perte à définir.

---

**Consolidation v0.11 :** D35/RG76 : sortie liée à intervention planifiée ou démarrée du même dossier, même affectation et version acceptée. Planification et sortie ne marquent pas le début effectif. D38-A–C : DECIMAL(19,6) HALF_UP, CUMP zéro si physique nul, ajustement positif coût justifié, négatif coût courant.

**Complément normatif v0.11 :** D44/RG85 : sortie exige réserve valide au moment du précontrôle et du recontrôle d'écriture ; si non valide, refus et régularisation selon politique à définir, sans second décrément.

## CU-25 — Consulter les alertes de stock faible

| Champ | Description |
| --- | --- |
| Objectif | Consulter alertes de stock faible. |
| Acteurs | Gérant, gestionnaire de stock |
| Priorité | S |
| Déclencheur | Ouverture alertes. |
| Préconditions | Gérant/stock ; seuil configuré. Conditions communes applicables. |
| EF | EF-20 |
| CA | CA-20 |

**Scénario nominal**

1. Calcule disponible par référence.
2. Compare seuil.
3. Affiche références ≤ seuil.
4. Acteur consulte détail autorisé.

**Scénarios alternatifs :** Aucune alerte ; actualisation après mouvement/réserve.

**Exceptions :** Erreur réseau/données invalides ou accès interdit. Exceptions communes applicables.

**Postconditions :** Consultation sans écriture.

**Règles métier / contraintes :** RG21, RG25.

**Critères vérifiables :** Seuil 5 : disponible 5 ou moins signalé, 6 non ; convention disponible proposée.

**Tests proposés :** À spécifier.

**Précisions résiduelles :** Seuil sur disponible proposé.


**Consolidation v0.15 :** retour utilisable au coût historique, aucune réserve recréée ; aucune perte après sortie décrémentée une deuxième fois. [D38](../../04-architecture/backend-design/06-arbitrages-D38.md).
