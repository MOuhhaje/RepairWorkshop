# Contrôles réalisés sur la spécification v0.16

- 92 opérations HTTP uniques, 74 chemins, 118 schémas réutilisables, 17 enums, 1282 références internes résolues (réponses erreurs mutualisées).
- 41 CU reliés à au moins une opération HTTP, CU39 interne, 42/42 tracés ; priorités et 25 TX reprises du catalogue source.
- YAML relu et comparé à sa structure source ; paramètres de chemin obligatoires et concordants ; operationId uniques ; schémas JSON vérifiés par Draft202012Validator.check_schema.
- 13 exemples, 23 corps JSON validés contre les schémas correspondants (contrôle structurel, pas exécution).
- Pas de validation complète OpenAPI par validateur spécialisé (non installé), ni tests HTTP/Laravel, ni test de sécurité, ni migrations. Les gardes inter-tables, preuves, montants positifs, contraintes métier, autorisations et effets transactionnels ne sont pas démontrés par JSON Schema. Les politiques de lecture fines restent ouvertes.

- Traduction des 74 chemins et paramètres de chemin, comparaison structurelle de chaque opération avec le brouillon après inversion de la traduction et résolution des réponses mutualisées : aucun changement de garde, rôle, schéma ou code HTTP.
- Les propriétés JSON, query params, codes métier et operationId restent inchangés.
