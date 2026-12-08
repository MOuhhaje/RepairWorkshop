# DCU-03 — Diagnostics et tarification — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/03-diagnostic.puml) · [SVG](../use-case-diagrams/03-diagnostic.svg)

## CU-10 — Configurer les tarifs du diagnostic

| Champ | Description |
| --- | --- |
| Objectif | Paramétrer tarif de diagnostic par catégorie. |
| Acteurs | Gérant |
| Priorité | M |
| Déclencheur | Modification configuration. |
| Préconditions | Gérant ; catégorie valide. Conditions communes applicables. |
| EF | EF-36 |
| CA | CA-36 |

**Scénario nominal**

1. Consulte catégories.
2. Sélectionne catégorie.
3. Saisit montant MAD positif.
4. Système valide et enregistre.
5. Tarif applicable aux futurs accords.

**Scénarios alternatifs :** Modifier tarif existant sans toucher montant historique accepté.

**Exceptions :** Montant nul/négatif/invalide, catégorie absente, autre rôle. Exceptions communes applicables.

**Postconditions :** Configuration actualisée ; accords antérieurs inchangés.

**Règles métier / contraintes :** RG39, RG49, RG56.

**Critères vérifiables :** 100 accepté puis tarif 120 : accord garde 100 ; autre rôle refusé.

**Tests proposés :** T33.

**Précisions résiduelles :** Tarifs réels à configurer.

---

## CU-11 — Enregistrer l'accord préalable au diagnostic

| Champ | Description |
| --- | --- |
| Objectif | Obtenir exclusivement l'accord numérique du propriétaire sur diagnostic. |
| Acteurs | Client vérifié propriétaire ; gérant/réceptionniste communiquent seulement |
| Priorité | M |
| Déclencheur | Client ouvre proposition tarifaire dans espace client. |
| Préconditions | Dossier ouvert, compte propriétaire actif vérifié, catégorie et tarif configurés ; personnel peut communiquer seulement. Conditions communes applicables. |
| EF | EF-32, EF-37 |
| CA | CA-32, CA-37 |

**Scénario nominal**

1. Personnel présente tarif et conditions.
2. Client consulte montant.
3. Client confirme explicitement dans son espace.
4. Système contrôle propriétaire, rôle, état et montant présenté.
5. AUX-04 fige montant, date/heure serveur, auteur et preuve.
6. Système confirme accord.

**Scénarios alternatifs :** Refus ou absence : aucun diagnostic ; annulation éventuelle via CU-42. Tarif changé avant confirmation : présenter montant actuel et demander accord explicite.

**Exceptions :** Employé/tiers tente confirmer, montant falsifié, session invalide, accord absent : refus. Exceptions communes applicables.

**Postconditions :** Accord historique immuable, diagnostic autorisable sous autres conditions ; aucune facturation avant réalisation.

**Règles métier / contraintes :** RG10, RG39, RG49, RG65, RG66.

**Critères vérifiables :** Propriétaire seul valide ; changement tarif/horloge client ne modifie pas preuve ; diagnostic sans accord refusé.

**Tests proposés :** T23, T34, T61, T70.

**Précisions résiduelles :** Format/version de preuve et instant serveur à définir.

---

**Complément normatif v0.11 :** D40/RG81 : absence ou refus d'accord bloque diagnostic ; personnel autorisé peut constater fin explicite sans travaux via CU-29. Aucun accord implicite ni validation après fin.

## CU-12 — Réaliser et enregistrer un diagnostic

| Champ | Description |
| --- | --- |
| Objectif | Enregistrer diagnostic et besoins techniques. |
| Acteurs | Technicien affecté |
| Priorité | M |
| Déclencheur | Début du diagnostic. |
| Préconditions | Technicien affecté ; dossier ouvert ; accord numérique préalable valide. Conditions communes applicables. |
| EF | EF-09, EF-15, EF-32 |
| CA | CA-09, CA-15, CA-32 |

**Scénario nominal**

1. Ouvre dossier.
2. AUX-05 vérifie accord et montant historique.
3. Examine appareil.
4. Enregistre constats, pannes, besoins.
5. Trace réalisation et résultat.
6. Diagnostic devient facturable une fois réalisé.

**Scénarios alternatifs :** Aucune panne, réparation impossible, investigations complémentaires ; si renoncement, déterminer issue et montant via CU-29/CU-42.

**Exceptions :** Sans accord, non affecté, annulé ou clôturé : refus. Exceptions communes applicables.

**Postconditions :** Diagnostic réalisé tracé, tarif historique dû ; devis possible si pertinent.

**Règles métier / contraintes :** RG09, RG10, RG34, RG36, RG39, RG49, RG66.

**Critères vérifiables :** Sans accord numérique refus ; diagnostic réalisé reste dû même sans réparation.

**Tests proposés :** T23, T34, T61.

**Précisions résiduelles :** Champs de diagnostic à définir.

**Consolidation v0.11 :** D32/RG73 : un diagnostic logique au plus par dossier ; investigations complémentaires dans ce diagnostic, observation complémentaire tracée sans écraser résultat historique ni nouveau tarif. D33 : même technicien.

**Complément normatif v0.11 :** D40/RG81 : diagnostic réellement réalisé non pertinent pour réparation peut conduire à fin explicite CU-29 ; diagnostic seulement commencé non facturable comme réalisé. Après fin, aucune investigation incompatible.

