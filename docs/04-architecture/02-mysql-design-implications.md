# MySQL 8.4 LTS — implications de conception (AT-08)

MySQL 8.4 LTS est le SGBD retenu. InnoDB est la recommandation de conception pour les tables métier ; son utilisation effective, les types, collations, clés, contraintes, index et niveaux d'isolation seront spécifiés en 4.3/4.8. Aucun DDL définitif.

## Unicité conditionnelle

MySQL ne propose pas la syntaxe d'index partiel PostgreSQL CREATE UNIQUE INDEX ... WHERE. Ne pas transposer cette syntaxe dans les migrations. Deux familles de solutions candidates :

- Colonne générée nullable représentant la clé seulement quand la condition est vraie, avec index UNIQUE (MySQL autorise plusieurs NULL dans un index UNIQUE). Exemples conceptuels : identifiant d'appareil si dossier non clôturé, identifiant de devis si version en vigueur, identifiant de dossier si paiement valide. Les conditions exactes et les colonnes sources doivent être évaluables à partir de la même ligne ; si une condition dépend de relations externes, utiliser une représentation cohérente ou une autre stratégie.
- Table de garde unique ou pointeur unique géré transactionnellement avec verrou sur le parent stable et relecture des gardes. Préserver historique et unicité ; ne pas se limiter à un test applicatif non verrouillé.

RG08 (un actif/appareil), RG19/RG75 (version en vigueur et décision unique), RG31 (un paiement valide) sont des invariants, non des schémas validés. RG73/74/77 utilisent une unicité logique par dossier ; contraintes relationnelles et cardinalités à définir.

## Stock et finance

| Invariant | Implication candidate à valider |
|---|---|
| RG21, RG22, RG50, RG68 | CHECK sur les quantités d'une même ligne, FK et transactions ; contrôler les sommes inter-lignes en service ; verrouillage des références dans ordre stable à étudier ; tout-ou-rien. |
| RG23, RG52, RG70, RG71 | Historique lié à sortie, contrôle quantités cumulées ; aucun retour ou perte ne recrée automatiquement une réserve. |
| RG15, RG53, RG56, RG79 | DECIMAL exact pour montants, éviter FLOAT/DOUBLE et calculs financiers en flottant PHP/JS ; montants client à deux décimales. D38-A–B fixent DECIMAL(15,2)/(19,6) et HALF_UP ; transport JSON à arbitrer. |
| RG82 | Remplacement, création, suspension et libération cohérents atomiquement. |
| RG84 | Même situation financière, journal rectifications distinct, concurrence avec paiement/restitution. |
| RG85 | Validité temporelle serveur, relance complète, traitement expiration/renouvellement à préciser. |

## Transactions

InnoDB fournit transactions et verrous d'enregistrement. Laravel DB::transaction et lockForUpdate sont des mécanismes candidats. Les index et requêtes affectent les verrous, dont les verrous de plage. Le niveau d'isolation, l'ordre global des verrous, la stratégie de retry sur deadlocks/timeouts, les clés d'idempotence et les limites des transactions ne sont pas arrêtés. Une reprise technique ne doit jamais reproduire une sortie ou remise d'espèces réelle. Les gardes sont relues dans la transaction. Aucun verrou maintenu pendant une opération humaine ; rapprochement physique à concevoir.

Tests sur MySQL 8.4 réel avec connexions concurrentes, pas uniquement SQLite : T11, T29, T30, T32, T50, T51, T54, T76, T77, T81, T90, T95, T98. Préserver D01–D45 et les 25 frontières logiques TX existantes/proposées (22 initiales + 3 compléments v0.11), pas de nouveaux TX validés ici.

## Références MySQL 8.4

- [Index et unicité des NULL](https://dev.mysql.com/doc/refman/8.4/en/create-index.html)
- [Colonnes générées](https://dev.mysql.com/doc/refman/8.4/en/create-table-generated-columns.html) et [index de colonnes générées](https://dev.mysql.com/doc/refman/8.4/en/create-table-secondary-indexes.html)
- [CHECK](https://dev.mysql.com/doc/refman/8.4/en/create-table-check-constraints.html)
- [Verrouillage et transactions InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-transaction-model.html) ; [erreurs InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-error-handling.html)
- [Types DECIMAL](https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html)

Ces mécanismes sont des options de conception, non des décisions AT supplémentaires. Aucun script SQL écrit ni exécuté.

## Consolidation v0.14 — décisions BD

[MLD/MPD et BD-01–BD-12](database-design/README.md) prévalent sur les options initiales : InnoDB, BIGINT/ULID, colonnes générées et FK composites retenues ; paiement invalide_le synchronisé ; compteurs stock ; journal générique D32 ; DATETIME(6) UTC. Les tables de garde alternatives ne sont pas retenues pour BD-05/06. Les expressions exactes restent candidates à prototyper ; tailles DECIMAL validées en v0.15 (D38-A), aucune cadence/durée par défaut de réservation (D44). Aucune migration.

D38-A–F validés : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP par poste, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base de calcul versionnée. [D38](backend-design/06-arbitrages-D38.md).

## Consolidation v0.19
[TR-02–05](transaction-design/02-isolation-locking.md) : READ COMMITTED, verrous explicites ordonnés, rollback complet et retry technique borné ; paramètres et validation MySQL réelle ouverts. D44-A–F fixent 48h (172800 s), lots et relances ; [politique](transaction-design/05-reservation-policy-D44.md).
