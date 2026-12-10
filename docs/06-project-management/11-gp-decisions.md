# Registre GP-01–14
Explicitement validées le 10 décembre 2026 ; capacité 24 h productives/semaine, sprint deux semaines, réserve 15 %. Convention du plan de référence : 6h/JH. 
| ID | Décision | Référence | Portée / limite | Statut |
| --- | --- | --- | --- | --- |
| GP-01 | 41 Must et 3 Should au pilote ; 2 Could reportés | O11 | Cadrage validé ; priorité EF originale intacte | Validé |
| GP-02 | Un développeur Full Stack, 24 h productives/semaine | O11 | Capacité validée ; atelier/référent à identifier | Validé |
| GP-03 | PERT, sprints de deux semaines, réserve de 15 % | O11 | Baseline relative ; estimations non mesurées | Validé |
| GP-04 | Résoudre progressivement D38/D43/D45 avant lots dépendants | D38/D43/D45 | Modalités ouvertes | Validé |
| GP-05 | Conserver D44, résoudre modalités réservation et tests | D44/TR-O03 | 48 h validées ; bornes, file, catalogue ouverts | Validé |
| GP-06 | Préserver contrats API ; extensions de projections séparées | FE-O/SEC-O06 | Aucune extension autorisée ici | Validé |
| GP-07 | Définir KPI et objectifs performance O12 | O12/OP-O07 | Périodes, populations, seuils ouverts | Validé |
| GP-08 | Vérifier compatibilité, CI et infrastructure à initialisation | OP-O01–04 | Aucune installation/provisioning | Validé |
| GP-09 | Maintenir garanties SEC/TR et résoudre résiduels | SEC-O/TR-O | DDL technique, preuves, paramètres ouverts | Validé |
| GP-10 | Valider objectifs sauvegarde, restauration et exploitation | OP-O06/O12 | RPO/RTO et politique rétention ouverts | Validé |
| GP-11 | Validation métier et juridique avant usage réel | D45 | Aucune conformité juridique déclarée | Validé |
| GP-12 | Produit professionnel distinct du mini-projet académique simplifié | O11/CT | CT historiques conservées ; aucune dérogation formateur présumée | Validé |
| GP-13 | Transférer limites UX au backlog ; recette sur application réelle | UX/OP-03 | Aucun P0/RUX clôturé automatiquement | Validé |
| GP-14 | Conserver technologies validées sauf révision explicite | AT/FE/CG | Router 6.30, thunks ; RTK Query/v7 non validés | Validé |
Les modalités GP-04–11 restent à définir ; GP-13 n’équivaut pas à une clôture UX ; GP-14 n’autorise aucune migration de stack. Les 14 décisions sont des compléments de pilotage distincts des 179 métier/techniques, 10 PT, 14 UX et 8 CG (révisions comprises). Pas de clôture générale O11/O12 ni de droit de commencer Laravel/React.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
