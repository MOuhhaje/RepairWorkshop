# Journal technique, audit et rétention — SEC-12

## Séparation des historiques
| Source | Rôle | Persistance |
|---|---|---|
| Security logs | Authentification, refus, throttling, anomalies et erreurs nettoyées | Journal technique d'exploitation distinct ; ne pas y écrire un secret |
| journal_technique (BD-03) | Événements métier transversaux dont investigations D32 et activité D39 | Append-only, même transaction que fait métier requis |
| Historiques spécialisés | HistoriqueStatut, stock, interventions et autres faits métier | Sources normatives existantes ; jamais remplacées par journal générique |
| Audit finance | Paiements, corrections, rectifications, preuves/bases historiques | Originaux immuables ; projections contrôlées |

Structure existante (9 colonnes) : id BIGINT UNSIGNED, type_entite VARCHAR(64), entite_id BIGINT UNSIGNED, type_evenement VARCHAR(64), survenu_le DATETIME(6) UTC, origine VARCHAR(32), auteur_id BIGINT UNSIGNED nullable, dossier_id BIGINT UNSIGNED nullable, donnees JSON. FK auteur/dossier RESTRICT, cible polymorphe contrôlée par service et vérification d'appartenance. Aucun ajout de colonne.

## Événements et payload
- INVESTIGATION_DIAGNOSTIC (D32) : type_entite DIAGNOSTIC, entite_id interne diagnostic, origine MANUELLE, auteur et dossier requis, constats non vides, conclusion complémentaire facultative ; diagnostic initial inchangé.
- Activité D39 : événement obligatoire de changement, cible utilisateur, auteur G, état avant/après et date ; code candidat ACCOUNT_ACTIVITY_CHANGED, payload versionné, dossier absent.
- Autres événements candidats : changements de configuration et opérations transversales non déjà couvertes par historique spécialisé ; liste et schémas à arbitrer. Aucun nouvel état métier ni code d'API.
- Événements de sécurité (succès/échec login, révocation, refus Policy, limite) : logs d'exploitation minimisés ; pas de doublon nécessaire dans le journal métier. Tentative refusée ≠ événement de succès.

Exemple de donnees candidat : `{"schema_version":1,"constats":"Exemple fictif","conclusion_complementaire":null}`. L'origine, l'auteur, la cible et l'heure sont résolus par serveur ; le client ne choisit pas le type d'événement. Registre des schémas et versions à préciser ; validation allowlist avant insertion. Append-only : aucun PATCH/DELETE générique, aucune réécriture ou effacement de preuve ; privilèges d'insertion/lecture adaptés, compte de migration séparé et contrôles renforcés à spécifier. Pas de cible orpheline. Lecture par scope et projection, droits fins non décidés.

## Rétention
Politique validée dans son principe : limiter conservation selon finalité, préserver preuves requises, définir archivage/effacement autorisés, distinguer données techniques et historiques. Valeurs candidates seulement : purge régulière sessions expirées ; jetons consommés/expirés après 7 jours ; logs sécurité 90 jours ; preuves et finance selon obligations/finalité à valider. Les délais, legal hold, restauration et purge des sauvegardes, anonymisation éventuelle et conformité marocaine restent ouverts. Aucun effacement automatique de preuve métier requis ; ne pas supprimer arbitrairement un historique au titre d'une durée de log. Aucun nouveau droit de lecture ni accès public aux journaux.

## Journalisation sûre
Request_id de corrélation non secret, type événement, résultat, heure et acteur/référence minimaux si autorisés. Pas de password/hash, token brut, session brute, cookie, headers auth, corps brut, justificatif, trace SQL ou donnée personnelle non nécessaire. Les logs doivent être protégés des injections CR/LF, de l'accès non autorisé et des modifications ; échec de log d'exploitation géré sans prétendre à une preuve métier. Si preuve obligatoire indisponible, rollback métier. Les détails d'accès, surveillance, privilèges et archivage sont 4.8–4.9.
