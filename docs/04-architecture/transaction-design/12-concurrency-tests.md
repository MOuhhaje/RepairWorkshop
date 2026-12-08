# 27 TRT candidats
| ID | Scénario | Attendu | Lien |
| --- | --- | --- | --- |
| TRT-01 | Deux ouvertures appareil | Un actif | T11 |
| TRT-02 | Deux affectations | Unique immuable | T76 |
| TRT-03 | Acceptation vs remplacement | Version courante ; historique préservé | T90/T91 |
| TRT-04 | Lots multi-références | Tout ou rien | T29/T50 |
| TRT-05 | Sorties concurrentes | Quantité admissible | T51 |
| TRT-06 | Expiration vs sortie | Refus à échéance | T97 |
| TRT-07 | Deux relances | Pas double lot | T98 |
| TRT-08 | Libération vs annulation | Pas double libération | T41 |
| TRT-09 | Retours/pertes concurrents | Cumul <= sortie | T51 |
| TRT-10 | Entrées concurrentes | CUMP exact | T32 |
| TRT-11 | E93 vs dépendance | Pas orphelin | FE-11 |
| TRT-12 | Double finalisation zéro | Situation unique | T81 |
| TRT-13 | Double encaissement | Un paiement valide DB | T30 |
| TRT-14 | Double remboursement | Correction unique | T54 |
| TRT-15 | Rectification vs paiement | Montant exact | T95 |
| TRT-16 | Rectification vs restitution | Gardes atomiques | T95 |
| TRT-17 | Démarrage vs annulation | Rôle/phase relus | T69 |
| TRT-18 | Deadlock injecté | Rollback/retry borné | TR-05 |
| TRT-19 | Lock wait timeout | Rollback entier | TR-05 |
| TRT-20 | Même clé concurrente ou réponse perdue | Un effet, résultat autorisé | TR-09 |
| TRT-21 | Même clé autre cible/corps | 409 ; tester expiration/révocation | TR-10 |
| TRT-22 | Crash après commit avant publication | Outbox récupérable | TR-13 |
| TRT-23 | Job répété | Déduplication/garde | TR-14 |
| TRT-24 | Deux désactivations G | Un G actif | SEC-T11 |
| TRT-25 | Session tardive | Génération refusée | SEC-T04 |
| TRT-26 | Deux consommations jeton | Une seule | SEC-T09 |
| TRT-27 | Geste + réseau incertain | Rapprochement sans replay | FET-07 |
MySQL 8.4 réel, connexions indépendantes et barrières explicites, deux ordres, rollback, journal et invariants après commit. SQLite/mock ne démontrent pas concurrence. Sous-cas E94 : G seul, durée positive représentable, défaut 48h, nouveaux lots modifiés et historiques intacts, trace ; T97/98. Contrat 10 headers : absent 422, différence 409, résultat autorisé ; autres opérations inchangées. T99 catalogue ouvert. 100 T/16 FET/20 SEC-T inchangés. Aucun test exécuté.
