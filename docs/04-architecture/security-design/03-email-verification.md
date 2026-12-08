# Vérification e-mail — SEC-05/06

## Contrat
E05 RegisterClient : rôle CLIENT imposé, nouvelle fiche, aucun rattachement historique, e-mail unique, compte non vérifié. E06 VerifyEmail : POST explicite avec jeton, session du compte actif concerné, CSRF, aucun effet métier sur GET. E07 ResendVerificationEmail : 202 signifie accepté pour traitement, pas livraison. E04 et E03 restent accessibles au client non vérifié. Aucun accès métier avant preuve vérifiée (CU03, D25, D39).

## Jeton
Validés : opaque, haché au stockage, durée 24 h et usage unique. Liaison au compte et à l'adresse exacte lors de l'émission ; comparaison à l'heure UTC serveur (expiration à échéance). Proposition technique : 32 octets aléatoires cryptographiques, encodage URL-safe, SHA-256 du jeton de haute entropie, comparaison sûre ; aucun jeton brut en DB, logs, Redux, meta.arg, analytics ou URL persistée. Le lien SPA ne réalise aucune mutation ; retirer le secret de l'URL dès capture locale (fragment ou autre transport à valider), Referrer-Policy no-referrer sur écran de vérification ; pas de tiers sur ce parcours. Si authentification requise, gérer perte du jeton lors du login sans stockage persistant non protégé ; réouverture du lien ou renvoi autorisé.

Structure d'infrastructure candidate (hors MPD) : compte interne, liaison adresse, empreinte, émis_le, expire_le, consommé_le et révocation ; contraintes et index à préciser. Consommer jeton et enregistrer email_verifie_le atomiquement ; concurrence à traiter 4.8. Si déjà vérifié, réponse informative sans nouvel effet selon CU03, sans transformer un jeton invalide en preuve. Désactivation bloque usage ; ne pas réactiver les anciens liens par inadvertance. Révocation au renvoi, un seul jeton courant, règles après réactivation et changement d'adresse sont candidats ; changement adresse absent du contrat.

## Livraison et confidentialité
Job après commit, recontrôler compte et adresse avant envoi ; token brut nécessaire uniquement au canal de livraison et à sa mémoire transitoire. Ne pas placer un secret brut dans le payload de Database Queue/failed_jobs ; stratégie de génération au worker, chiffrement éventuel, gestion d'échec et course entre renvois à arbitrer 4.8. Aucune promesse exactly-once ; aucun message ne garantit la livraison. Le renvoi est authentifié et limité ; seuils proposés dans 05.

## Refus
Compte différent/inactif, jeton invalide, expiré, consommé, adresse changée : aucune nouvelle vérification. Messages minimaux compatibles avec les codes existants ; mapping précis des erreurs de jeton à spécifier sans modifier OpenAPI.
