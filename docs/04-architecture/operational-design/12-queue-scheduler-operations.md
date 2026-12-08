# Traitements asynchrones — OP-16
D44 expiration/libération et relance chaque minute + signal entrée/libération, besoins relus TX11/12 et reprise T explicite. Database Queue, Scheduler, Transactional Outbox ; superviseur/redémarrage même release, heartbeat et retard. Dispatcher outbox chaque minute candidat, claim/lease, publication avant marque, livraison répétée possible ; dédupliquer event_id et recontrôler gardes, preuve dans TX source. Aucune promesse exactly-once SMTP. Aucun secret brut persistant en queue/outbox/failed_jobs, stratégie émission/livraison jeton ouverte.
| Paramètre | Valeur candidate |
| --- | --- |
| Workers | 1 |
| Timeout job standard | 60 s |
| retry_after | 90 s |
| Tentatives totales | 3 |
| Backoff | 10 puis 60 s |
| Nettoyage sessions | quotidien |
| Contrôle jobs bloqués | chaque minute |
| Outbox lease, mutex cache, batch | à calibrer |
Timeout < retry_after, marge et durée lease suffisantes, adapter jobs longs avant activation. Ces valeurs restent candidates et précisent le backoff TR-14 (deux délais pour trois tentatives). Vérifier lock/heartbeat et expiry logique indépendamment scheduler ; pas de retry métier aveugle. Failed jobs : alerte, diagnostic et autorisation/relecture avant reprise ; jamais encaisser, rembourser, sortir/remettre appareil ou démarrer réparation automatiquement. DDL technique, rétention et SMTP ouverts. DOP-09.
