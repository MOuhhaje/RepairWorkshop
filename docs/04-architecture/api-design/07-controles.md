# Contrôles réalisés sur la spécification v0.16

- 92 opérations HTTP uniques, 74 chemins, 118 schémas réutilisables, 17 enums, 1282 références internes résolues (réponses erreurs mutualisées).
- 41 CU reliés à au moins une opération HTTP, CU39 interne, 42/42 tracés ; priorités et 25 TX reprises du catalogue source.
- YAML relu et comparé à sa structure source ; paramètres de chemin obligatoires et concordants ; operationId uniques ; schémas JSON vérifiés par Draft202012Validator.check_schema.
- 13 exemples, 23 corps JSON validés contre les schémas correspondants (contrôle structurel, pas exécution).
- Pas de validation complète OpenAPI par validateur spécialisé (non installé), ni tests HTTP/Laravel, ni test de sécurité, ni migrations. Les gardes inter-tables, preuves, montants positifs, contraintes métier, autorisations et effets transactionnels ne sont pas démontrés par JSON Schema. Les politiques de lecture fines restent ouvertes.

- Traduction des 74 chemins et paramètres de chemin, comparaison structurelle de chaque opération avec le brouillon après inversion de la traduction et résolution des réponses mutualisées : aucun changement de garde, rôle, schéma ou code HTTP.
- Les propriétés JSON, query params, codes métier et operationId restent inchangés.

## Contrôle différentiel v0.17
93 opérations, 74 chemins, 118 schémas, 17 enums ; 1293 références internes résolues. Comparaison structurelle YAML : les 92 opérations précédentes et tous les composants sont identiques ; ajout unique DELETE sur chemin existant. Aucun test HTTP ni validateur OpenAPI spécialisé exécuté.

## Contrôle différentiel v0.19
Contrôle textuel automatisé des blocs opérations : 93 → 94, 74 → 75 chemins, dix blocs modifiés uniquement par ajout de référence paramètre IdempotencyKey ; 83 blocs préexistants identiques. Ajout E94 et schéma ReservationDurationInput (119 schémas), paramètre partagé ; projection Settings et composants antérieurs préservés. Aucun parseur YAML/validateur OpenAPI spécialisé ni test HTTP exécuté pour cette version. Références nouvelles définies ; validation complète à faire.
