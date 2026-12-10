# Préparation de 7.2 — organisation du monorepo
Référence AG-05/06 et [avenant CG](../04-architecture/frontend-design/09-cg-revision.md). Inventaire réel : aucun backend/ ni frontend/ ; .gitignore, .editorconfig, .gitattributes, CONTRIBUTING.md et .github/workflows/prototype-ux.yml déjà présents. Ne pas les remplacer par des templates générés.
```text
RepairWorkshop/
├── backend/                    # futur Laravel autonome
│   ├── app/{Http,Application/Workflows,Modules,ReadModels,Documents,Policies,Jobs,Notifications,Shared,Providers}/
│   ├── bootstrap/ config/ database/ public/ routes/ storage/ tests/
│   └── composer.json / composer.lock
├── frontend/                   # futur React/Vite autonome
│   ├── src/app/{router,store,providers}/
│   ├── src/features/
│   ├── src/shared/{api,components/ui,hooks,layouts,types,utils}/
│   ├── src/assets/ src/styles/ main.tsx
│   ├── public/ tests/
│   └── package.json / package-lock.json / tsconfig.json / vite.config.ts / components.json
├── docker/{apache,php}/
├── compose.yaml
├── .env.example
├── .github/workflows/
├── docs/
├── README.md
└── CHANGELOG.md
```
Arbre cible indicatif ; accolades et chemins groupés non littéraux. Aucune création de dossiers vides. Ne créer que les fichiers utiles au lot courant. Ne pas lancer composer create-project ni npm create vite à la racine ; applications distinctes, aucun dépôt Git imbriqué. Ne pas renommer les dossiers docs existants. 
## Conventions
Backend : neuf modules Identity, Reception, Dossiers, Diagnostic, Quotes, Stock, Interventions, Finance, Settings. Contrôleurs minces / Form Requests / Policies / Resources ; TX appartenant au workflow ; pas de repository générique systématique. Frontend : app assemble, features isolées (auth, users, clients, devices, dossiers, diagnostics, quotes, stock, interventions, finance, settings, dashboard, portal, documents), shared indépendant des features. Redux Toolkit / createAsyncThunk, selectors externes, URL et état local distincts, Axios central. Aucun secret Redux.
## Travaux préparés (non réalisés)
1. Après autorisation de 7.2 : vérifier clone propre et branche de travail chore/foundation-monorepo (nom proposé), préserver historiques, relire règles d’exclusion, préparer le squelette minimal et les conventions.
2. Vérifier que les lockfiles futurs ne seront pas ignorés, exemples .env sans secrets, certificats/clés et fichiers auth.json exclus. Revue des éventuels conflits avec .gitignore générés avant fusion ; ne pas modifier les fichiers existants ici.
3. Établir un manifeste de versions/digests réellement résolus à l’étape appropriée ; aucun placeholder de digest présenté comme réel.
4. Préparer README de démarrage après essais ; CONTRIBUTING.md historique conserve ses références pédagogiques, GP-12 précise la portée professionnelle. CI prototype intacte.
5. Diff de la branche, revue puis autorisation distincte 7.3 et 7.4 ; ne pas engager de migration métier, de provisionnement ou de déploiement. 
Les fichiers de configuration exécutables et les branches ne sont pas créés par ce document.
