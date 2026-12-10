# Arbitrages ouverts — après phase 4.9 (v0.20)

AT-01–AT-16, AG-01–AG-12, BD-01–BD-12, BK-01–BK-10, D38-A–F API-01–API-12 FE-01–FE-12 SEC-01–SEC-12, TR-01–16, D44-A–F et OP-01–20 validés. O10 partiellement résolu (branches, SGBD, mode authentification, outils, même origine, modules, monorepo, Apache/PHP, réseaux, environnements, identifiants hybrides, modèle relationnel, stratégies contraintes et dates UTC) ; aucun autre arbitrage validé implicitement. D38, D44, D45, O11 et O12 restent applicables.

| Phase | Arbitrage à traiter | Limite |
| --- | --- | --- |
| 4.2 / 4.9 | Architecture globale validée ; restent version Apache/SAPI PHP, images et configurations Compose, ports effectifs, healthchecks, provisioning, proxy/TLS/DNS, fournisseur et topologie matérielle | Variante de référence à sept services documentée ; pas de configuration effective. |
| 4.3 / 4.9 | BD-01–BD-12 validées ; prototype des expressions MySQL, tailles/longueurs résiduelles, normalisation e-mail/référence, index EXPLAIN, liste ULID API validée (19 tables), ordre DDL et fixtures | 31 tables candidates ; invariants RG08/19/31/73–77 inchangés ; aucune migration. |
| 4.4 / 4.7–4.9 | D38-A–F validés ; restent taux chiffrés, limites métier, unités commerciales, représentation du temps/taux et preuves, dépenses avant début, pertes non atelier et motifs d’ajustement | Aucun nouveau barème ; DECIMAL et arrondis fixés ; plafond D27 maintenu. |
| 4.4 / 4.7 | BK-01–10 validés ; détails des méthodes, historique, preuves et sécurité à préciser | Architecture validée ; ne pas réouvrir D01–45. |
| 4.5 / 4.7–4.9 | API-01–12 validées ; restent références preuves/taux, droits fins de lecture, limites texte/export, affichage local, normalisation e-mail, sécurité et contrôle contractuel réel | 94 opérations ; 75 chemins anglais ; aucun endpoint implémenté. |
| 4.6 / 4.7–4.9 | FE-01–12 validées ; FE-O01 résolu au contrat par API-E93 ; FE-O02–04 et FE-O06–12, FE-O05 résolu au contrat, CT-09 à confirmer pédagogiquement, charte/variantes, outillage types, cache et KPI O12 ouverts | Aucun test ni implémentation ; CT-03 à démontrer. |
| 4.7 / 4.8–4.9 | SEC-01–12 validées ; DDL sessions/jetons, paramètres cookies/Argon2id, seuils anti-abus, renvoi et courses révocation, changement adresse, auto-désactivation hors dernier G, droits fins, format preuves/journal, liste événements et rétention chiffrée ouverts | API v0.17 préservée lors de 4.7 ; v0.19 actuelle après TR-10/D44-F, MPD métier inchangé ; registre SEC-O. |
| 4.8 / 4.9 | D44-A–F validés : 48h, lot UTC, expiration/libération, relance chaque minute, suspension/reprise explicite, E94 | Bornes métier, stockage de priorité, catalogue de tests requis et paramètres exploitation ouverts. |
| 4.8 / 4.9 | TR-01–16 validés ; DDL infrastructure, retry/backoff, rétention idempotence, garde de geste et ETag/If-Match, outbox/queue paramètres ouverts | Aucune transaction pendant geste ; aucun replay automatique. |
| 4.9 / initialisation et recette | OP-01–20 validées ; versions, peerDependencies, configurations, fournisseur, paramètres workers, RPO/RTO, rétention et seuils de couverture/performance/alertes candidats | O12 ouvert ; aucun test applicatif exécuté. |
| Validation métier | Catalogue de tests requis par catégorie, motifs de perte/retour, justificatifs/dette, abandon exceptionnel, droits lecture fins, conformité fiscale et droit de rétention | Ne pas substituer une décision technique à l'accord métier. |
| Phase 6 / O11 | Taille MVP, répartition, autorisation individuelle, Gantt, PERT et Scrum | Le cahier des charges reste applicable. |
| O12 | Périodes KPI, fuseau, seuils et population, rétention et environnement de test | Aucun seuil nouveau validé. |


Les vérifications de compatibilité et d'environnement (PHP/extensions, Composer, Node/npm, React/TypeScript, Vite/Vitest, MySQL et Docker) restent à faire. Pas de fallback vers une autre branche sans accord. Le choix d'un hébergeur devra permettre HTTPS, PHP 8.5/MySQL 8.4, cron/scheduler, worker ou solution compatible, stockage, SMTP et sauvegardes. Phase 4 clôturée au niveau documentaire ; recette UX/UI et planification O11 avant initialisation autorisée. [Registre BD](database-design/06-arbitrages.md). [Topologie](08-deployment-topology.md) et [ADR](adr/README.md).

D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. [Registre](backend-design/06-arbitrages-D38.md). Version de Brick Math, formats de preuve API résiduels, test des bornes, modalités résiduelles D44, réconciliation physique, idempotence et outbox restent ouvertes (principes validés).

[Registre API-01–12](api-design/06-arbitrages.md) : les décisions de contrat sont validées, pas les détails de sécurité et d'intégrité reportés en 4.7–4.8.

[Registre FE](frontend-design/08-arbitrages.md) · [Écarts résiduels](frontend-design/07-ecarts-tests.md). Seuls TR-10 et D44-F complètent ensuite le contrat.

[Registre SEC-01–12 et SEC-O](security-design/10-security-decisions.md) : principes validés, modalités candidates conservées ouvertes ; aucun nouveau droit/API/MPD métier.

[Registre TR et D44](transaction-design/14-transaction-decisions.md) ; les autres arbitrages et O11/O12 demeurent.

[Registre OP](operational-design/19-operational-decisions.md) : O10 partiellement résolu, O11/O12 ouverts ; CT-09, D38/D44/D45 résiduels et autres arbitrages maintenus. Aucune nouvelle autorisation métier ni API/MPD.


CG-01–08 : choix graphiques validés, Bootstrap remplacé par Tailwind/shadcn/Base UI dans RepairWorkshop. Les versions et compatibilités effectives, CT-09, O11/O12, projections et autres arbitrages restent ouverts ; aucune dérogation académique présumée. [Avenant](frontend-design/09-cg-revision.md).
