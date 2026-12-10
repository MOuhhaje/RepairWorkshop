# Releases, réalisation et qualité
| Release candidate | Nom | Lot / sprint cible | Incrément attendu |
| --- | --- | --- | --- |
| v0.1.0 | Foundation | B/C/D (S05 au plus tard) | Socle et identité, contrôles CI |
| v0.2.0 | Reception | E/F (S07) | Clients, appareils, affectations |
| v0.3.0 | Diagnostic & Quotes | G/H (S10) | Accords, devis et versions |
| v0.4.0 | Inventory | I/J (S13) | Stock, CUMP, réservation |
| v0.5.0 | Workshop | K/L (S16) | Interventions, tests, exceptions |
| v0.6.0 | Finance | M/N (S19) | Frais, corrections, restitution |
| v0.7.0 | Customer Experience | O/P (S21) | Portail, docs, KPI |
| v0.9.0 | Release Candidate | Q/R (S23–24) | Recette et staging |
| v1.0.0 | Professional Pilot | R (S24 + réserve si besoin) | Go/no-go et UAT, validations métier/juridique |
SemVer applicatif séparé de docs/prototypes. Aucun tag créé. Les releases intermédiaires sont des jalons internes, pas des autorisations de production. Réutiliser OP-01–20, AT/FE/CG validés (Laravel13/PHP8.5, React19.2/TS6, Redux Toolkit/thunks, Router6.30, Tailwind4/shadcn/Base UI, MySQL8.4, Sanctum SPA, Apache/Compose). Version exacte/peerDependencies, fournisseur et réglages effectifs à vérifier ; RTK Query/v7 non adoptés.
## Workflow proposé
Backlog → Ready → In Progress → In Review → Testing → Done ; bloqué explicite (cause/prochain acte). GitHub Flow, petites PR, commits conventionnels, CI séparée des déploiements ; aucun réglage appliqué. 
Definition of Ready : besoin, critères, règles/contrat, dépendances, préconditions et charge. Definition of Done selon OP-03 : intégration, preuves tests pertinents, contrat, autorisations/erreurs, CI, analyse statique, documentation. Pour finance/stock/accords/restitution, prouver invariants et concurrence MySQL réelle ; réponse incertaine sans replay, précontrôle et rapprochement humain. Tests dès chaque US ; Q contrôle transverse. PHPUnit/MySQL, Vitest/RTL, Playwright. 100 T+16 FET+20 SEC-T+27 TRT+28 OPT=191 références applicatives, 36 RUX=227 références avec recouvrements ; aucun test de production réussi déclaré.
## Livraison
Dev/test isolés, staging recommandé, TLS, supervision worker/scheduler D44, sauvegarde chiffrée hors site, exercice de restauration, migrations contrôlées, smoke tests, rollback compatible, monitoring, documentation installation et support. Seuils/RPO/RTO ouverts. Release réelle conditionnée par UAT, intégrité, sécurité, conformité juridique/métier et go/no-go ; si non levé rester sur données fictives. Aucune initialisation autorisée.
