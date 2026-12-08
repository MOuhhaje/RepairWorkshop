# Definition of Done — OP-03/06
Pour chaque PR, adapter les contrôles au changement ; justifier N/A (p. ex. documentation pure), ne pas déclarer un test réussi sans exécution.
- [ ] Exigences EF/RG/CU/CT identifiées et critères d'acceptation respectés.
- [ ] Policies, gardes serveur, scope et intégrité transactionnelle vérifiés.
- [ ] Tests pertinents exécutés et réussis ; aucun test critique applicable omis.
- [ ] Lint, analyse statique, TypeScript et build applicables conformes.
- [ ] Quatre états UI, clavier, responsive si écran chargé.
- [ ] Aucun secret ni donnée réelle en test.
- [ ] Documentation, matrice de traçabilité et CHANGELOG si nécessaire actualisés.
- [ ] PR relue, CI obligatoire verte, pas de fusion en échec.
Preuve : SHA, environnement, tests réellement exécutés, résultats, rapports, revue et exceptions justifiées. Les seuils 80% backend / 70% frontend restent candidats ; minimum académique six tests réussis distinct du quality gate. Pas de contournement des tests critiques pour respecter une date.
