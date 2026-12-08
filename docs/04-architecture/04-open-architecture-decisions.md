# Arbitrages ouverts — après phase 4.2 (v0.13)

AT-01–AT-16 et AG-01–AG-12 validés. O10 partiellement résolu (branches, SGBD, mode authentification, outils, même origine, modules, monorepo, Apache/PHP, réseaux et environnements) ; aucun autre arbitrage validé implicitement. D38, D44, D45, O11 et O12 restent applicables.

| Phase | Arbitrage à traiter | Limite |
| --- | --- | --- |
| 4.2 / 4.9 | Architecture globale validée ; restent version Apache/SAPI PHP, images et configurations Compose, ports effectifs, healthchecks, provisioning, proxy/TLS/DNS, fournisseur et topologie matérielle | Variante de référence à sept services documentée ; pas de configuration effective. |
| 4.3 | Modèle relationnel MySQL, types, identifiants, clés, index, collation, contraintes conditionnelles, migrations et données de test | Invariants RG08/19/31/73–77 inchangés ; aucune migration. |
| 4.3–4.4 | D38 : précision CUMP, DECIMAL, arrondi, remises, frais et barèmes | Validation métier requise ; MAD 2 décimales et plafond D27 maintenus. |
| 4.4 | Services, contrôleurs, policies, règles, historique et preuves de rectification | Découpage non arrêté ; ne pas réouvrir D01–45. |
| 4.5 | Contrats API, DTO, codes erreurs, identifiants, documents imprimables, payload monétaire, pagination | Pas de contrat d'endpoint validé. |
| 4.6 | Arbre de routes, slices, thunks, selectors, pagination et KPI, composants et hooks | CT imposées ; stratégie de filtrage à concevoir. |
| 4.7 | Session store, cookies, CSRF, vérification e-mail (durée, renvoi, usage unique), changement adresse, dernier gérant, révocation, droits détaillés de lecture, preuve numérique, conservation | Sanctum SPA validé, mécanismes précis ouverts. |
| 4.8 | D44 : durée par défaut, point de départ, expiration, renouvellement, libération, relance automatique, gestion pendant travaux | Aucune perte d'accord ni réserve partielle ; cadence non fixée. |
| 4.8 | Verrous, isolation, deadlocks, idempotence, jobs, rapprochement physique, audit, gestion erreurs et retries | Aucune transaction ouverte pendant une action humaine ; pas de réexécution physique aveugle. |
| 4.9 | Tests, versions correctives, peerDependencies, build, CI/CD, sauvegardes et restauration, performances, sécurité et observabilité | O12 : objectifs et environnement de mesure à confirmer ; aucun test exécuté. |
| Validation métier | Catalogue de tests requis par catégorie, motifs de perte/retour, justificatifs/dette, abandon exceptionnel, droits lecture fins, conformité fiscale et droit de rétention | Ne pas substituer une décision technique à l'accord métier. |
| Phase 6 / O11 | Taille MVP, répartition, autorisation individuelle, Gantt, PERT et Scrum | Le cahier des charges reste applicable. |
| O12 | Périodes KPI, fuseau, seuils et population, rétention et environnement de test | Aucun seuil nouveau validé. |


Les vérifications de compatibilité et d'environnement (PHP/extensions, Composer, Node/npm, React/TypeScript, Vite/Vitest, MySQL et Docker) restent à faire. Pas de fallback vers une autre branche sans accord. Le choix d'un hébergeur devra permettre HTTPS, PHP 8.5/MySQL 8.4, cron/scheduler, worker ou solution compatible, stockage, SMTP et sauvegardes. Prochaine étape : 4.3, conception uniquement. [Topologie](08-deployment-topology.md) et [ADR](adr/README.md).
