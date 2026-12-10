# Phase 7.2 — Organisation du monorepo
Autorisation explicite : préparer les fichiers racine et la structure, sans initialiser Laravel ou React. Base documentaire e95abf255e65547da52aa27906a4778bd94a823c (INIT-01–12). Le diff de 7.1 contre main 1f2c519 a été vérifié : 1 commit en avance, 0 en retard ; 9 ajouts, 2 modifications documentaires, 541 fichiers intacts. La fusion main et création PR ont échoué ; branche de préparation issue de la base 7.1, sans force. Vérifier l'état de main avant fusion ultérieure.
## Fichiers
| Fichier | Rôle |
|---|---|
| .gitignore | Exclusions locales/secrets/caches/rapports ; lockfiles et sources conservés |
| .editorconfig | UTF-8/LF, indentation 2, PHP 4 |
| .gitattributes | Normalisation LF des fichiers texte et lockfiles ; binaires préservés |
| .env.example | Variables d'interpolation Compose fictives, secrets vides ; pas de .env réel |
| CONTRIBUTING.md | GitHub Flow, conventions et préparation des scaffolds |
| backend/README.md | Réservation documentée du futur Laravel |
| frontend/README.md | Réservation documentée du futur React |
| docker/README.md | Réservation documentée de l'infrastructure |
## Arborescence actuelle
```text
RepairWorkshop/
├── backend/README.md
├── frontend/README.md
├── docker/README.md
├── docs/ (référentiel existant)
├── .github/workflows/prototype-ux.yml
├── .env.example
├── .gitignore
├── .editorconfig
├── .gitattributes
├── CONTRIBUTING.md
├── README.md
└── CHANGELOG.md
```
Les autres fichiers historiques de racine restent présents. Pas de composer.json/package.json racine, aucun fichier de framework ni compose.yaml. Les arbres applicatifs détaillés restent dans AG-05/06 et 03-monorepo-preparation.md. Pas de répertoires vides inutiles.
## Configuration
Root .env = interpolation Compose à venir, backend .env = configuration serveur Laravel à venir, frontend .env = variables publiques seulement si besoin. En CI variables et secrets protégés, séparation dev/test/staging/prod ; pas de secrets de production accessibles aux PR. Exemple root : ports loopback 8080/8025 et noms DB de développement proposés, mots de passe vides, valeurs non provisionnées. La future configuration Compose doit refuser les secrets requis vides, utiliser des mots de passe distincts et ne pas publier DB/SMTP. Aucune valeur de rétention, sécurité ou métier n'est fixée. Verrouiller versions/digests lors des étapes autorisées, pas de digest fictif.
## Suite
7.3 et 7.4 : scaffolds dans répertoires temporaires compatibles, puis revue et transfert dans les dossiers réservés ; pas de dépôt imbriqué, migration automatique ni réécriture des fichiers racine. Contrôles de sécurité et versions finaux avant création. 7.5 : Compose et images, test de l'hôte/runner et préconditions effectives. 7.6/7.7 : qualité, contrat et CI. 7.8 : FT01–16. Aucun de ces tests n'est réputé réalisé ici. 
D38/D43/D44/D45, FE/SEC/TR/OP résiduels, O12 et conditions terrain O11 restent ouverts. Aucune initialisation ni nouvelle décision métier.