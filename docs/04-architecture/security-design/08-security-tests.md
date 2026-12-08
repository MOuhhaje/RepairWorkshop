# Tests de sécurité candidats — v0.18

Les SEC-T ci-dessous sont identifiants locaux de conception (pas des nouveaux T officiels). PHPUnit / tests HTTP Laravel et MySQL pour intégrité/concurrence, Vitest/RTL pour UI et Playwright ensuite ; aucun exécuté. Les seuils et formats candidats devront être fixés avant assertions définitives.

| ID | Scénario | Attendu | Liens |
|---|---|---|---|
| SEC-T01 | Authentification valide/incorrecte/inactive, fixation | Rotation, réponse uniforme au login, aucun accès inactif | T09/T10 |
| SEC-T02 | Horloge serveur : 30 min idle, 8 h absolues, activité et rotation | Refus aux bornes, pas de prolongation absolue | SEC-02 |
| SEC-T03 | Deux sessions, logout d'une puis désactivation/réactivation | Logout session courante ; désactivation toutes ; aucune résurrection | T86/FET-05 |
| SEC-T04 | Course requête en vol/écriture tardive session/désactivation | Aucun nouvel accès ni commande validée après révocation selon linéarisation 4.8 | SEC-02/07 |
| SEC-T05 | Password 14/15/128/129, hash, E09, logs | Bornes, Argon2id, aucun secret Redux/response/log | ENF-01/FET-05/06 |
| SEC-T06 | CSRF absent/incorrect, session expirée, 419 | Refus, aucune écriture, aucun replay automatique | FET-06/07 |
| SEC-T07 | Inscription rôle injecté, e-mail doublon, historique similaire | Aucun rôle interne ni rattachement, unicité | T21/T22 |
| SEC-T08 | Jeton correct, faux, autre compte, expiré à 24h, rejoué | Seul bon jeton non consommé vérifie ; GET sans effet | T46/T60 |
| SEC-T09 | Deux confirmations concurrentes, désactivation/renvoi | Au plus une validation ; règles de renvoi à fixer | SEC-05/T86 |
| SEC-T10 | Limiteurs login/inscription/renvoi/lecture/mutation | 429 et pas d'effet ; seuils à fixer | ENF-25 |
| SEC-T11 | Désactiver dernier gérant, deux G concurrents | Au moins un G actif ; contrôle transactionnel 4.8 | T47/T86 |
| SEC-T12 | C A lit B (dossier, version, reçu), T non affecté, S finance | 404 confidentiel ou 403 selon rôle, aucune fuite | T06/T48 |
| SEC-T13 | Scope avant filtre/count, payload et projection par rôle | Pas de total ou champs hors périmètre, champs injectés refusés | ENF-02/03/05 |
| SEC-T14 | G/R signe pour C ; horloge client modifiée ; tarif changé | Refus ; preuve serveur immuable | T61/T70/T44 |
| SEC-T15 | Échec insertion preuve après décision | Rollback complet ; aucun succès ni notification fausse | ENF-16/33 |
| SEC-T16 | D32/D39 append-only, cible invalide, tentative edit/delete | Trace atomique, refus réécriture et cible orpheline | T74/T86 |
| SEC-T17 | D38/D43 snapshot, correction et paiement historique | Bases avant/après, originaux et plafond conservés | T84/T93–96/T100 |
| SEC-T18 | XSS/injection SQL/CSV, erreurs, logs et cache | Pas d'exécution ni secret/donnée hors scope ; export si retenu | ENF-04/05 |
| SEC-T19 | Job vérification, secret queue/failed job, panne | Pas de token brut persistant ; livraison non garantie ; stratégie 4.8 | SEC-05/10 |
| SEC-T20 | Rétention, purge session/jeton/log et sauvegarde | Expiration indépendante purge, aucune preuve requise détruite ; délais candidats | SEC-12/ENF-19 |

Preuves d'exécution futures : dataset fictif, version/environnement, rapport par test avec résultat réel, contrôles DB après échec, captures nettoyées et compteurs. Tester API directement sans UI ; les contrôles mockés ne démontrent pas intégrité serveur. Les 100 T et 16 FET restent inchangés ; CT-15 minimum six tests passants non satisfait par cette spécification.
