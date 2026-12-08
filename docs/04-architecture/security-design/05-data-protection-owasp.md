# Protection des données et abus — SEC-06/10

## Mesures multicouches
| Risque | Mesure de conception | Vérification future |
|---|---|---|
| Injection SQL | Requêtes paramétrées, liste blanche sort/colonnes, aucune concaténation entrée | Payloads invalides et tri non autorisé |
| XSS | Échappement React/HTML, pas d'injection HTML brute, CSP à définir | Contenu hostile dans champs/devis |
| CSRF/fixation | Sanctum, token, rotation session | Token absent/ancien, session fixation |
| BOLA/IDOR | Scope + Policy parent/enfant, 404 confidentiel | Deux clients, T non affecté, S hors scope |
| Mass assignment | Form Request/DTO explicites, clés inconnues refusées | Rôle/état/auteur/total injecté |
| Brute force/abus | Limiteurs centralisés, réponse générique | 429 et aucun effet métier |
| Secrets | Hors Git/bundle/actions/logs, accès restreint, rotation exploitation | Scan et revue des payloads/erreurs |
| Mauvaise configuration | HTTPS, APP_DEBUG=false, webroot public uniquement, proxy de confiance | Requête directe fichiers/config, erreur 500 |
| Données privées/cache | Cache-Control: no-store candidat, purge Redux, pas de persistance privée | Retour arrière, autre session, documents |
| CSV injection | Neutraliser formules et échapper champs si export CU40 retenu | = + - @ et caractères de contrôle |
| Clickjacking / fuite référent | frame-ancestors, nosniff, Referrer-Policy et HSTS après validation HTTPS | Contrôler headers Apache |
| Abus de volume | Pagination 20/100, corps/temps/export bornés à définir | Limites, pas de déni de service par requête |

Les headers exacts, exceptions et déploiement CSP (y compris Bootstrap/assets) restent à tester ; CORS permissif et cookies inter-domaines non nécessaires. Le cookie session HttpOnly ne protège pas contre toutes actions XSS. Ne pas masquer les défauts par des guards React.

## Rate limiting — seuils candidats, non normatifs
| Opération | Proposition initiale |
|---|---|
| Login | 5 échecs/minute par couple compte normalisé + IP, avec limites complémentaires indépendantes à définir |
| Inscription | 5 demandes/heure/IP |
| Renvoi | Intervalle 60 s, 5/heure/compte |
| Vérification | 10 tentatives/minute/compte |
| Lectures API | 120/minute/utilisateur |
| Mutations API | 30/minute/utilisateur |

Utiliser clés non sensibles (identifiant interne ou clé pseudonymisée pour entrée de login), IP issue uniquement de proxy fiable, stockage central partagé (choix précis ouvert), TTL et 429 RATE_LIMITED / Retry-After si connu. Distinguer échecs de login et requêtes réussies. Un limiteur n'est ni contrôle d'autorisation ni mécanisme idempotent ; éviter les verrouillages permanents exploitables contre un tiers. Les seuils et politiques IPv6/NAT, cache, reset, métriques, fallback panne et limites complémentaires restent à éprouver. Aucun seuil candidat n'est réputé approuvé.

## Données personnelles
Minimisation à la collecte, séparation des projections et journaux, accès par besoin, pas d'export massif sans validation, données fictives pour démo/tests. Sauvegardes et environnements séparés, accès et chiffrement au repos selon conception 4.9 ; aucune donnée réelle ni secret de production en développement. Politique de rétention et obligations applicables à vérifier ; pas de garantie juridique.
