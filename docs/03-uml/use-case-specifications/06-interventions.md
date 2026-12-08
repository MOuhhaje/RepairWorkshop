# DCU-06 — Interventions techniques — v0.11

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/06-interventions.puml) · [SVG](../use-case-diagrams/06-interventions.svg)

## CU-26 — Réaliser et suivre une intervention

| Champ | Description |
| --- | --- |
| Objectif | Réaliser et suivre travaux autorisés. |
| Acteurs | Technicien affecté |
| Priorité | M |
| Déclencheur | Début/reprise d'intervention. |
| Préconditions | Technicien actif affecté ; dossier ouvert non annulé ; diagnostic après accord numérique ; devis en vigueur accepté ; pièces réservées/sorties requises selon étape. Conditions communes applicables. |
| EF | EF-14, EF-15, EF-46 |
| CA | CA-14, CA-15, CA-46 |

**Scénario nominal**

1. Ouvre dossier.
2. AUX-13 recontrôle droits, accord, état et ressources.
3. Trace début effectif des travaux (garde D24).
4. Réalise travaux autorisés.
5. Enregistre avancement/observations.
6. pièces sorties présumées consommées selon D30 sans seconde écriture de consommation.
7. Passe aux tests si terminé.

**Scénarios alternatifs :** Sans pièce ; attente ; nouvelle panne suspend travaux concernés et CU-17 ; reprise après test échoué autorisé. Retour/perte signalé au stock pour CU-24.

**Exceptions :** Sans accord, non affecté, pièce manquante, annulé, transition invalide ; concurrence annulation/démarrage recontrôlée. Exceptions communes applicables.

**Postconditions :** Travaux tracés ; succès non déclaré avant tests ; pas de consommation séparée.

**Règles métier / contraintes :** RG09, RG10, RG11, RG12, RG13, RG23, RG34, RG35, RG36, RG37, RG46, RG63, RG68, RG70.

**Critères vérifiables :** Démarrage sans accord refusé ; annulé non repris ; après démarrage réceptionniste ne peut annuler ; aucune double consommation.

**Tests proposés :** T01, T26, T58, T59, T69.

**Précisions résiduelles :** Préciser transitions et champs techniques.

---

**Consolidation v0.11 :** D33/D35/RG74,RG76 : planifier une intervention après acceptation avant sortie si nécessaire ; toutes interventions liées au technicien unique. Distinguer planification, remise des pièces et début effectif. Nouvelle intervention pour nouvelle autorisation si nécessaire, sans réaffectation ni double sortie. Technicien inactif : bloquer/suspendre sans remplacement.

**Complément normatif v0.11 :** D42/RG83 : après TERMINEE/ARRETEE, pas de réouverture ; nouvelle intervention pour reprise admissible après terminaison ; même intervention suspendue seulement si conditions rétablies, même technicien. D44 : réserve requise valide, sinon blocage ; modalités de reprise/expiration phase 4.

## CU-27 — Effectuer et enregistrer les tests techniques

| Champ | Description |
| --- | --- |
| Objectif | Valider techniquement l'issue de réparation. |
| Acteurs | Technicien affecté |
| Priorité | M |
| Déclencheur | Fin des travaux ou nouveau test. |
| Préconditions | Technicien affecté ; intervention dans état autorisant test. Conditions communes applicables. |
| EF | EF-15, EF-16 |
| CA | CA-15, CA-16 |

**Scénario nominal**

1. Réalise tests appropriés.
2. Saisit résultats.
3. AUX-14 valide données et trace.
4. Si réussis, fixe résultat succès.
5. Sinon conserve échec/reprise selon issue.

**Scénarios alternatifs :** Reprise autorisée après test échoué ; échec définitif puis CU-28/29.

**Exceptions :** Succès sans tests, données manquantes, dossier non affecté/clos/annulé. Exceptions communes applicables.

**Postconditions :** Résultats conservés ; succès/échec/reprise ; état financier indépendant.

**Règles métier / contraintes :** RG12, RG34, RG36, RG40, RG46.

**Critères vérifiables :** Succès sans tests validés refusé.

**Tests proposés :** T08, T31.

**Précisions résiduelles :** Critères de tests par catégorie à définir.

**Consolidation v0.11 :** D37/RG78 : ECHEC uniquement si résultat technique définitif établi ; INTERROMPU est réservé à l'arrêt sans conclusion après début effectif, jamais assimilé à un test échoué.

**Complément normatif v0.11 :** D42/D44/RG83,RG86 : test sur intervention terminée sans réouverture ; tous tests requis validés avant SUCCES. Test manquant/échoué interdit succès ; reprise admissible nouvelle intervention. Catalogue précis par catégorie à confirmer.

