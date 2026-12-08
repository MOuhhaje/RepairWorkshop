# DET-03 — Diagnostic

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Cycle du diagnostic logique du dossier. ABSENT et ACCORD_ACQUIS sont des projections avant création éventuelle du Diagnostic ; EN_COURS et REALISE dérivent de commenceLe/realiseLe. Aucun nouveau tarif ni état persisté imposé.

![DET-03](DET-03.svg)

[Source PlantUML](DET-03.puml) · [SVG](DET-03.svg)

## États

| État | Signification |
| --- | --- |
| ABSENT | Aucun diagnostic commencé ; pas d'accord numérique valide enregistré. |
| ACCORD_ACQUIS | Accord numérique historique acquis ; diagnostic non commencé. |
| EN_COURS | Diagnostic logique commencé, pas encore réalisé. |
| REALISE | Réalisation tracée ; tarif historique dû une seule fois. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-03-T01 | I | ABSENT | ouvrirDossier | dossier admissible | Aucun diagnostic facturable | RG10,RG73 | T34,T74 |
| DET-03-T02 | ABSENT | ABSENT | presenterOuRefuserTarif | tarif communiqué ; pas d'accord valide | Conserver absence d'accord ; aucune réalisation ni facturation | RG39,RG66 | T34,T61 |
| DET-03-T03 | ABSENT | ACCORD_ACQUIS | accepterTarif | client propriétaire actif vérifié, accord explicite, tarif applicable et dossier admissible ; dossier sans fin explicite | Créer AccordDiagnostic, montant et horodatage figés | RG49,RG66,RG80,RG81 | T61,T70,T86,T87 |
| DET-03-T04 | ACCORD_ACQUIS | EN_COURS | commencerDiagnostic | technicien unique actif affecté, dossier non annulé/clos, accord antérieur ; dossier sans fin explicite | Créer ou démarrer unique diagnostic logique, dater commencement | RG09,RG10,RG73,RG74,RG80,RG81 | T34,T74,T85,T86,T87 |
| DET-03-T05 | EN_COURS | EN_COURS | ajouterInvestigation | même technicien actif, dossier admissible ; dossier sans fin explicite | Tracer constats supplémentaires, pas de second diagnostic | RG73,RG74,RG80,RG81 | T74,T86,T87 |
| DET-03-T06 | EN_COURS | REALISE | finaliserDiagnostic | prestation effectivement réalisée, auteur autorisé, dossier non annulé/clos ; dossier sans fin explicite | Dater réalisation ; figer résultat historique ; tarif facturable une fois | RG39,RG66,RG73,RG80,RG81 | T23,T74,T86,T87 |
| DET-03-T07 | REALISE | REALISE | ajouterObservation | dossier ouvert, même technicien actif, observation complémentaire autorisée | Tracer sans écraser constats historiques ni facturer à nouveau | RG73,RG74 | T74 |
| DET-03-T08 | ACCORD_ACQUIS | ACCORD_ACQUIS | modifierTarifCourant | gérant modifie configuration catégorie | Accord historique inchangé (événement externe au diagnostic) | RG39,RG49,RG66 | T33,T70 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| ABSENT → EN_COURS ou REALISE | Diagnostic sans accord interdit. | RG10,RG66 | T34,T61 |
| Personnel ou tiers → ACCORD_ACQUIS | Refus, seul propriétaire vérifié. | RG66 | T61 |
| REALISE → second diagnostic ou second tarif | Interdit ; observations tracées sans double facturation. | RG39,RG73 | T74 |
| Accord acquis → montant modifié rétroactivement | Interdit ; tarif courant distinct. | RG49,RG66 | T33,T70 |
| Diagnostic commencé → réalisé après annulation ou clôture | Interdit ; garder historique de réalisation réelle antérieure. | RG13,RG35,RG73 | T59,T72 |

| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D40/RG81 : fin explicite du dossier interdit accord, début ou finalisation ultérieure incompatible ; diagnostic seulement commencé non facturable. D39 : client et technicien actifs. | RG80,RG81 | T86,T87 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-10,CU-11,CU-12,CU-13,CU-42 |
| EF | EF-09,EF-15,EF-32,EF-36,EF-37,EF-45 |
| DA | DA-03,DA-10 |
| DS | DS-03,DS-09,DS-12 |
| DEC | D07,D15,D24,D26,D32,D33,D39,D40 |
| CLASSES | Diagnostic,AccordDiagnostic,TarifDiagnostic,DossierReparation,AffectationTechnicien |

## Conventions et questions ouvertes — v0.11

D40/RG81 : fin explicite du dossier interdit accord, début ou finalisation ultérieure incompatible ; diagnostic seulement commencé non facturable. D39 : client et technicien actifs.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
