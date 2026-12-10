# Plan d’initialisation et portes
Lot B / US-03–04 : 10 JH = 60 heures productives ; capacité GP 24h/semaine, 8 JH/sprint. Répartition indicative issue de 7.1, pas de temps consommé mesuré ni nouvelle baseline. A/US-02 traite les préconditions progressivement ; aucune écriture dépendante d’un arbitrage non levé. 
| Étape | Travail | JH | État / sortie |
| --- | --- | --- | --- |
| 7.1 | Compatibilité et préconditions | 0.5 | Document validé, conditions effectives à vérifier |
| 7.2 | Monorepo et conventions | 0.5 | Préparée ; à autoriser |
| 7.3 | Socle Laravel | 1.5 | À autoriser ; aucune règle métier complète |
| 7.4 | Socle React et TypeScript | 1.5 | À autoriser ; aucune feature complète |
| 7.5 | Docker, Apache et MySQL | 2 | À éprouver en environnement isolé |
| 7.6 | Qualité et contrats | 1.5 | Lint/type generation, contrat inchangé |
| 7.7 | Intégration continue | 1.5 | CI, pas de déploiement |
| 7.8 | Validation technique | 1 | 16 FT et preuves |
Total 10 JH. Priorité socle reproductible, pas d’implémentation Identity ou des modules métier complets (lot C et suivants). Les étapes de scaffolding utiliseront les runtimes cibles ou une exécution jetable compatible, puis la topologie définitive en 7.5 ; ne pas installer les mauvais runtimes natifs pour respecter artificiellement l’ordre.
## Portes
- Avant 7.2 : accord explicite sur démarrage de cette étape, branche propre, diagnostic hôte/runner et vérification accès registres.
- Avant 7.3/7.4 : versions/correctifs revus, stratégie de bootstrap documentée, conflits résolus sans contournement ; pas de script auto-migration, données ou secrets générés dans Git.
- Avant 7.5 : architecture CPU/digests, extensions, accès et configuration réseau, schéma technique et migrations autorisées séparément selon OP-O02/SEC/TR ; aucune migration métier anticipée.
- Avant 7.8 : preuves FT-01–16, CI sur SHA exact. Aucun socle déclaré opérationnel si contrôle bloqué/échoué/non exécuté. L’initialisation ne valide pas les fonctionnalités du pilote.
## Arbitrages conservés
D38 temps/taux/preuves/frais, D43 base rectifiée, D44 bornes/équité et catalogue tests, D45 modalités restantes, FE-O projections, SEC-O paramètres, TR-O DDL/idempotence/outbox, OP-O01–09 effectifs, O12 KPI et capacité, O11 référent/date/atelier. GP-04–11 valident une démarche, non les réponses. CT historiques conservées ; aucune dérogation formateur. Aucun nouveau droit, endpoint, modèle ou seuil obligatoire. Phase 7.2 préparée seulement.
