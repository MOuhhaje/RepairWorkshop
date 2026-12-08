# Arbitrages ouverts — après phase 4.7 (v0.18)

AT-01–AT-16, AG-01–AG-12, BD-01–BD-12, BK-01–BK-10, D38-A–F API-01–API-12 FE-01–FE-12 et SEC-01–SEC-12 validés. O10 partiellement résolu (branches, SGBD, mode authentification, outils, même origine, modules, monorepo, Apache/PHP, réseaux, environnements, identifiants hybrides, modèle relationnel, stratégies contraintes et dates UTC) ; aucun autre arbitrage validé implicitement. D38, D44, D45, O11 et O12 restent applicables.

| Phase | Arbitrage à traiter | Limite |
| --- | --- | --- |
| 4.2 / 4.9 | Architecture globale validée ; restent version Apache/SAPI PHP, images et configurations Compose, ports effectifs, healthchecks, provisioning, proxy/TLS/DNS, fournisseur et topologie matérielle | Variante de référence à sept services documentée ; pas de configuration effective. |
| 4.3 / 4.9 | BD-01–BD-12 validées ; prototype des expressions MySQL, tailles/longueurs résiduelles, normalisation e-mail/référence, index EXPLAIN, liste ULID API validée (19 tables), ordre DDL et fixtures | 31 tables candidates ; invariants RG08/19/31/73–77 inchangés ; aucune migration. |
| 4.4 / 4.7–4.9 | D38-A–F validés ; restent taux chiffrés, limites métier, unités commerciales, représentation du temps/taux et preuves, dépenses avant début, pertes non atelier et motifs d’ajustement | Aucun nouveau barème ; DECIMAL et arrondis fixés ; plafond D27 maintenu. |
| 4.4 / 4.7 | BK-01–10 validés ; détails des méthodes, historique, preuves et sécurité à préciser | Architecture validée ; ne pas réouvrir D01–45. |
| 4.5 / 4.7–4.9 | API-01–12 validées ; restent références preuves/taux, droits fins de lecture, limites texte/export, affichage local, normalisation e-mail, sécurité et contrôle contractuel réel | 93 opérations ; 74 chemins anglais ; aucun endpoint implémenté. |
| 4.6 / 4.7–4.9 | FE-01–12 validées ; FE-O01 résolu au contrat par API-E93 ; FE-O02–12, CT-09 à confirmer pédagogiquement, charte/variantes, outillage types, cache et KPI O12 ouverts | Aucun test ni implémentation ; CT-03 à démontrer. |
| 4.7 / 4.8–4.9 | SEC-01–12 validées ; DDL sessions/jetons, paramètres cookies/Argon2id, seuils anti-abus, renvoi et courses révocation, changement adresse, auto-désactivation hors dernier G, droits fins, format preuves/journal, liste événements et rétention chiffrée ouverts | API v0.17 et MPD métier inchangés ; voir registre SEC-O. |
| 4.8 | D44 : durée par défaut, point de départ, expiration, renouvellement, libération, relance automatique, gestion pendant travaux | Aucune perte d'accord ni réserve partielle ; cadence non fixée. |
| 4.8 | Verrous, isolation, deadlocks, idempotence, jobs, rapprochement physique, audit, gestion erreurs et retries | Aucune transaction ouverte pendant une action humaine ; pas de réexécution physique aveugle. |
| 4.9 | Tests, versions correctives, peerDependencies, build, CI/CD, sauvegardes et restauration, performances, sécurité et observabilité | O12 : objectifs et environnement de mesure à confirmer ; aucun test exécuté. |
| Validation métier | Catalogue de tests requis par catégorie, motifs de perte/retour, justificatifs/dette, abandon exceptionnel, droits lecture fins, conformité fiscale et droit de rétention | Ne pas substituer une décision technique à l'accord métier. |
| Phase 6 / O11 | Taille MVP, répartition, autorisation individuelle, Gantt, PERT et Scrum | Le cahier des charges reste applicable. |
| O12 | Périodes KPI, fuseau, seuils et population, rétention et environnement de test | Aucun seuil nouveau validé. |


Les vérifications de compatibilité et d'environnement (PHP/extensions, Composer, Node/npm, React/TypeScript, Vite/Vitest, MySQL et Docker) restent à faire. Pas de fallback vers une autre branche sans accord. Le choix d'un hébergeur devra permettre HTTPS, PHP 8.5/MySQL 8.4, cron/scheduler, worker ou solution compatible, stockage, SMTP et sauvegardes. Prochaine étape : 4.8, conception uniquement. [Registre BD](database-design/06-arbitrages.md). [Topologie](08-deployment-topology.md) et [ADR](adr/README.md).

D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. [Registre](backend-design/06-arbitrages-D38.md). Version de Brick Math, formats de preuve API résiduels, test des bornes, D44, réconciliation physique, idempotence et outbox restent ouverts.

[Registre API-01–12](api-design/06-arbitrages.md) : les décisions de contrat sont validées, pas les détails de sécurité et d'intégrité reportés en 4.7–4.8.

[Registre FE](frontend-design/08-arbitrages.md) · [Écarts résiduels](frontend-design/07-ecarts-tests.md). Aucun autre complément API validé.

[Registre SEC-01–12 et SEC-O](security-design/10-security-decisions.md) : principes validés, modalités candidates conservées ouvertes ; aucun nouveau droit/API/MPD métier.
