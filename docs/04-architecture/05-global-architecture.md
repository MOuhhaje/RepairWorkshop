# Architecture globale — v0.13

Phase 4.2 validée le 8 décembre 2026. Base : [v0.12](https://github.com/MOuhhaje/RepairWorkshop/tree/6c1bf3163bbd03027fcf9ebf6c770aa32c461aab/docs). D01–D45 et AT-01–AT-16 inchangés. [ADR](adr/README.md).

| ID | Domaine | Décision validée |
| --- | --- | --- |
| AG-01 | Architecture globale | Monolithe modulaire Laravel + SPA React |
| AG-02 | Organisation interne | Architecture multicouche pragmatique inspirée de Clean Architecture |
| AG-03 | Modules métier | Neuf modules métier et composants transversaux selon le catalogue proposé |
| AG-04 | Coordination | Workflows inter-modules synchrones, transactions communes et Jobs pour traitements différés |
| AG-05 | Dépôt | Monorepo avec backend/ et frontend/ |
| AG-06 | Frontend | Feature-based Architecture avec app/, features/ et shared/ |
| AG-07 | Entrée HTTP | Même origine, passerelle unique, API /api/v1 et fallback SPA distinct |
| AG-08 | Serveur et Compose | Apache + PHP et topologie Compose à adapter |
| AG-09 | Réseaux | Réseaux edge/application, exposition locale de la passerelle et de Mailpit uniquement |
| AG-10 | Persistance et disponibilité | Volumes persistants, healthchecks et migrations contrôlées séparément |
| AG-11 | Production | SPA statique + Laravel + scheduler + worker + MySQL privé ; fournisseur ouvert |
| AG-12 | Environnements | Development, Testing et Production isolés |

## Comparaison
| Option | Atout | Limite | Choix |
| --- | --- | --- | --- |
| MVC classique | Démarrage simple | Couplage croissant | Non retenu seul |
| Monolithe modulaire | Transactions communes, séparation métier | Discipline des dépendances | Retenu |
| Clean/hexagonale stricte | Isolation et testabilité | Coût d'abstractions | Principes retenus, pas stricte |
| Microservices | Déploiements indépendants | Transactions distribuées, réseau et coût | Non retenus |
| Événementiel distribué | Découplage temporel | Cohérence éventuelle des écritures critiques | Non retenu ; jobs internes différés |

Pondérations indicatives (30/20/20/10/15/5 % : intégrité, maintenabilité, simplicité développement, testabilité, déploiement, évolutivité). Notes estimées sur 5 : MVC 4.05, modulaire 4.75, Clean stricte 4.2, microservices 2.6. Pas de benchmark. Une architecture multicouche organise le code d'un monolithe, ce n'est pas un mode de déploiement.

## Couches
| Couche | Responsabilité |
| --- | --- |
| React SPA | Router v6, Bootstrap, Redux slices/thunks/selectors, Axios ; URL pour filtres, local pour formulaires ; pas d'autorité métier. |
| Passerelle Apache | Même origine, distribution SPA/proxy ; pas d'accès direct MySQL. |
| HTTP Laravel | Controllers, Form Requests, Resources, Sanctum, Policies ; rôle/ressource/phase. |
| Application | Cas d'utilisation, propriétaire de transaction, orchestration des contrats publics. |
| Métier | Invariants, calculs et transitions, propriété logique des écritures. |
| Infrastructure | Eloquent, MySQL, stockage privé, queue et mail. |
| Lecture | Projections autorisées, documents, KPI et historiques, pas de seconde vérité. |
| Scheduler/Worker | Déclenchement/consommation jobs et réutilisation des cas d'utilisation. |

Les modules ne dépendent pas de contrôleurs ni des workflows et ne mutent pas les détails internes d'autres modules. Les contrats publics et workflows évitent les cycles ; lectures inter-domaines via contrats/projections. Pas d'HTTP inter-modules. Eloquent permis dans modules, pas d'interface/repository/DTO artificiels. Les noms de classes techniques restent indicatifs.
## Workflows critiques
| Workflow indicatif | Modules coordonnés | TX |
| --- | --- | --- |
| OpenRepairCase | Identity, Reception, Dossiers | TX03 |
| AcceptDiagnosticTerms | Identity, Dossiers, Diagnostic | TX05 |
| AcceptQuote | Identity, Quotes, Stock, Dossiers | TX09 |
| ReviseQuote | Quotes, Stock, Interventions, Dossiers | TX10 |
| IssueParts | Stock, Interventions, Dossiers | TX12 |
| StartIntervention | Dossiers, Quotes, Stock, Interventions | TX14 |
| FinalizeAmount | Dossiers, Diagnostic, Quotes, Stock, Finance | TX16 |
| FinishWithoutRepair | Dossiers, Diagnostic, Quotes, Interventions, Stock | TX16-F |
| RectifyAmount | Finance, Dossiers | TX16-R |
| CancelRepairCase | Dossiers, Interventions, Stock | TX19 |
| ReturnDevice | Dossiers, Finance, Stock | TX22 |
| RetryReservations | Quotes, Stock, Dossiers, Settings | TX11 / D44 |

22 frontières initiales + 3 compléments v0.11 restent des frontières logiques ; aucune nouvelle TX validée ici. Les écritures atomiques partagent une connexion MySQL. Manque de stock : accord client conservé, aucune réserve partielle ; erreur technique avant commit : aucune confirmation fictive. Découpage exact TX09 et reprise à arbitrer 4.8. Jobs non critiques après commit, revalidation/idempotence, jamais démarrage automatique de réparation. Aucun verrou pendant une action humaine, aucun geste physique répété aveuglément.

## Risques
Surarchitecture : limiter abstractions. Cycles : contrats/workflows. Doubles jobs : gardes/idempotence. Fallback API : séparation routes et tests F5/JSON. Perte données : sauvegarde/restauration. Fuite : droits serveur, secrets isolés. Hébergeur : vérifier capacités. [Arbitrages ouverts](04-open-architecture-decisions.md). [Diagrammes](diagrams/README.md).
