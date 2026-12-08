# Erreurs — API-05 validée

`application/problem+json` RFC 9457 : type (URI stable relative `/problems/<code>`), title, status, detail, extensions code, request_id, errors (validation), instance facultative. HTTP et status concordants. Messages localisables, code stable pour Redux ; aucune donnée personnelle, SQL, trace ni détail d’une ressource hors périmètre. 419 convention Laravel non standard, adaptation JSON retenue ; 409 métier, 422 forme. Une insuffisance lors de la tentative complète de réservation est un résultat normal 200/201 avec ATTENTE_PIECES, jamais une erreur annulant l’accord. Une panne avant commit est un échec technique ; résultat réseau incertain ≠ preuve de rollback.

| HTTP | Code | Signification |
| --- | --- | --- |
| 400 | MALFORMED_JSON | Syntaxe illisible |
| 401 | UNAUTHENTICATED | Session absente/expirée |
| 401 | INVALID_CREDENTIALS | Réponse uniforme pour mauvais identifiants/compte inactif à la connexion |
| 403 | FORBIDDEN | Rôle incompatible |
| 403 | EMAIL_NOT_VERIFIED | Compte client non vérifié |
| 403 | ACCOUNT_INACTIVE | Compte désactivé (session existante) |
| 404 | RESOURCE_NOT_FOUND | Ressource absente ou confidentielle hors périmètre |
| 409 | ACTIVE_DOSSIER_EXISTS | RG08 |
| 409 | TECHNICIAN_ALREADY_ASSIGNED | D33 |
| 409 | DIAGNOSTIC_ALREADY_EXISTS | D32 |
| 409 | CONSENT_CONTEXT_CHANGED | Tarif/conditions présentés changés |
| 409 | QUOTE_IMMUTABLE | Version soumise D41 |
| 409 | QUOTE_NOT_CURRENT | Version remplacée |
| 409 | QUOTE_EXPIRED | Échéance atteinte |
| 409 | QUOTE_ALREADY_DECIDED | Décision existante |
| 409 | TRANSITION_NOT_ALLOWED | État incompatible |
| 409 | RESERVATION_INVALID | Réserve non valide, D44 |
| 409 | STOCK_INVARIANT_VIOLATION | Sortie/ajustement impossible |
| 409 | PART_DELETE_FORBIDDEN | API-E93 : historique, dépendance ou compteurs non nuls ; message sans détail confidentiel |
| 409 | EXPENSE_NOT_ADMISSIBLE | Frais sans autorisation/justification ou doublon |
| 409 | ACCEPTED_CAP_EXCEEDED | D27, dépassement bloque |
| 409 | REQUIRED_TESTS_NOT_PASSED | D44 |
| 409 | AMOUNT_NOT_FINALIZABLE | Issue inconnue/absence garde |
| 409 | PAYMENT_AMOUNT_MISMATCH | Somme ≠ dette exacte |
| 409 | PAYMENT_ALREADY_VALID | Paiement valide existe |
| 409 | CORRECTION_ALREADY_EXISTS | Correction unique |
| 409 | RECTIFICATION_FORBIDDEN | Paiement historique/restitution/clôture D43 |
| 409 | BALANCE_NOT_ZERO | Restitution bloquée |
| 409 | CONCURRENT_MODIFICATION | Conflit concurrent |
| 419 | CSRF_TOKEN_MISMATCH | Convention Laravel non standard |
| 422 | VALIDATION_FAILED | Champs invalides ; errors par champ |
| 422 | AMOUNT_OUT_OF_RANGE | Capacité DECIMAL ou format |
| 429 | RATE_LIMITED | Retry-After lorsque connu |
| 500 | INTERNAL_ERROR | Aucune donnée privée ou stack trace |
| 503 | SERVICE_UNAVAILABLE | Indisponibilité ; pas de retry aveugle sur geste réel |

Les conflits d’unicité email/référence peuvent être 409 `DUPLICATE_REFERENCE` ou `DUPLICATE_EMAIL` (proposition ; ne pas divulguer existence du compte dans parcours publics au-delà du besoin métier). 405 méthode non admise, 415 type de contenu non admis : réponses Problem Details gérées globalement, pas répétées dans chaque opération.

## v0.19 — TR-10
| HTTP | Code | Signification |
|---|---|---|
| 409 | IDEMPOTENCY_KEY_REUSED | Même acteur/opération/clé, cible ou contenu différent |
| 409 | IDEMPOTENCY_RESULT_UNAVAILABLE | Résultat connu mais non restituable techniquement ; rapprochement, pas de réexécution |
| 422 | VALIDATION_FAILED | Idempotency-Key manquante/invalide sur les dix opérations, ou durée E94 invalide |
Droits courants contrôlés avant restitution ; 401/403/404 existants. Aucun nouveau code HTTP ; réponses Error409/422 existantes.
