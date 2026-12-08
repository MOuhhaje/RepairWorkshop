# Registre BD — décisions validées v0.14

Validation explicite 8 décembre 2026. D01–D45, AT-01–AT-16, AG-01–AG-12 inchangées.

| ID | Décision validée | Conséquences et limites |
| --- | --- | --- |
| BD-01 | BIGINT interne + ULID public | BIGINT UNSIGNED AUTO_INCREMENT sauf singleton ; public_id CHAR(26) ASCII binaire ; liste API finale 4.5. |
| BD-02 | InnoDB, utf8mb4, mode strict, codes ASCII binaires | Collations texte/email/référence et normalisation à confirmer. |
| BD-03 | 30 tables métier + journal technique générique | journal_technique, pas de table dédiée ; structure/payload/audit à préciser. |
| BD-04 | VARCHAR + CHECK, enums PHP et types TS | 15 domaines persistés, 2 projections ; aucun état métier ajouté. |
| BD-05 | Colonnes générées uniques et FK composites | Garde active/courante, cibles UNIQUE ; compatibilité DDL à tester. |
| BD-06 | invalide_le synchronisé avec correction + UNIQUE générée | Garde paiement valide, correction atomique, historique préservé. |
| BD-07 | Physique et réservé matérialisés ; disponible généré | Compteurs réconciliables, gardes transactionnelles. |
| BD-08 | Reporter toutes les tailles DECIMAL définitives à la validation D38 | p MAD et p/s coûts ouverts ; MAD 2 décimales maintenu. |
| BD-09 | DATETIME(6) UTC, horloge serveur | UTC obligatoire ; formats API et affichage ouverts. |
| BD-10 | Singleton, devis 15 jours, durée réserve configurable sans défaut imposé | Unité secondes candidate ; expiration/renouvellement/relance 4.8. |
| BD-11 | PK/FK/UNIQUE et index composites candidats ; EXPLAIN ultérieur | Index à éprouver sur requêtes/données représentatives. |
| BD-12 | RESTRICT, aucun effacement en cascade des historiques, gardes transactionnelles et audit | Audit détaillé, rétention, archivage et sécurité à définir. |

## Points spécifiques à vérifier avant finalisation MPD


1. Les relations AS-09/26/45 exigent au moins une ligne fille ; le workflow impose ce minimum (pas une FK seule). AS-27 est une unicité conditionnelle et invariant exact un courant par devis après commit, pas une 65e association ni un FK vers colonne virtuelle.
2. Les FK composites impliquent des UNIQUE cibles redondants par rapport à PK, assumés pour garantir la cohérence. Pas de FK sur colonne virtuelle. Vérifier l'ordre des DDL et la compatibilité réelle MySQL 8.4 lors d'un prototype séparé autorisé.
3. AS-01 compte CLIENT facultatif ; aucune réattribution aux fiches historiques. Immuabilité d'affectation et de l'appartenance historique d'un dossier, politique de changement de propriété non validée.
4. Les colonnes techniques ajoutées ne modifient pas UML : preuve accord, base calcul, auteur finalisation, invalidation paiement, marqueur fin sans travaux, discriminant d'action, ULID, échéance et compteur de réserve. D38/D44/D45 restent ouverts.
5. Infrastructure Laravel (sessions, jobs, failed_jobs, cache éventuel, compléments audit, notifications, documents privés) : tables et structures non définies ici, à spécifier en 4.7–4.9. Aucun service n'a été lancé.

## Montants — BD-08 / D38

DECIMAL(p,2) pour MAD : échelle 2 imposée par D22, précision totale p ouverte. DECIMAL(p,s) pour CUMP/coûts internes : p et s ouverts. Notation documentaire symbolique, non DDL. Aucune taille définitive, aucun arrondi, barème ou précision CUMP imposés. Ne pas utiliser DECIMAL sans paramètres, FLOAT/DOUBLE ou arrondi silencieux. Fixer tailles, plages et calcul intermédiaire avec D38 avant migration.

## Dates — BD-09

DATETIME(6) UTC, horloge serveur de confiance. DATETIME ne convertit pas automatiquement les fuseaux : normaliser en UTC à l'écriture et interpréter comme UTC à la lecture ; préciser formats API, affichage et configuration de connexion en 4.5/4.7. Aucun DEFAULT/ON UPDATE implicite sur événements historiques. Les échéances sont comparées à l'instant serveur, pas à l'heure client ; décision strictement avant échéance. Pas de TIMESTAMP(6) retenu.
