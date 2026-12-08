# Modèle de classes métier — v0.11

Référentiel métier [v0.11](../../02-requirements/00-decisions-regles-metier.md), D01–D45, 87 RG, 46 EF, 42 CU, 10 DA. D32–D38 validées ; D38 valide le report, pas les barèmes. D32 : diagnostic logique unique, investigations tracées, tarif unique. D33 : affectation unique non remplaçable. D34 : devis logique unique, une décision/version. D35 : interventions multiples du même technicien, planification avant sortie, nouvelle autorisation si nécessaire ; pas de réaffectation. D36 : situation financière créée à la finalisation, y compris zéro. D37 : INTERROMPU après début sans conclusion, préserver résultats établis. D38 : précision CUMP, arrondis, remises et frais détaillés ouverts.

## Modèle

30 classes, 64 associations dont 20 compositions, 17 énumérations, 16 groupes CI. RectificationMontant ajoutée comme choix de modélisation proposé pour D43. D33 prévaut sur la variante de réaffectation proposée dans D35. AS-06 et AS-57 : 0..1 côté partie. AffectationTechnicien est une preuve d'attribution initiale, pas un historique de changements. SituationFinanciere a montant/date obligatoires dès création ; NON_FINALISE est une projection d'absence. INTERROMPU ajouté à ResultatTechnique. Les compositions n'impliquent pas suppression en cascade des historiques.

| Vue | Domaine | SVG | PlantUML |
|---|---|---|---|
| DCL-00 | Vue globale | [SVG](DCL-00.svg) | [Source](DCL-00.puml) |
| DCL-01 | Identité et réception | [SVG](DCL-01.svg) | [Source](DCL-01.puml) |
| DCL-02 | Tarification et diagnostic | [SVG](DCL-02.svg) | [Source](DCL-02.puml) |
| DCL-03 | Devis et décisions | [SVG](DCL-03.svg) | [Source](DCL-03.puml) |
| DCL-04 | Interventions et tests | [SVG](DCL-04.svg) | [Source](DCL-04.puml) |
| DCL-05 | Stock et réservations | [SVG](DCL-05.svg) | [Source](DCL-05.puml) |
| DCL-06 | Finance et corrections | [SVG](DCL-06.svg) | [Source](DCL-06.puml) |
| DCL-07 | Annulation, abandon et restitution | [SVG](DCL-07.svg) | [Source](DCL-07.puml) |

- [Source intégrale](DCL-COMPLET.puml)
- [Dictionnaire](01-dictionnaire.md)
- [Associations](02-associations.md)
- [Contraintes](03-contraintes.md)
- [Traçabilité](04-traceabilite.md)

Les SVG reprennent les géométries Graphviz du modèle initial et actualisent les cardinalités et attributs modifiés. Le PlantUML intégral est la référence (les vues détaillées ne reproduisent pas toutes les énumérations). Compilation PlantUML non exécutée. Aucun test applicatif ni migration. D38 et O10–O12 restent à détailler ; types SQL, preuve numérique, délais, droits de lecture fins, CUMP/arrondis, barèmes/remises, motifs de dette et procédure exceptionnelle d'abandon ouverts. Indisponibilité du technicien : blocage/suspension sans changement de technicien ; procédure exceptionnelle hors MVP à arbitrer. Les documents académiques v0.2 restent historiques.


## D39–D45

D39 : gérant seul active/désactive. D40 : fin explicite avant travaux tracée dans HistoriqueStatut, aucune réouverture. D41 : contenu figé dès soumission, remplacement atomique à création effective. D42 : nouvelle intervention après terminaison, même technicien. D43 : preuve RectificationMontant distincte ; aucune rectification après tout paiement historique ou restitution/clôture. D44 : durée configurable et relance automatique à spécifier ; tous tests requis validés. D45 : arbitrages ouverts.
Les types SQL, la preuve et la durée de réservation restent à déterminer. SVG des vues 00/05/06 complétés par panneau, source intégrale normative pour les liens. Voir [DET](../state-diagrams/README.md).
