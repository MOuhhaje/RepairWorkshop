# Registre API — décisions validées v0.16

| ID | Décision validée | Limite / précision résiduelle |
| --- | --- | --- |
| API-01 | REST + commandes explicites ; aucune suppression d’historique | Routes CRUD génériques rejetées pour états sensibles |
| API-02 | OpenAPI 3.1.2 ; routes anglaises kebab-case et JSON snake_case | Les clés JSON et enums métier restent en français ; variables de chemin anglaises snake_case |
| API-03 | id et *_id = ULID publics ; ressources sans ULID par parent | Pas de modification MPD ; abandon ambigu bloqué |
| API-04 | JSON data/meta ; MAD et coûts en chaînes exactes ; UTC à 6 décimales | Pas de float ; champs inconnus refusés |
| API-05 | Problem Details RFC 9457 et codes métier stables ; 409/422/419 distincts | Contrat retenu ; mapping des exceptions à implémenter |
| API-06 | Sanctum même origine ; CSRF /sanctum/csrf-cookie ; POST /login et /logout ; autres auth sous /api/v1 | AT-12 déjà validé ; détail sécurité 4.7 |
| API-07 | Offset page/per_page 20/100 ; filtres q,avancement,resultat,technicien_id ; tri stable | Offset retenu ; limites 20/100 validées |
| API-08 | Policies + projections par rôle, 404 confidentiel / 403 rôle ; refus par défaut | Droits fins ouverts, aucun droit nouveau |
| API-09 | HTML imprimable pour devis/reçus ; CSV compatible Excel facultatif G | PDF/XLSX non retenus ; limites et colonnes export ouvertes |
| API-10 | Pas de retry automatique pour gestes réels ; idempotence/If-Match reportés 4.8 | État incertain : lecture et rapprochement |
| API-11 | CU39 interne après commit ; D44 interne ; pas de route système publique | 202 seulement pour renvoi email candidat |
| API-12 | Contrats preuve/taux provisoires et catalogue tests requis ouverts ; pas de migration | Arbitrer 4.7–4.8, limites opérationnelles avant implémentation |

## Points non résolus
Sécurité 4.7 (session, cookie, liens, anti-abus, dernier gérant, changement email, preuves et autorisations fines) ; D38 taux chiffrés, source structurée temps/taux, frais avant début, pertes non atelier ; D44 durée/cadence/renouvellement ; 4.8 verrous, idempotence, rapprochement physique, outbox ; O12 KPI/périodes et limites export ; catalogue des tests requis ; autorisation précise des lectures T/stock/documents ; catégorie appareil et gestion de références à arbitrer sans transfert d’historique. Les endpoints de création/édition des catégories ne sont pas imposés : catalogue source CU06 ne définit pas une gestion autonome de catégories. Le renvoi et l’authentification préalable à la vérification sont des propositions de contrat, pas des règles définitivement choisies. Le statut du signalement courant d’abandon et sa cardinalité doivent être précisés si plusieurs signalements existent. Aucun CRUD générique journal, affectation, paiements, accords, tests ou version soumise.

## Complément v0.17 (FE-11)
API-01–12 inchangées ; API-E93 approuvée comme exception strictement conditionnelle CU23. Aucun autre écart frontend/API résolu. Voir [FE-11](../frontend-design/08-arbitrages.md).

## Consolidation sécurité v0.18
[SEC-01–12](../security-design/10-security-decisions.md) validées : principes session, preuve, autorisation et audit. Aucun changement OpenAPI v0.17 ni nouvelle route ; droits fins, changement e-mail, représentation preuves, limites chiffrées et modalités techniques restent ouverts. Les mentions de report 4.7 sont précisées par le registre SEC, sans réouvrir API-01–12/FE-11.

## Consolidation v0.19 — TR-01–16 / D44-A–F
[Conception transactionnelle](../transaction-design/README.md) : 25 TX, READ COMMITTED et verrous explicites, clés d'intention, outbox, réconciliation, révocation génération. 48h par défaut, lot UTC, expiration/libération et relance chaque minute. Seuls compléments API : E30, E39, E48, E49, E54, E64, E68, E69, E70, E72 avec Idempotency-Key et E94. Autres arbitrages ouverts. Aucun code/test.
