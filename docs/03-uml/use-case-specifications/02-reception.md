# DCU-02 — Clients, appareils, réception et annulation — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/02-reception.puml) · [SVG](../use-case-diagrams/02-reception.svg)

## CU-05 — Gérer les fiches clients

| Champ | Description |
| --- | --- |
| Objectif | Maintenir les fiches clients sans rattachement interdit. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Demande de gestion de fiche. |
| Préconditions | Gérant ou réceptionniste authentifié. Conditions communes applicables. |
| EF | EF-04 |
| CA | CA-04 |

**Scénario nominal**

1. Acteur consulte fiches.
2. Crée ou sélectionne fiche.
3. Renseigne données autorisées.
4. Système valide.
5. Enregistre sans lier ancienne fiche à un compte.

**Scénarios alternatifs :** Lire/modifier ; supprimer seulement sans compte lié, historique ni dépendance ; ancienne fiche historique consultable selon droit.

**Exceptions :** Suppression avec historique/compte lié, rattachement interdit, données invalides. Exceptions communes applicables.

**Postconditions :** Fiche à jour ; historique protégé ; nouveau dossier exige compte vérifié.

**Règles métier / contraintes :** RG04, RG05, RG44, RG65.

**Critères vérifiables :** Suppression d'une fiche historique refusée ; fiche sans compte non utilisable pour nouveau dossier.

**Tests proposés :** T22, T60.

**Précisions résiduelles :** Archivage et champs exacts à définir.

---

## CU-06 — Gérer les appareils

| Champ | Description |
| --- | --- |
| Objectif | Identifier les appareils électroniques des clients. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Enregistrement ou modification d'un appareil. |
| Préconditions | Gérant/réceptionniste ; fiche client existante et autorisée. Conditions communes applicables. |
| EF | EF-05 |
| CA | CA-05 |

**Scénario nominal**

1. Sélectionne client.
2. Renseigne catégorie et caractéristiques.
3. Système vérifie propriété et données.
4. Enregistre appareil.
5. Confirme.

**Scénarios alternatifs :** Sélection d'un appareil existant ; modification autorisée sans altérer historique.

**Exceptions :** Client absent, catégorie invalide, association non valide. Exceptions communes applicables.

**Postconditions :** Appareil lié à un seul client.

**Règles métier / contraintes :** RG06, RG07, RG65.

**Critères vérifiables :** Plusieurs appareils pour un client ; aucun appareil sans client.

**Tests proposés :** À spécifier.

**Précisions résiduelles :** Transfert de propriété hors décision actuelle.

---

## CU-07 — Ouvrir un dossier de réparation

| Champ | Description |
| --- | --- |
| Objectif | Ouvrir un dossier de prise en charge. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Dépôt d'un appareil. |
| Préconditions | Gérant/réceptionniste ; appareil identifié ; compte CLIENT actif vérifié lié au propriétaire ; pas de dossier actif concurrent. Conditions communes applicables. |
| EF | EF-06 |
| CA | CA-06 |

**Scénario nominal**

1. Acteur sélectionne propriétaire et appareil.
2. Système vérifie compte actif vérifié et association.
3. Acteur renseigne dépôt et motif.
4. AUX-02 contrôle absence dossier actif.
5. Système crée dossier et trace réception.

**Scénarios alternatifs :** Client nouveau : CU-02 puis CU-03 avant création du dossier, CU-05/CU-06 selon besoin. Ancienne fiche non liée : conserver historique, créer parcours nouveau compte sans fusion.

**Exceptions :** Compte absent/non vérifié/désactivé, ancienne fiche non liée, mauvais propriétaire, deuxième dossier actif : refus. Exceptions communes applicables.

**Postconditions :** Dossier ouvert, réception tracée ; aucun accord diagnostic/devis implicite.

**Règles métier / contraintes :** RG06, RG07, RG08, RG36, RG65.

**Critères vérifiables :** Client non vérifié et deuxième dossier actif refusés ; compte vérifié autorisé sous autres conditions.

**Tests proposés :** T11, T60.

**Précisions résiduelles :** Champs de réception à définir.

---

**Consolidation v0.11 :** D36/RG77 : ne pas créer de situation financière à l'ouverture du dossier ; absence de montant finalisé distincte de zéro.

## CU-08 — Consulter les dossiers de réparation

| Champ | Description |
| --- | --- |
| Objectif | Consulter les dossiers autorisés. |
| Acteurs | Gérant, réceptionniste, technicien affecté |
| Priorité | M |
| Déclencheur | Ouverture liste ou détail. |
| Préconditions | Gérant/réceptionniste ou technicien affecté, authentifié. Conditions communes applicables. |
| EF | EF-06, EF-08 |
| CA | CA-06, CA-08 |

**Scénario nominal**

1. Acteur ouvre liste.
2. Système sélectionne périmètre autorisé.
3. Affiche informations nécessaires.
4. Acteur sélectionne dossier.
5. Système recontrôle ressource et affiche détail.

**Scénarios alternatifs :** Liste vide ; recherche et filtres CU-37 ; dossier historique autorisé.

**Exceptions :** Accès direct à dossier non affecté, ressource absente ou erreur réseau. Exceptions communes applicables.

**Postconditions :** Aucune écriture ; uniquement données autorisées affichées.

**Règles métier / contraintes :** RG02, RG07, RG58.

**Critères vérifiables :** Technicien voit ses dossiers affectés uniquement, y compris via API.

**Tests proposés :** T47.

**Précisions résiduelles :** Champs visibles par rôle à détailler.

---

## CU-09 — Affecter un technicien

| Champ | Description |
| --- | --- |
| Objectif | Affecter un technicien actif. |
| Acteurs | Gérant, réceptionniste |
| Priorité | M |
| Déclencheur | Demande d'affectation. |
| Préconditions | Gérant/réceptionniste ; dossier ouvert, transition autorisée. Conditions communes applicables. |
| EF | EF-07 |
| CA | CA-07 |

**Scénario nominal**

1. Acteur ouvre dossier.
2. Consulte techniciens actifs.
3. Sélectionne technicien.
4. AUX-03 vérifie rôle/activité.
5. Système vérifie atomiquement l'absence d'affectation, enregistre attribution unique et confirme.

**Scénarios alternatifs :** Dossier sans affectation reste non réparable ; une affectation existante est conservée, remplacement interdit.

**Exceptions :** Rôle non technicien, compte inactif, clôture, accès interdit. Exceptions communes applicables.

**Postconditions :** Affectation enregistrée ; accès technique limité au responsable.

**Règles métier / contraintes :** RG09, RG13, RG58.

**Critères vérifiables :** Gérant/réceptionniste autorisés ; client et non-technicien refusés.

**Tests proposés :** T28.

**Précisions résiduelles :** Traitement exceptionnel d'un technicien indisponible hors MVP à préciser ; aucun remplacement dans le dossier.

---

**Consolidation v0.11 :** D33/RG74 : première affectation seulement, unique pour tout le dossier. Contrôler atomiquement l'absence d'affectation ; autre technicien refusé, répétition sans doublon. Si inactif après attribution, bloquer les opérations techniques et suspendre sans remplacement.

## CU-42 — Annuler un dossier de réparation

| Champ | Description |
| --- | --- |
| Objectif | Arrêter définitivement la réparation sans restituer implicitement l'appareil. |
| Acteurs | Gérant, réceptionniste avant travaux ; gérant seul après démarrage |
| Priorité | M |
| Déclencheur | Demande d'annulation par personnel autorisé ou demande client relayée. |
| Préconditions | Dossier ouvert avant succès ; gérant/réceptionniste avant démarrage effectif des travaux, gérant seul après ; diagnostic distinct du démarrage réparation. Conditions communes applicables. |
| EF | EF-15, EF-34, EF-35, EF-39, EF-45 |
| CA | CA-15, CA-34, CA-35, CA-39, CA-45 |

**Scénario nominal**

1. Acteur sélectionne dossier et renseigne motif.
2. AUX-20 recontrôle atomiquement état, trace de début effectif et droit selon phase.
3. Système arrête travaux et enregistre annulation datée/auteur/motif.
4. Conserve accords, sorties et résultat technique pertinent.
5. CU-22 libère restant non sorti si nécessaire.
6. Prépare finalisation dette CU-29 selon diagnostic/frais/plafond.
7. maintient appareil à restituer.

**Scénarios alternatifs :** Avant diagnostic sans frais : zéro ; diagnostic réalisé sans devis accepté : diagnostic seul ; après travaux : frais réels autorisés plafonnés dernier accepté. Demande client ne vaut pas autorisation directe. Restitution ultérieure CU-33.

**Exceptions :** Réceptionniste après démarrage, technicien/client exécutant directement, après succès/clôture, reprise annulé, conflit avec début effectif : refus. Exceptions communes applicables.

**Postconditions :** Dossier annulé non repris, historique conservé, réserves inutiles libérées, montant à finaliser ; non restitué et non clôturé.

**Règles métier / contraintes :** RG13, RG34, RG35, RG36, RG40, RG48, RG51, RG63, RG64, RG67, RG68.

**Critères vérifiables :** Avant travaux gérant/réceptionniste autorisés ; après démarrage gérant seul ; après succès/clôture refus ; pas de restitution ni clôture implicite.

**Tests proposés :** T57, T58, T59, T69, T72, T73.

**Précisions résiduelles :** Convention : travaux = réparation effective, non diagnostic ; état annulé et issue technique exacte à modéliser.

**Consolidation v0.11 :** D37/RG78 : si résultat établi, le préserver (succès interdit à l'annulation) ; sinon NON_REALISE avant travaux ou INTERROMPU après début effectif. D36 : préparer finalisation CU-29 sans créer SituationFinanciere dans CU-42 ; aucune restitution implicite.

**Complément normatif v0.11 :** D40/RG81 : fin sans travaux explicite n'est pas CU-42 et ne permet pas de contourner D24 ; après début sans issue, arrêt définitif seulement CU-42.

