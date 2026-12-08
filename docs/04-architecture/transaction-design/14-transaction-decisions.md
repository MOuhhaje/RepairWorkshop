# Registre TR/D44 v0.19
| ID | Décision explicitement validée |
| --- | --- |
| TR-01 | Transaction atomique détenue par workflow et preuves synchrones |
| TR-02 | READ COMMITTED et verrous explicites |
| TR-03 | Pessimiste pour commandes critiques ; optimiste candidat CRUD |
| TR-04 | Ordre global et identifiants croissants |
| TR-05 | Rollback complet, retries techniques bornés ; trois tentatives candidates |
| TR-06 | Conserver et détailler les 25 TX |
| TR-07 | Lot complet atomique et accord conservé si insuffisance |
| TR-08 | Verrou par pièce, historique et compteurs atomiques |
| TR-09 | Registre technique atomique, clés par intention et réconciliation |
| TR-10 | Idempotency-Key sur E30/39/48/49/54/64/68/69/70/72 ; ETag/If-Match reportés |
| TR-11 | Verrou commun dossier/situation/paiement |
| TR-12 | Précontrôle, confirmation et rapprochement humain ; garde opérationnelle reportée |
| TR-13 | Transactional Outbox et traitement dédupliqué |
| TR-14 | Database Queue et Scheduler ; paramètres exploitation candidats |
| TR-15 | Génération de révocation, garde dernier gérant, consommation atomique jetons |
| TR-16 | Résultat incertain, relecture, aucun replay automatique |
| D44-A | 48h par défaut (172800 s), configurable G, secondes |
| D44-B | Création effective du lot, UTC, comparaison stricte |
| D44-C | Libérer restant, préserver sorties/accord, renouveler nouveau lot |
| D44-D | Scheduler chaque minute, déclenchements complémentaires, priorité d'attente |
| D44-E | Suspendre travaux concernés si besoin non couvert, reprise humaine explicite |
| D44-F | API-E94 PATCH /api/v1/workshop-settings/reservation-duration |
## Arbitrages résiduels
| ID | Ouvert |
| --- | --- |
| TR-O01 | DDL infrastructure sessions/jetons/génération, idempotence/outbox/cache/queue, index et verrous implicites |
| TR-O02 | Deadlock/timeout/backoff, reporting snapshot, prototype MySQL |
| TR-O03 | Bornes métier durée, origine ancienneté, stockage file et équité stricte |
| TR-O04 | Rétention clé/tombstone, format/canonicalisation, snapshot minimal et rapprochement historique |
| TR-O05 | ETag/If-Match, garde temporaire geste, procédures d'exception |
| TR-O06 | Outbox claim/lease, workers, SMTP, livraison jeton sans secret brut persistant |
| TR-O07 | D38 temps/taux/preuves, droits fins, catalogue tests requis D44, fiscalité/rétention |
| TR-O08 | CT-09, charte/variantes, O11/O12, versions/exploitation 4.9 |
FE-O05 résolu au contrat seulement ; FE-O02–04 et FE-O06–12 ouverts. SEC-O01/03/10 partiellement traités ; autres SEC-O conservés. Aucune autre extension API/MPD.
