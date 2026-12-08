# Preuves numériques — SEC-11

## Principes validés
Snapshots historiques immuables, versionnés et transactionnels. Identité, date UTC serveur, portée et montants obtenus/recontrôlés côté Laravel. Toute écriture de preuve requise échouée implique rollback de l'opération associée. Les notifications après commit ne sont pas une preuve. Une confirmation applicative n'est pas une signature électronique qualifiée ni une garantie de non-répudiation juridique.

| Fait | Contenu à figer / source métier existante |
|---|---|
| Accord diagnostic (E30, D26) | Dossier, signataire propriétaire vérifié, version/snapshot conditions, montant et date ; preuve_accord |
| Décision devis (E39, D34/D41) | Version soumise figée, contenu et total, choix, décideur, échéance et date serveur ; décision historique unique |
| Frais réels (D38) | Autorisation, justificatif, sources, sortie/coût historique, quantité nette, temps effectif et taux historique si applicable |
| Finalisation (D38-F) | Politique versionnée, issue, accord/devis applicable, postes/sources, quantités, coûts, arrondis, remise, plafond et total ; base_calcul |
| Rectification (D43) | Même situation, ancienne/nouvelle base, ancien/nouveau montant, auteur/date/motif/preuves ; avant paiement historique et restitution |
| Paiement / correction (D29) | Original, montant exact, acteur/date, motif, confirmation réelle si applicable, décision dette ; aucun original effacé |
| Restitution (CU33) | Dossier, confirmation remise, auteur, date et état ; contrôle solde et autres gardes |
| Investigations D32 | Journal technique append-only, auteur T affecté, constats/conclusion éventuelle |

Exemple documentaire de snapshot interne (pas un payload OpenAPI) :
```json
{
  "schema_version": 1,
  "type": "ACCORD_DIAGNOSTIC",
  "dossier_id": "<ULID>",
  "signataire_id": "<ULID>",
  "version_conditions": "v1",
  "montant_accepte": "100.00",
  "devise": "MAD",
  "decision": "ACCEPTE",
  "accepte_le": "2026-12-08T20:00:00.000000Z"
}
```
Les références et données obligatoires doivent permettre de retrouver le contenu réellement présenté, pas seulement une version mutable. Les clés, version de schéma, canonicalisation et encodage exacts restent candidats. Decimal et dates conformes à API/BD ; aucune conversion float. D38-F conserve ancienne/nouvelle base lors de D43 ; pas d'effacement de l'historique par mise à jour du snapshot courant.

## Intégrité et accès
Empreinte SHA-256 d'un contenu canonique : option candidate, non validée comme mécanisme définitif. Un hash seul n'empêche pas un acteur capable de modifier à la fois données et empreinte. Contrôle d'accès, immuabilité métier, privilèges SQL restreints, sauvegardes et vérifications d'intégrité sont complémentaires ; HMAC, clé séparée, chaînage ou stockage externe à décider selon risque, sans obligation de blockchain. Les preuves opaques ne sont pas autorisées par leur seule possession : vérifier provenance, périmètre et référence. Aucun fichier, téléchargement ou endpoint de dépôt de justificatifs ajouté ; stockage privé, validation de type/taille, scan et accès à concevoir si pièces jointes retenues. Pas de preuves brutes dans Redux ni de modèle Eloquent exposé.

D38 taux chiffrés, unités commerciales, représentation temps/taux, pertes non atelier, frais avant début, preuve structurée et modalités D45 restent ouverts. MPD et OpenAPI inchangés. Rapprochement des gestes physiques et idempotence 4.8.
