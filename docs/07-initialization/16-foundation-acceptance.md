# Phase 7.8 — Recette technique du socle
Ouverte le 10 décembre 2026 sur base 6ee91fa (CI permanente verte push et PR). [Spécification FT-01–16](07-foundation-tests.md) ; INIT-R02 adapte FT-07 à Next standalone et FT-10 au routage App Router / 404 des pages non réalisées. Aucun changement des exigences métier, OpenAPI v0.19.1, MPD ou arbitrages. La recette supplémentaire ne remplace pas CI gate.
## Matrice initiale (avant exécution supplémentaire)
| FT | État initial | Preuve / reste |
|---|---|---|
| FT-01 | OK sur 6ee91fa | Clone propre, 3 locks intacts, installations réelles |
| FT-02 | OK sur 6ee91fa | 6 pins cohérents et versions runtime vérifiées |
| FT-03 | OK sur 6ee91fa | Extensions/plateforme, PDO MySQL 8.4.13 UTC InnoDB |
| FT-04 | OK sur 6ee91fa | Audits Composer/npm sans avis et locks inchangés |
| FT-05 | OK sur 6ee91fa | /up et service healthy, distinct de disponibilité métier/DB |
| FT-06 | OK sur 6ee91fa | Next typegen + TS strict |
| FT-07 | PARTIEL | Build réussi ; vérification standalone/assets et secrets fictifs |
| FT-08 | PARTIEL | RTL/Vitest réussis ; navigateur, clavier, CSS et thème |
| FT-09 | BLOQUÉ | 5/7 services actifs ; jobs conditionnés au DDL |
| FT-10 | PARTIEL | 15 HTTP réussis ; HMR navigateur et reload |
| FT-11 | PARTIEL | Réseaux privés attendus ; vérifier connexion interdite et restart, sans créer de table |
| FT-12 | BLOQUÉ | Tester SMTP/Mailpit ; worker/scheduler et reprise attendent DDL |
| FT-13 | OK sur 6ee91fa | 6 gardes, spec/drift, historique intact ; deux avertissements ouverts |
| FT-14 | OK sur 6ee91fa | Pint, Larastan, ESLint, Prettier |
| FT-15 | PARTIEL | 3 PHPUnit et 5 Vitest réussis ; PHPUnit ne touche pas MySQL, PDO distinct |
| FT-16 | OK sur 6ee91fa | Deux CI SUCCESS ; relancer sur tête finale |
PARTIEL = preuve limitée, non OK au sens INIT-12. Les preuves sur 6ee91fa ne sont pas attribuées à un SHA ultérieur sans nouvelle exécution. Aucun FT intégral déclaré si préconditions manquantes.
## Recette complémentaire
Workflow foundation-acceptance.yml en lecture seule, checkout sans identifiants persistés, copie git archive jetable pour HMR (modification et restauration de la copie seulement), cinq services, aucun job activé, aucun DDL ou données métier. Playwright 1.51.0 (version du QA prototype existant), Chromium ; assertions thème/clavier/CSS, changement HMR effectif, F5 sur route indisponible. Build standalone et recherche de secrets de fixture dans les assets publics seulement ; pas de preuve exhaustive. MySQL : vérifier réseau, ports, connexion directe interdite, volume, UUID stable après restart et schéma vide ; pas de persistance de ligne sans autorisation. SMTP Laravel vers Mailpit fictif. Résultats et captures non secrètes en artefact. La réussite de ce workflow ne clôture pas FT-09/11/12/15 ; validation technique complète et fusion restent bloquées jusqu'aux préconditions et revue. Aucune migration ni déploiement.

## Premier run complémentaire — 48629515611, b36fe7d
[Exécution](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48629515611) FAILURE ; CI permanente push/PR verte selon GitHub. Installation et 10 groupes de checks PASS. FT-07 : standalone/server.js présent, 23 assets publics contrôlés, aucun secret de fixture détecté. FT-08 : KO, premier Enter sur Sombre, aria-pressed reste false (cause à établir : hydratation, événement ou chargement des assets). FT-10 HMR non atteint. FT-11 : réseau privé, port non publié, connexion gateway→DB refusée, volume nommé, UUID stable après restart et 0 table avant/après ; persistance de lignes non testée, DDL non autorisé. FT-12 : SMTP Laravel et réception Mailpit PASS ; worker/scheduler toujours bloqués. [Artefact 16447606031](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48629515611/artifacts/16447606031). Correctif de recette : attendre l'effet client déjà existant (style colorScheme), vérifier focus et touches réelles, recueillir erreurs navigateur/réseau/capture et logs gateway/frontend ; pas de contournement des assertions. Le verdict est à vérifier sur le prochain SHA. Aucune modification applicative ou DDL.

## Deuxième run complémentaire — 48630439676, baf9fbc
[Exécution](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48630439676) FAILURE : FT-07 PASS, réseau/UUID DB et SMTP PASS ; hydratation client non atteinte, timeout 30 s. Les logs navigateur et Apache concordent : GET /_next/hmr?id=… retourne 404 à répétition, tandis que les assets Next JS/CSS retournent 200. Le gateway n'autorisait que /_next/webpack-hmr. Correctif : proxy WebSocket GET strict vers frontend:3000 pour /_next/hmr et route historique ; garde Origin loopback conservée, query conservée par substitution Apache, refus sans Origin / Origin externe / sans upgrade / sous-chemin arbitraire vérifiés par quatre assertions HTTP ajoutées. Playwright observe l'endpoint réel et exige changement/restauration visible et nouvelles frames, ainsi que les assertions clavier et hydratation existantes. 19 assertions HTTP attendues (15 précédentes + 4), aucun élargissement générique du proxy. Hypothèse : le WebSocket bloqué empêchait l'hydratation ; résultat à confirmer sur le prochain SHA, aucun succès anticipé. Aucune modification de contrat, MPD, DDL ou code métier.

## Troisième run — 48631329891, 27672c4
[Recette](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48631329891) SUCCESS ; [push](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48631329040) et [PR](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48631338388) CI SUCCESS, 0 CRITICAL/91 HIGH. 19 HTTP PASS, 10 groupes CHECK PASS, FT-07 standalone et 23 assets sans secret de fixture détecté, FT-08 clavier/thème/reload PASS, FT-10 HMR WebSocket réel/changement/restauration/F5 404 PASS. Réseau DB privé, port non publié, UUID stable après restart et zéro table, SMTP Laravel→Mailpit PASS. [Artefact 16447912307](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48631329891/artifacts/16447912307), SHA256 déclaré c2c76461ec05eaeedccb1042c364c7c017455425d5294cff0d8aa0abbbb28a73. 12/16 OK selon matrice initiale ; FT-09/12 BLOQUÉS, FT-11/15 PARTIELS. Le workflow vert ne certifie pas les tests reportés. Proposition FT-DDL-01 [phase 7.8.1](17-technical-database-infrastructure.md) en attente d'accord explicite ; aucun DDL ni activation jobs.
