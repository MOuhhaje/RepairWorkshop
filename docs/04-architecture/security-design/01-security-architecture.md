# Architecture de sécurité — SEC-08/10

## Frontières de confiance
Navigateur non fiable → Apache HTTPS même origine → Laravel (session, CSRF, limitation) → Policy et périmètre → Form Request/DTO → workflow et recontrôle transactionnel → MySQL. Les guards React ne sont qu'ergonomiques ; toute donnée reçue du navigateur, y compris ULID, rôle prétendu, horloge, montant ou statut, reste non fiable. Le réseau interne, worker et scheduler n'obtiennent pas de droit humain implicite.

| Frontière | Contrôle | Refus / effet |
|---|---|---|
| Client/Apache | HTTPS, origine commune, limites de corps, headers | Aucun fallback HTML pour API |
| Apache/Laravel | Proxy de confiance explicite, session, CSRF, throttling | 401/419/429 selon contrat |
| Identity / modules | Compte actif, vérification client, rôle unique | 403 rôle/non vérifié ; 401 après révocation |
| Objet/collection | Scope avant recherche, compte et pagination, Policy | 404 confidentiel ; pas de total hors périmètre |
| Commande | Validation stricte, DTO allowlist, gardes de phase | 422/409 sans écriture partielle |
| Transaction | Relire acteur et objets, contraintes, preuve durable | Rollback complet ; concurrence 4.8 |
| Sortie | Resource/projection explicite, erreur nettoyée | Aucune sérialisation de secret ni Eloquent brut |
| Jobs et logs | Acteur système borné, relecture droits/état, séparation | Pas de commande physique rejouée ; pas de preuve après commit seule |

## Menaces principales
Usurpation de session et compte, CSRF, XSS, injection SQL/CSV, BOLA/IDOR, abus d'inscription, falsification d'accord ou de montant, lecture transversale et journalisation de secrets. Les [mesures](05-data-protection-owasp.md) et [scénarios](08-security-tests.md) répondent à ces risques, sans prétendre les éliminer intégralement.

DSEC-01 illustre les frontières ; DSEC-02 le cycle session ; DSEC-03 le flux Sanctum ; DSEC-04 la preuve. L'architecture reste monolithe modulaire, sans nouveau service ni API. Détails verrous, retry, outbox, réconciliation 4.8 ; durcissement et exploitation 4.9.
