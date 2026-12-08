# Authentification, sessions et comptes — SEC-01–04/07

## Session
Database Session Driver validé. La table d'infrastructure sessions est distincte des 31 tables métier ; pas de DDL. Structure candidate : identifiant opaque, référence utilisateur interne indexée, données de session minimales, dernière activité et référence à l'instant d'authentification initial. Un index par utilisateur facilite la révocation. Ne jamais retourner ces identifiants dans JSON, logs ni Redux. Le TTL du driver ne suffit pas à la limite absolue : vérifier côté serveur les deux bornes à chaque requête protégée ; une rotation ne réinitialise pas l'instant initial. À l'échéance (>=), session refusée et invalidée. Le nettoyage physique peut être différé, jamais l'expiration logique. Activité et politique de polling à préciser ; pas de keepalive caché destiné à contourner l'inactivité.

| Paramètre | Statut |
|---|---|
| 30 min d'inactivité / 8 h absolues | Validé |
| Rotation à l'authentification, révocation | Validé |
| HttpOnly cookie session, Secure en HTTPS, SameSite=Lax, host-only, Path=/ | Modalités candidates de durcissement ; XSRF-TOKEN doit rester lisible par Axios |
| Nom repairworkshop_session ; remember-me désactivé | Candidats |
| Configuration proxy, exceptions développement, politique de nettoyage | 4.9 |

## Flux CU01 (contrat v0.17)
GET /sanctum/csrf-cookie (E01) → POST /login (E02, CSRF et credentials) → rotation session et token CSRF selon mécanisme retenu → GET /api/v1/me (E04) → guard selon rôle, activité et vérification. Connexion invalide ou compte inactif : réponse uniforme INVALID_CREDENTIALS. Client non vérifié : parcours limité session/vérification/logout ; aucune opération métier. Le frontend ne stocke pas de cookie/session/token/password dans Redux ; FE-05/07/08 et les huit transports dédiés sont préservés. POST /logout (E03) invalide la session et renouvelle la protection CSRF ; purge frontend. Erreur réseau : ne pas prétendre logout serveur confirmé. 419 : nouvelle initialisation CSRF explicite et nouvelle confirmation utilisateur si mutation ; pas de replay automatique. Ne pas confondre 419, 401, 403.

## Mots de passe
Argon2id côté Laravel, longueur 15–128 caractères (unité de comptage et validation Unicode à préciser ; ne pas tronquer silencieusement). Jamais de stockage clair, hash renvoyé ou secret dans meta.arg. Paramètres mémoire/temps/parallélisme et rehash à vérifier sur PHP cible. Autoriser espaces et caractères spéciaux ; politique de composition, recherche de mots de passe compromis, récupération, MFA et expiration périodique restent des détails candidats/non approuvés. E09 création interne par G utilise transport local ; pas de remplacement de session G ni de secret Redux.

## Activation D39
E12 : G seul, acteur actif. Protéger le dernier gérant actif ; le comptage hors transaction ne suffit pas. Contrôle commun sérialisé à concevoir 4.8, avec relecture du rôle et activité de l'acteur et de la cible. Si refus, aucune modification ni événement de succès. Si succès, état et trace D39 dans même transaction, révocation de toutes sessions de la cible ; middleware vérifie aussi actif à chaque accès. Réactivation conserve vérification si adresse inchangée et n'autorise pas les anciennes sessions à revivre. La stratégie de génération/révocation résistante aux courses (session en vol ou écriture tardive, échec de purge) reste à spécifier en 4.8 : ne pas considérer un DELETE sessions seul comme suffisant. Les commandes sensibles revalident acteur actif dans leur transaction. Aucun changement rôle, adresse, suppression historique ou endpoint supplémentaire autorisé. Auto-désactivation hors dernier gérant non décidée.
