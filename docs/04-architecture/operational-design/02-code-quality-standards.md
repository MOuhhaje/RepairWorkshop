# Qualité du code — OP-02
| Domaine | Standard / outil |
| --- | --- |
| PHP | PSR-12, Pint |
| Analyse statique | PHPStan/Larastan, niveau 5 puis 8 candidats |
| Frontend | TS strict, ESLint, Prettier |
| Conventions | Noms anglais, JSON contractuel snake_case préservé, documentation française |
| Architecture | SOLID, responsabilité unique, dépendances explicites |
Controller mince, Form Request + Policy, workflow propriétaire de la TX, Action/Service pour règles, Eloquent/Resources explicites. Aucune dépendance circulaire entre modules ; pas de repository générique ni couche supplémentaire sans besoin. React pages/composants, hooks et thunks explicites ; selectors lisent store, jamais appel API ; shared indépendant des features ; état URL/local/calculé séparé. Aucune règle métier dupliquée comme autorité frontend. Respecter 13 slices et 86 thunks candidats + 8 transports dédiés. Pas de secret dans Redux/meta.arg/logs. Money et coûts exacts D38, pas de float. Revue de noms, responsabilités, erreurs, permissions, projections, complexité, tests et accessibilité. Configurations outils, exclusions justifiées et niveaux exacts à définir ; aucune installation.
