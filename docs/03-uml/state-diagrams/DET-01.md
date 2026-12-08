# DET-01 — Utilisateur

Base initiale : v0.10, commit `00a2c0decebef1ab45b9570bbadac998f99f8a54`.

Projection de actif et emailVerifieLe ; rôle unique. Les états CLIENT_* sont dérivés, et INTERNE_ACTIF ne présuppose pas une obligation de vérification e-mail interne.

![DET-01](DET-01.svg)

[Source PlantUML](DET-01.puml) · [SVG](DET-01.svg)

## États

| État | Signification |
| --- | --- |
| CLIENT_NON_VERIFIE | Compte client actif, e-mail non vérifié ; accès limité au parcours de vérification. |
| CLIENT_VERIFIE | Compte client actif, e-mail confirmé ; accès métier selon session et propriété. |
| CLIENT_INACTIF_NON_VERIFIE | Compte client désactivé, sans vérification acquise. |
| CLIENT_INACTIF_VERIFIE | Compte client désactivé, vérification historique conservée. |
| INTERNE_ACTIF | Compte interne actif ; rôle interne unique et droits associés. |
| INTERNE_INACTIF | Compte interne désactivé. |

## Transitions autorisées

`I` = entrée dans le cycle : les événements de création et leurs gardes sont des préconditions externes à l’instance ; dans PlantUML, le nœud initial n’a pas de déclencheur. Même source et cible = événement interne sans réentrée ; aucune mutation si garde fausse. `PARCOURS` = composite, pas valeur métier. Toutes opérations protégées recontrôlent acteur actif, rôle, ressource et phase au moment de l’écriture. Les gardes détaillées complètent les étiquettes courtes du SVG.

| ID | Source | Destination | Événement | Garde | Action | RG | Tests existants |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DET-01-T01 | I | CLIENT_NON_VERIFIE | inscrire | e-mail unique, données valides, rôle CLIENT | Créer compte et nouvelle fiche atomiquement ; aucun rattachement historique ; envoyer lien après commit | RG01,RG43,RG44,RG57 | T21,T22,T46 |
| DET-01-T02 | I | INTERNE_ACTIF | creerCompteInterne | gérant autorisé, e-mail unique, rôle interne unique ; création active | Créer compte interne selon politique d'activation | RG01,RG02,RG58 | T47 |
| DET-01-T03 | CLIENT_NON_VERIFIE | CLIENT_VERIFIE | verifierEmail | lien valide, non utilisé, non expiré, lié au compte actif | Horodater vérification et invalider lien atomiquement | RG43,RG57 | T46 |
| DET-01-T04 | CLIENT_NON_VERIFIE | CLIENT_NON_VERIFIE | renvoyerLien | compte admissible, modalité de renvoi à définir | Conserver compte non vérifié ; échec messagerie sans suppression | RG43,RG57 | T46 |
| DET-01-T05 | CLIENT_NON_VERIFIE | CLIENT_INACTIF_NON_VERIFIE | desactiver | gérant actif autorisé | Bloquer accès ; conserver données et historique | RG03,RG58,RG80 | T10,T86 |
| DET-01-T06 | CLIENT_VERIFIE | CLIENT_INACTIF_VERIFIE | desactiver | gérant actif autorisé | Bloquer accès sans effacer vérification | RG03,RG58,RG80 | T10,T86 |
| DET-01-T07 | CLIENT_INACTIF_NON_VERIFIE | CLIENT_NON_VERIFIE | activer | gérant actif autorisé | Réactiver sans accorder de vérification | RG03,RG43,RG80 | T10,T46,T86 |
| DET-01-T08 | CLIENT_INACTIF_VERIFIE | CLIENT_VERIFIE | activer | gérant actif autorisé | Réactiver en conservant preuve e-mail si adresse inchangée | RG03,RG57,RG80 | T10,T46,T86 |
| DET-01-T09 | INTERNE_ACTIF | INTERNE_INACTIF | desactiver | gérant autorisé | Bloquer accès protégé ; si technicien, bloquer actions des dossiers affectés sans remplacement | RG03,RG58,RG74 | T10,T85 |
| DET-01-T10 | INTERNE_INACTIF | INTERNE_ACTIF | activer | gérant autorisé | Restaurer accès selon rôle et ressource ; pas de reprise automatique des travaux | RG03,RG58,RG74 | T10,T85 |

## Transitions interdites

| Tentative | Résultat attendu | RG | Tests existants (liens, pas preuve exhaustive) |
| --- | --- | --- | --- |
| Connexion ou accès métier depuis un compte inactif | Refus ; aucun accès protégé. | RG03 | T10 |
| Client non vérifié → accès métier ou nouveau dossier | Refus ; vérifier avant ouverture. | RG43,RG65 | T46,T60 |
| Lien expiré, réutilisé, falsifié, tiers | Refus ; pas de modification de preuve. | RG57 | T46 |
| Inscription avec rôle interne ou cumul de rôles | Refus ou rôle CLIENT seul ; jamais élévation. | RG02,RG43 | T21,T47 |
| Nouveau compte → rattacher ancien dossier | Interdit, même coordonnées identiques. | RG44 | T22 |

| Tentative contraire aux règles v0.11 | Refus sans mutation incohérente. D39/RG80 : gérant seul active/désactive comptes clients et internes. Compte inactif ne vérifie pas son e-mail ; réactivation conserve preuve si adresse inchangée. Historique, affectation et dette préservés. | RG80 | T86 |

## Traçabilité

| Référentiel | Liens |
| --- | --- |
| CU | CU-01,CU-02,CU-03,CU-04,CU-07 |
| EF | EF-01,EF-02,EF-03,EF-06,EF-31 |
| DA | DA-01,DA-02 |
| DS | DS-01,DS-02,DS-08,DS-15 |
| DEC | D02,D05,D12,D20,D23,D25,D33,D39 |
| CLASSES | Utilisateur,Client,AffectationTechnicien |

## Conventions et questions ouvertes — v0.11

D39/RG80 : gérant seul active/désactive comptes clients et internes. Compte inactif ne vérifie pas son e-mail ; réactivation conserve preuve si adresse inchangée. Historique, affectation et dette préservés.

D45 : paramètres techniques et opérationnels non résolus explicitement ouverts ; voir [invariants](02-invariants-et-arbitrages.md). États dérivés non imposés comme colonnes.
