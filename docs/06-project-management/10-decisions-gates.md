# Portes de décision et arbitrages résiduels
GP valide la stratégie de résolution, pas les réponses à ces arbitrages. O11 périmètre, organisation et capacité de réalisation validés ; référence atelier, démarrage, conditions réelles et éventuelles contraintes académiques du projet simplifié séparé non établis. O12 ouvert.
| Référence | Point à trancher | Avant | Résultat exigé |
| --- | --- | --- | --- |
| D38/D43/D45 | Taux, unité, temps, preuves, frais, pertes non atelier, base rectifiée | G/H/M | Validation métier explicite ; calcul versionné et preuve |
| D44/TR-O03 | Bornes durée, origine/file/équité, besoins restants | J | Règles et tests ; 48h déjà fixé |
| D44/D45 | Catalogue requis par catégorie, motifs et délais abandon | K/L | Catalogue et modalités approuvés |
| FE-O02–04/06–12, SEC-O06/07 | Projections T/S/portail/finance, preuve, droits fins | F/G/H/I/O/P selon usage | Contrat distinct si extension ; ni route fictive ni accès élargi |
| SEC-O/TR-O | Sessions, anti-abus, DDL technique, idempotence, outbox, garde geste, rétention | B/C/J/N selon dépendance | Tests et choix techniques séparés |
| O12/OP-O07 | KPI, périodes, population, fuseau, performance/charge | P/Q | Cibles signées ; p95<2s et 1000 dossiers candidats |
| OP-O01–05 | Compatibilités, images, CI, fournisseur, réseau, SMTP, workers | B/R | Spike vérifié ; aucune installation ici |
| OP-O06 | RPO/RTO, conservation et alertes | R | Politique validée et restore prouvé |
| D45 / juridique | Fiscalité, documents, droit de rétention, données personnelles | Avant usage réel | Validation qualifiée ; sinon données fictives |
Les autres ouverts du [registre architecture](../04-architecture/04-open-architecture-decisions.md), [SEC](../04-architecture/security-design/10-security-decisions.md), [TR](../04-architecture/transaction-design/14-transaction-decisions.md), [OP](../04-architecture/operational-design/19-operational-decisions.md) demeurent. FE-O01/05 résolus au contrat uniquement ; CT-09 historique non réputé conforme. Pas de nouvelles API/MPD sans validation.
