# RepairWorkshop — phase 4.6 frontend (v0.17)
Base officielle [v0.16](https://github.com/MOuhhaje/RepairWorkshop/tree/d25a73066053d248e16ecb8427cc8684e8b4ae6d); 113 décisions antérieures conservées ; 12 FE validées (125 au total). Décisions FE-01–12 validées ; documentation uniquement, aucun code applicatif, installation ou migration. 27 MF haute fidélité statiques, 42 CU, 93 opérations, 74 chemins, 118 schémas et 17 enums. 13 slices et 12 décisions FE validées. 4 diagrammes (PlantUML + SVG Graphviz).
## Documents
- [01-architecture.md](01-architecture.md)
- [02-routes-ecrans.md](02-routes-ecrans.md)
- [03-redux-et-selecteurs.md](03-redux-et-selecteurs.md)
- [04-thunks-api.md](04-thunks-api.md)
- [05-hooks-composants-ui.md](05-hooks-composants-ui.md)
- [06-traceabilite.md](06-traceabilite.md)
- [07-ecarts-tests.md](07-ecarts-tests.md)
- [08-arbitrages.md](08-arbitrages.md)

## Diagrammes
- DFE-01 : [Architecture feature-based (SVG)](diagrams/DFE-01.svg) · [PlantUML](diagrams/DFE-01.puml)
- DFE-02 : [Arbre des routes et guards (SVG)](diagrams/DFE-02.svg) · [PlantUML](diagrams/DFE-02.puml)
- DFE-03 : [Flux Redux / URL et asynchronisme (SVG)](diagrams/DFE-03.svg) · [PlantUML](diagrams/DFE-03.puml)
- DFE-04 : [Session et commandes critiques (SVG)](diagrams/DFE-04.svg) · [PlantUML](diagrams/DFE-04.puml)
## Sources directement relues
- Cahier des charges OFPPT M204/C12, pages 1–4, sections 2, 4.1, 5.2 : obligations académiques (fichier PDF du projet).
- [OpenAPI](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/04-architecture/api-design/openapi.yaml) SHA Git blob dd1df4acdd3c939f42cd690d428f9138ccdf1aa7 vérifié sur copie locale ; [conventions](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/04-architecture/api-design/02-conventions-contrats.md).
- [Inventaire](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/03-screen-inventory.md), [matrice UX](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/05-traceability-matrix.md), [galerie MF](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/mockups/README.md), contenu textuel des 27 SVG inspecté, [états UI](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/05-ux-ui/06-ui-states-responsive.md).
- [Organisation du dépôt](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/04-architecture/07-repository-organization.md), [CT](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/02-requirements/03-technical-constraints.md), [CU23](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/03-uml/use-case-specifications/05-stock.md), [KPI et MVP](https://github.com/MOuhhaje/RepairWorkshop/blob/d25a73066053d248e16ecb8427cc8684e8b4ae6d/docs/02-requirements/07-mvp-scope.md).
- Références techniques : https://reactrouter.com/6.30.3 ; https://redux-toolkit.js.org/api/createAsyncThunk ; https://redux-toolkit.js.org/api/createSelector ; https://laravel.com/docs/13.x/sanctum .
## Contrôles
Empreinte Git OpenAPI exacte ; 93 operationId uniques, chaque opération associée à un domaine et au moins un écran, 27 MF, 42 CU (CU39 interne), 118 schémas recensés, sources et SVG générés à partir des mêmes nœuds/arcs, XML valide. Pas de compilation PlantUML, ni contrôle visuel exhaustif des maquettes, ni exécution React/Redux, génération de types TS ou test HTTP. Les exemples de props et état JS sont documentaires, non implémentés. FE-O01 résolu au niveau du contrat ; FE-O02–12 restent ouverts. L’archive ne remplace pas le document académique final 3–6 pages.

## Consolidation v0.17
Contrat source [OpenAPI v0.17](../api-design/openapi.yaml), empreinte Git 2de9b2753f422f16f1e8d3a732a274bc3ab72991. FE-11 ajoute API-E93 au chemin existant, 85 thunks candidats et 8 transports dédiés ; 93 opérations/74 chemins, 118 schémas, 42 CU, 27 MF. FET-11 complété, 16 scénarios conservés. CT-09 et FE-O02–12 non résolus ; maquettes et charte non approuvées.

Le catalogue exclut explicitement API-E09 (CompteInterne contient mot_de_passe) des arguments des thunks ; ceci applique la politique de non-sérialisation des secrets déjà retenue, sans modification OpenAPI.

### Portée des diagrammes consolidés
DFE-01 à DFE-04 : version v0.17, schémas de conception et non preuve d’implémentation. DFE-03 représente les thunks sans secrets ; les huit transports dédiés décrits dans [04-thunks-api.md](04-thunks-api.md) restent hors de ce flux Redux. DFE-04 représente les commandes via thunk ou adaptateur local selon le contrat ; les règles de purge, de confirmation et de non-rejeu restent identiques. CT-09 reste à confirmer.
