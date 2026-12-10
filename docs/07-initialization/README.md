# Phase 7 — Initialisation professionnelle
## 7.1 — Plan et compatibilité validés
INIT-01–12 validées explicitement le 10 décembre 2026. Base Git [1f2c519](https://github.com/MOuhhaje/RepairWorkshop/tree/1f2c51922bba79fc712c782fe0bff8bd10b0be6d). Architecture v0.20 + CG, GP-01–14, contrat OpenAPI v0.19 et MPD métier préservés. Les versions correctives sont des références conditionnelles ; aucun runtime ni dépendance installé ou verrouillé. 0/16 FT exécuté. Phase 7.2 préparée uniquement ; aucun projet Laravel/React, conteneur, fichier de configuration exécutable, migration, lockfile ou workflow créé.
- [Registre INIT](01-init-decisions.md)
- [Versions et compatibilité](02-compatibility.md)
- [Monorepo et préparation 7.2](03-monorepo-preparation.md)
- [Topologie et préconditions Docker](04-infrastructure.md)
- [Standards, contrats et CI](05-quality-ci.md)
- [Plan d’initialisation et portes](06-initialization-plan.md)
- [Recette technique FT-01–16](07-foundation-tests.md)
- [Sources, limites et vérification](08-verification.md)
Les documents historiques restent intacts ; ce registre prévaut pour les choix INIT uniquement. GP-01–14 et la baseline de 10 JH du lot B restent inchangés.

## 7.2 — Préparation du monorepo
[Organisation et fichiers racine](09-monorepo-foundation.md). Dossiers réservés avec README, conventions et exemple local Compose ; aucun projet Laravel/React, installation, migration ou fichier Compose exécutable. FT : 0/16. Publication de la phase 7.2 sur branche de travail tant que la fusion 7.1 dans main reste bloquée.

## 7.3 — Laravel Foundation
[Préparation, dépendances et procédure](10-laravel-foundation.md). Scaffold versionné, résolution/lockfile/démarrage bloqués par runtime absent. Aucun test réussi déclaré, FT 0/16. React et modules métier intacts.

## 7.4 — React Foundation
[Scaffold, configuration et procédure](11-react-foundation.md). Versions conditionnelles, 5 tests préparés, 0 exécuté. Installation Laravel/React et génération lockfiles reportées à Docker 7.5. Aucune feature métier, FT 0/16.

## 7.5 — Docker Infrastructure
[Compose, procédure et preuves](12-docker-foundation.md). 7 services définis ; 5 par défaut, jobs différés. 21+7 contrôles locaux ciblés, aucune certification FT ; résolution et preuves Docker via workflow ciblé / poste autorisé. Aucun DDL ou déploiement.

Résultat réel : backend indépendant SUCCESS, frontend bloqué audit Router 6.30 ; INIT-R01 proposé. Voir [preuves et digests](12-docker-foundation.md#résultat-backend-indépendant--48610714175-commit-1e645ec).


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures historiques, URL métier et règles intactes ; cahier OFPPT distinct, non bloquant. Validation réelle à établir. Utiliser la branche chore/next-foundation, le port interne 3000 et les scripts Docker existants. Aucune migration ni feature métier.

## 7.6 — Quality & API Contract
[Plan, preuves initiales et contrôles](13-quality-api-contract.md). INIT-R02 consolidé ; qualité du contrat et reproductibilité en cours de vérification.

Résultat de consolidation : 4792e8d, locks et 5 digests versionnés ; contrôles applicatifs réussis. QA-C01 (nom composant accentué) bloque le lint spec ; contrat non modifié. Phase 7.6 ouverte.

QA-C01 validé : [contrat actif v0.19.1](../04-architecture/api-design/openapi-v0.19.1.yaml), historique conservé. Génération isolée et contrôle de dérive préparés, preuves à consigner.

**7.6 clôturée pour le socle :** QA-C01 corrigé, Redocly spec/recommended 0 erreur, 2 avertissements suivis, 6/6 gardes, types et lock versionnés, vérification sur clone propre réussie. Voir [preuves](13-quality-api-contract.md). Pipeline permanent 7.7 et tests métier futurs.

## 7.7 — Continuous Integration
[CI permanente et stratégie release](14-continuous-integration.md) ; workflows ponctuels archivés, prototype séparé. Résultats réels à consigner, protection main non appliquée (permissions), pas de déploiement.

7.7 : CI permanente publiée, tests applicatifs/contrat et secrets réussis ; scan images bloque sur CI-S01 (11 occurrences critiques au premier run), inventaires de locks complets après CI-S02. Protection main non appliquée (403). Voir [preuves](14-continuous-integration.md).

## 7.7.1 — Docker Security Hardening
[Rapport et preuves](15-docker-security-hardening.md). Candidat 4 : zéro CRITICAL, 91 HIGH, 10 groupes de contrôles réussis. Protection main active (ruleset 29221764). Références verrouillées intégrées à la branche de fondation ; validation CI permanente sur le nouveau SHA requise avant clôture de CI-S01. Recette 7.8 et arbitrages ouverts conservés.

**7.7 validée** sur 6ee91fa (push et PR CI SUCCESS, 0 CRITICAL ; CI-S01 clôturé, CI-S03 ouvert avant release). Protection main active.

## 7.8 — Recette technique
[Matrice et recette complémentaire](16-foundation-acceptance.md). Tests navigateur, HMR, build, isolement/restart DB et SMTP supplémentaires ; FT-09/12 bloqués par DDL, FT-11/15 partiels. Aucune migration ni fusion.

## 7.8.1 — Infrastructure de base de données
[FT-DDL-01](17-technical-database-infrastructure.md) : 12/16 FT OK sur 27672c4 ; cinq propositions de migrations techniques inactives, hors MPD et hors découverte automatique. Validation explicite nécessaire avant promotion et exécution MySQL jetable ; aucune fusion.

FT-DDL-01 autorisé explicitement : cinq migrations techniques activées, recette MySQL jetable uniquement ; résultats à établir. Aucun DDL métier, déploiement ou fusion.
