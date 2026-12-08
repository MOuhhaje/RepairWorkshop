# Registre SEC — décisions validées v0.18

Validation explicite le 8 décembre 2026. Les détails ci-dessous non repris dans la validation explicite sont des modalités candidates ou des conséquences nécessaires des exigences préexistantes ; ils ne constituent pas de nouveaux arbitrages métier.

| ID | Décision validée | Limite / conséquence |
|---|---|---|
| SEC-01 | Database Session Driver | Structure d'infrastructure hors MPD métier ; DDL et exploitation à spécifier. |
| SEC-02 | 30 min d'inactivité, 8 h maximum, rotation et révocation | Expiration serveur indépendante du navigateur ; configuration précise et tests à réaliser. |
| SEC-03 | Argon2id, longueur 15–128 caractères | Paramètres mémoire/temps, métriques et contrôle de mots de passe compromis à définir. |
| SEC-04 | Sanctum même origine, sans replay automatique | Session et CSRF existants ; aucune route ajoutée. |
| SEC-05 | Jeton opaque haché, 24 h, usage unique | Liaison compte/adresse selon CU03 ; format, rotation au renvoi et stockage détaillés candidats. |
| SEC-06 | Rate limiting avec seuils candidats | Aucun seuil numérique rendu normatif par cette validation. |
| SEC-07 | Protection dernier gérant, révocation des sessions | D39 préservée ; auto-désactivation hors dernier gérant à arbitrer ; concurrence 4.8. |
| SEC-08 | RBAC + périmètre + Policies + règles métier | Pas de bypass du gérant, autorité Laravel. |
| SEC-09 | Projections minimales, extensions API séparées | Droits fins FE-O03/04/07/08 et autres écarts non clos. |
| SEC-10 | Protection multicouche et aucun secret exposé | Paramétrage Apache/CSP, secrets et vérifications opérationnelles à préciser. |
| SEC-11 | Snapshots immuables, versionnés et transactionnels | Format exact et intégrité cryptographique renforcée candidats ; pas de signature qualifiée imposée. |
| SEC-12 | Journal append-only, séparation des historiques et politique de rétention | Rétention chiffrée et catalogue exhaustif d'événements à valider. |

## Registre des arbitrages résiduels (SEC-O locaux, non nouvelles D)

| ID | Point ouvert | Suite |
|---|---|---|
| SEC-O01 | DDL sessions/jetons/cache, atomicité révocation et courses de session, sémantique activité, purge | 4.8–4.9 ; aucune migration |
| SEC-O02 | Paramètres Argon2id, mots de passe compromis, récupération, MFA, normalisation e-mail | 4.9 / validation séparée ; pas de nouvelles routes |
| SEC-O03 | Entropie 256 bits/SHA-256, transport du lien, invalidation au renvoi, cadence et stockage de jetons/queues | Modalités candidates ; 4.8–4.9 |
| SEC-O04 | Seuils anti-abus, clés, proxy de confiance, cache et réponse homogène | 4.9 |
| SEC-O05 | Auto-désactivation hors dernier gérant, changement e-mail, workflow récupération | Validation séparée ; aucun endpoint |
| SEC-O06 | Projections T/S, documents, finance/portail et droits fins | FE-O03/04/07/08/09/12, autres écarts préservés |
| SEC-O07 | Références de preuve, justificatifs et pièces jointes éventuelles, preuve temps/taux D38, format base_calcul, contrôle d'intégrité | 4.8 et arbitrage métier ; MPD/API inchangés |
| SEC-O08 | Catalogue journal complet, privilèges SQL, contrôle append-only renforcé, accès, conservation/archivage et effacement conforme | 4.8–4.9 et validation juridique |
| SEC-O09 | Déploiement, TLS, CSP, headers, paramètres cookies, exploitation et contrôles effectifs | 4.9 |
| SEC-O10 | Idempotence, verrouillage, outbox, réconciliation gestes réels, D44 | 4.8 |
| SEC-O11 | CT-09, charte/variantes, O11/O12, fiscalité et autres modalités D45 | inchangés |

D38-A–F, D39–45, AT, AG, BD, BK, API et FE validés préservés. Aucune extension API ou MPD métier validée.

## Consolidation v0.19 — TR-01–16 / D44-A–F
[Conception transactionnelle](../transaction-design/README.md) : 25 TX préservées, READ COMMITTED/verrous explicites, clés d'intention, outbox, rapprochement et révocation par génération. 48h par défaut, lot UTC, expiration/libération et relance chaque minute. Seuls compléments API : E30/E39/E48/E49/E54/E64/E68/E69/E70/E72 avec Idempotency-Key et E94. Paramètres candidats et autres arbitrages ouverts. Aucun code/test.
