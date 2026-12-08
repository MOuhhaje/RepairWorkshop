# Événements, Jobs et audit — v0.15
Les journaux de transition, mouvements, preuves, corrections, rectifications et investigations D32 sont écrits dans la transaction métier. Un event Laravel après commit n'est pas une preuve durable à lui seul. L'événement décrit un fait passé ; un Job effectue un traitement différé. Les commandes critiques restent synchrones. Aucune obligation de créer un événement pour chaque CRUD.
| Event candidat | Après commit de | Usage facultatif ou nécessaire |
| --- | --- | --- |
| ClientRegistered | TX01 | Déclencher envoi de vérification obligatoire ; stratégie de livraison/retry à définir |
| AccountActivityChanged | TX02-A | Audit obligatoire synchrone ; notification facultative ; révocation 4.7 |
| QuoteSubmitted | TX08 | Notification CU39 facultative |
| QuoteAccepted / QuoteRejected | TX09 | Notification facultative, pas de réservation obligatoire confiée à listener |
| ReservationsUpdated | TX11/TX12 | Lecture/notification éventuelle |
| TechnicalOutcomeDetermined | TX15 | Notification facultative ; pas de finalisation automatique |
| AmountFinalized / AmountRectified | TX16/TX16-R | Notification éventuelle |
| PaymentRecorded / PaymentCorrected | TX17/TX18 | Notification éventuelle, reçu depuis données persistées |
| DeviceReturned | TX22 | Notification facultative |

| Job candidat | Déclencheur | Garde et limite |
| --- | --- | --- |
| SendVerificationEmail | inscription commitée ou renvoi autorisé | recontrôle compte et adresse, token/expiration 4.7 ; aucun secret journalisé |
| ScanReservationsForRetry | Scheduler D44 | sélection des candidats ; fréquence, durée, libération et renouvellement ouverts |
| RetryReservations | candidat planifié | réexécute workflow TX11 ; vérifie version/accord, état, besoins et validité ; lot complet ou rien, jamais démarrer travaux |
| SendBusinessNotification | event commit et CU39 retenu | destinataire autorisé, canal et minimisation des données ; facultatif |
| GenerateAuthorizedExport | demande G si CU40 retenu | recontrôler droit et périmètre à exécution et téléchargement ; facultatif |

AT-13 Database Queue + Scheduler + Mailpit local. Dispatch après commit (Laravel after_commit / afterCommit) pour jobs dépendants de données mutées, mais fenêtre de crash entre commit et publication à traiter (outbox durable ou mécanisme de réconciliation à arbitrer en 4.8). Jobs pouvant être livrés plusieurs fois : identifiant métier stable et relecture gardes ; pas de promesse exactly-once ; retry technique, backoff, timeout et échecs à définir. Aucun job d'encaissement, remboursement, sortie physique, restitution ou démarrage automatique. Scheduler et worker même release ; paramètres D44 ouverts. https://laravel.com/docs/13.x/queues ; https://laravel.com/docs/13.x/scheduling.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

## Consolidation sécurité v0.18
[SEC-02/05/07/11/12](../security-design/README.md) : révocation toutes sessions en désactivation, preuve atomique et journal append-only. Le jeton opaque brut ne doit pas persister dans la queue/failed_jobs ; stratégie de génération/livraison, courses, outbox et idempotence à spécifier 4.8. Aucun job créé.

## Consolidation v0.19 — TR-01–16 / D44-A–F
[Conception transactionnelle](../transaction-design/README.md) : 25 TX préservées, READ COMMITTED/verrous explicites, clés d'intention, outbox, rapprochement et révocation par génération. 48h par défaut, lot UTC, expiration/libération et relance chaque minute. Seuls compléments API : E30/E39/E48/E49/E54/E64/E68/E69/E70/E72 avec Idempotency-Key et E94. Paramètres candidats et autres arbitrages ouverts. Aucun code/test.
