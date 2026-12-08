# Dictionnaire de données — v0.14

Base v0.13 ; décisions BD validées en v0.14. N = NOT NULL, Y = NULL permis. Tous les identifiants internes sont BIGINT UNSIGNED sauf singleton parametres_atelier ; public_id est ULID sur les ressources principales identifiées. Texte libre utf8mb4 ; codes métier et ULID collation binaire ASCII validée. Aucun DEFAULT implicite hors indiqué. DATETIME(6) UTC, horloge serveur ; tailles DECIMAL validées par D38-A, autres longueurs candidates à vérifier. Les champs calculés ne sont pas éditables.

## utilisateurs — Utilisateur

Identity : Identité et rôle unique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| email | VARCHAR(254) | N | Adresse canonisée ; unique |
| mot_de_passe_hash | VARCHAR(255) | N | Hash uniquement ; colonne technique nécessaire à AT-12 |
| nom | VARCHAR(120) | N |  |
| prenom | VARCHAR(120) | N |  |
| actif | TINYINT UNSIGNED | N | Défaut proposé 1 ; 0/1 |
| role | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Role |
| email_verifie_le | DATETIME(6) | Y | Preuve de vérification |

**UNIQUE :** public_id; email. **Index candidats :** FK indexées ; PK.

## clients — Client

Reception : Fiche indépendante du compte ; anciennes fiches conservées

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| nom | VARCHAR(120) | N |  |
| prenom | VARCHAR(120) | N |  |
| telephone | VARCHAR(32) | Y | Pas numérique |
| email_contact | VARCHAR(254) | Y | Coordonnée non identifiante |
| utilisateur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ; Compte CLIENT uniquement, aucun rattachement historique |

**UNIQUE :** public_id; utilisateur_id. **Index candidats :** FK indexées ; PK.

## categories_appareil — CategorieAppareil

Reception : Catégorie de matériel

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| libelle | VARCHAR(150) | N |  |

**UNIQUE :** public_id. **Index candidats :** FK indexées ; PK.

## appareils — Appareil

Reception : Appareil et propriétaire

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| designation | VARCHAR(180) | N |  |
| marque | VARCHAR(120) | Y |  |
| modele | VARCHAR(120) | Y |  |
| numero_serie | VARCHAR(150) | Y | Non unique : absent ou non fiable |
| client_id | BIGINT UNSIGNED | N | FK → clients.id ;  |
| categorie_id | BIGINT UNSIGNED | N | FK → categories_appareil.id ;  |

**UNIQUE :** public_id. **Index candidats :** FK indexées ; PK.

## dossiers_reparation — DossierReparation

Dossiers : Avancement et résultat distincts

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| reference | VARCHAR(64) | N | Référence métier unique |
| recu_le | DATETIME(6) | N | Heure serveur UTC |
| motif_depot | TEXT | N |  |
| avancement | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Avancement |
| resultat | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| fin_sans_travaux_le | DATETIME(6) | Y | Marqueur technique D40 ; auteur/motif dans journal |
| appareil_actif_id | BIGINT UNSIGNED | Y | GENERATED VIRTUAL: CASE WHEN avancement <> CLOTURE THEN appareil_id ELSE NULL END ; UNIQUE |
| appareil_id | BIGINT UNSIGNED | N | FK → appareils.id ;  |
| receptionne_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; reference; appareil_actif_id. **Index candidats :** avancement, recu_le; appareil_id, recu_le.

## affectations_technicien — AffectationTechnicien

Dossiers : Affectation unique et non remplaçable

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| affecte_le | DATETIME(6) | N |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| technicien_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** dossier_id; id, dossier_id. **Index candidats :** technicien_id, dossier_id.

## historiques_statut — HistoriqueStatut

Dossiers : Journal immuable ; trace initiale et fin explicite

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| avant | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | Y | Domaine Avancement |
| apres | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Avancement |
| resultat_avant | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | Y | Domaine ResultatTechnique |
| resultat_apres | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| survenu_le | DATETIME(6) | N |  |
| origine | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine OrigineAction |
| motif | TEXT | Y | Motif si requis |
| code_action | VARCHAR(64) | N | Discriminant technique proposé (dont FIN_SANS_TRAVAUX) |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| initiateur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** dossier_id, survenu_le, id.

## annulations — Annulation

Dossiers : Annulation définitive, distincte de clôture

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| annule_le | DATETIME(6) | N |  |
| motif | TEXT | N |  |
| travaux_commences | TINYINT UNSIGNED | N |  |
| role_auteur_au_moment | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine Role |
| resultat_au_moment | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** dossier_id. **Index candidats :** FK indexées ; PK.

## abandons — Abandon

Dossiers : Signalement puis décision officielle éventuelle

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| signale_le | DATETIME(6) | N |  |
| motif_signalement | TEXT | N |  |
| decide_le | DATETIME(6) | Y |  |
| motif_decision | TEXT | Y |  |
| decision | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine DecisionAbandon |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| signale_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| decide_par_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** dossier_id, signale_le.

## restitutions — Restitution

Dossiers : Une remise réelle et historique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| restitue_le | DATETIME(6) | N |  |
| resultat_conserve | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTechnique |
| solde_au_moment | DECIMAL(15,2) | N | Snapshot du solde à la remise |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| remis_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** dossier_id. **Index candidats :** FK indexées ; PK.

## tarifs_diagnostic — TarifDiagnostic

Diagnostic : Tarif courant par catégorie

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| montant | DECIMAL(15,2) | N |  |
| modifie_le | DATETIME(6) | N |  |
| categorie_id | BIGINT UNSIGNED | N | FK → categories_appareil.id ;  |
| modifie_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** categorie_id. **Index candidats :** FK indexées ; PK.

## accords_diagnostic — AccordDiagnostic

Diagnostic : Consentement immuable horodaté

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| montant_accepte | DECIMAL(15,2) | N |  |
| accepte_le | DATETIME(6) | N |  |
| version_conditions | VARCHAR(128) | Y | Nullable UML ; version conservée si applicable, sinon snapshot dans preuve |
| preuve_accord | TEXT | N | Preuve immuable : référence/snapshot des conditions et confirmation ; format 4.7 ouvert |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| client_signataire_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; dossier_id; id, dossier_id. **Index candidats :** FK indexées ; PK.

## diagnostics — Diagnostic

Diagnostic : Un diagnostic logique ; tarif issu de accord

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| commence_le | DATETIME(6) | Y |  |
| realise_le | DATETIME(6) | Y |  |
| constats | TEXT | N | Constats initiaux ; ajouts tracés |
| conclusion | TEXT | Y |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| accord_id | BIGINT UNSIGNED | N | FK → accords_diagnostic.id ;  |
| technicien_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; dossier_id; accord_id. **Index candidats :** FK indexées ; PK.

## journal_technique — Support transversal générique (BD-03)

Journal append-only ; structure candidate.

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| type_entite | VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin | N | Discriminant technique contrôlé ; liste finale 4.7 |
| entite_id | BIGINT UNSIGNED | N | Identifiant interne cible ; lien logique polymorphe, pas de FK générique |
| type_evenement | VARCHAR(64) CHARACTER SET ascii COLLATE ascii_bin | N | Code contrôlé ; INVESTIGATION_DIAGNOSTIC candidat pour D32 |
| survenu_le | DATETIME(6) | N | Instant serveur UTC explicite |
| origine | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | OrigineAction ; MANUELLE pour D32 |
| auteur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ; obligatoire pour D32 et action manuelle |
| dossier_id | BIGINT UNSIGNED | Y | FK → dossiers_reparation.id ; obligatoire pour D32 |
| donnees | JSON | N | Payload structuré/versionné ; D32 constats et conclusion complémentaire facultative ; aucun secret |

**UNIQUE :** —. **Index candidats :** type_entite, entite_id, survenu_le, id ; dossier_id, survenu_le, id.

## parametres_atelier — ParametresAtelier

Settings : Singleton atelier ; identifiant technique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | TINYINT UNSIGNED | N | PK fixe 1, sans AUTO_INCREMENT |
| duree_validite_devis_jours | INT UNSIGNED | N | DEFAULT 15 |
| duree_reservation_secondes | INT UNSIGNED | Y | Secondes ; DEFAULT 172800 (48 h) D44-A ; NULL historique non configuré à régulariser avant réservation |

**UNIQUE :** —. **Index candidats :** FK indexées ; PK.

## devis — Devis

Quotes : Un devis logique, plusieurs versions

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| reference | VARCHAR(64) | N | Référence métier unique |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |

**UNIQUE :** public_id; dossier_id; reference; id, dossier_id. **Index candidats :** FK indexées ; PK.

## versions_devis — VersionDevis

Quotes : Version historique ; courante si remplacee_le NULL

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| numero | INT UNSIGNED | N | Ordre positif par devis |
| creee_le | DATETIME(6) | N |  |
| soumise_le | DATETIME(6) | Y | Contenu figé dès soumission |
| expire_le | DATETIME(6) | Y | Échéance de décision figée |
| remplacee_le | DATETIME(6) | Y |  |
| montant_diagnostic | DECIMAL(15,2) | N | Snapshot |
| remise | DECIMAL(15,2) | N | Remise fixe MAD hors diagnostic (D38-D) |
| devis_en_vigueur_id | BIGINT UNSIGNED | Y | GENERATED VIRTUAL: CASE WHEN remplacee_le IS NULL THEN devis_id ELSE NULL END ; UNIQUE |
| devis_id | BIGINT UNSIGNED | N | FK → devis.id ;  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ; Redondance contrôlée pour FK composites, même dossier que devis |
| createur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| gerant_remise_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; devis_id, numero; devis_en_vigueur_id; id, dossier_id. **Index candidats :** FK indexées ; PK.

## lignes_devis — LigneDevis

Quotes : Prix et libellé commerciaux historiques

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeLigneDevis |
| libelle | VARCHAR(255) | N |  |
| quantite | INT UNSIGNED | N |  |
| prix_unitaire | DECIMAL(15,2) | N |  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| piece_id | BIGINT UNSIGNED | Y | FK → pieces.id ;  |

**UNIQUE :** —. **Index candidats :** FK indexées ; PK.

## decisions_devis — DecisionDevis

Quotes : Décision terminale, immuable

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| choix | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ChoixDevis |
| decide_le | DATETIME(6) | N |  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| client_decideur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** version_id. **Index candidats :** FK indexées ; PK.

## interventions — Intervention

Interventions : Tentative planifiable avant sortie

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| debut_le | DATETIME(6) | Y | Premier début de cette tentative ; jamais effacé |
| fin_le | DATETIME(6) | Y |  |
| etat | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine EtatIntervention |
| operations_realisees | TEXT | N | Texte éventuellement vide à planification |
| observations | TEXT | Y |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| affectation_id | BIGINT UNSIGNED | N | FK → affectations_technicien.id ;  |

**UNIQUE :** public_id; id, dossier_id. **Index candidats :** dossier_id, debut_le.

## tests_techniques — TestTechnique

Interventions : Résultats techniques, historique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| libelle | VARCHAR(255) | N |  |
| realise_le | DATETIME(6) | N |  |
| resultat | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ResultatTest |
| observations | TEXT | Y |  |
| intervention_id | BIGINT UNSIGNED | N | FK → interventions.id ;  |
| realise_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** intervention_id, realise_le.

## pieces — Piece

Stock : Référence et stock physique ; CUMP courant

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| reference | VARCHAR(64) | N | Unique |
| designation | VARCHAR(180) | N |  |
| seuil_minimal | INT UNSIGNED | N |  |
| stock_physique | INT UNSIGNED | N | Valeur matérialisée ; initial 0 proposé |
| cump | DECIMAL(19,6) | N | 6 décimales HALF_UP ; zéro si physique nul (D38-C) |
| stock_reserve | INT UNSIGNED | N | Projection matérialisée transactionnelle ; initial 0 proposé |
| stock_disponible | INT UNSIGNED | N | GENERATED VIRTUAL: stock_physique - stock_reserve |

**UNIQUE :** public_id; reference. **Index candidats :** FK indexées ; PK.

## demandes_piece — DemandePiece

Stock : Besoin technique sans effet physique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| quantite | INT UNSIGNED | N |  |
| demandee_le | DATETIME(6) | N |  |
| motif | TEXT | Y |  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| piece_id | BIGINT UNSIGNED | N | FK → pieces.id ;  |
| demandeur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id. **Index candidats :** dossier_id, piece_id.

## reservations_stock — ReservationStock

Stock : Quantité réservée historiquement ; lot commun

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| quantite_initiale | INT UNSIGNED | N |  |
| creee_le | DATETIME(6) | N |  |
| reference_operation | VARCHAR(64) | N | Identifiant lot, non unique seul ; idempotence 4.8 |
| expire_le | DATETIME(6) | N | Échéance UTC du lot : creee_le + durée snapshot D44-B ; non modifiable rétroactivement |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| piece_id | BIGINT UNSIGNED | N | FK → pieces.id ;  |

**UNIQUE :** public_id; id, dossier_id, piece_id; reference_operation, piece_id. **Index candidats :** piece_id, expire_le; version_id, piece_id.

## evenements_reservation — EvenementReservation

Stock : Journal immuable réservation/libération

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeEvenementReservation |
| quantite | INT UNSIGNED | N |  |
| survenu_le | DATETIME(6) | N |  |
| origine | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine OrigineAction |
| motif | TEXT | Y |  |
| reservation_id | BIGINT UNSIGNED | N | FK → reservations_stock.id ;  |
| initiateur_id | BIGINT UNSIGNED | Y | FK → utilisateurs.id ;  |

**UNIQUE :** —. **Index candidats :** reservation_id, type, survenu_le.

## mouvements_stock — MouvementStock

Stock : Journal physique, retour et perte liés à sortie origine

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeMouvementStock |
| quantite | INT UNSIGNED | N |  |
| date_mouvement | DATETIME(6) | N |  |
| cout_unitaire_historique | DECIMAL(19,6) | Y | Coût historique à 6 décimales (D38-A/B) |
| motif | TEXT | Y |  |
| piece_id | BIGINT UNSIGNED | N | FK → pieces.id ;  |
| responsable_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |
| reservation_id | BIGINT UNSIGNED | Y | FK → reservations_stock.id ;  |
| intervention_id | BIGINT UNSIGNED | Y | FK → interventions.id ;  |
| dossier_id | BIGINT UNSIGNED | Y | FK → dossiers_reparation.id ;  |
| sortie_origine_id | BIGINT UNSIGNED | Y | FK → mouvements_stock.id ;  |

**UNIQUE :** public_id; id, piece_id. **Index candidats :** piece_id, date_mouvement, id; reservation_id, type; sortie_origine_id, type.

## frais_reels — FraisReel

Finance : Frais hors diagnostic, preuve autorisation et dépense

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| nature | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine NatureFrais |
| libelle | VARCHAR(255) | N |  |
| montant | DECIMAL(15,2) | N |  |
| engage_le | DATETIME(6) | N |  |
| justificatif | TEXT | N | Format et stockage privé à définir 4.7 |
| preuve_autorisation | TEXT | N |  |
| quantite_imputee | INT UNSIGNED | Y | Si pièce |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| version_id | BIGINT UNSIGNED | N | FK → versions_devis.id ;  |
| sortie_id | BIGINT UNSIGNED | Y | FK → mouvements_stock.id ;  |
| saisi_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id. **Index candidats :** dossier_id, engage_le.

## situations_financieres — SituationFinanciere

Finance : Absente avant finalisation ; montant courant et base historique

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| montant_final | DECIMAL(15,2) | N |  |
| finalise_le | DATETIME(6) | N |  |
| base_calcul | TEXT | N | Snapshot technique du calcul ; format à préciser ; mis à jour uniquement avec rectification tracée |
| dossier_id | BIGINT UNSIGNED | N | FK → dossiers_reparation.id ;  |
| version_base_id | BIGINT UNSIGNED | Y | FK → versions_devis.id ; Dernier accepté applicable, NULL sans devis accepté |
| finalise_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ; Auteur finalisation (support audit) |

**UNIQUE :** public_id; dossier_id; version_base_id. **Index candidats :** FK indexées ; PK.

## paiements — Paiement

Finance : Encaissements historiques, espèces uniquement

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| montant | DECIMAL(15,2) | N |  |
| encaisse_le | DATETIME(6) | N |  |
| mode | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine ModePaiement (ESPECES) |
| reference_recu | VARCHAR(64) | N | Référence technique ; reçu réel seulement |
| invalide_le | DATETIME(6) | Y | Projection synchronisée à la correction, NULL tant que valide |
| situation_valide_id | BIGINT UNSIGNED | Y | GENERATED VIRTUAL: CASE WHEN invalide_le IS NULL THEN situation_id ELSE NULL END ; UNIQUE |
| situation_id | BIGINT UNSIGNED | N | FK → situations_financieres.id ;  |
| encaisse_par_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; reference_recu; situation_valide_id. **Index candidats :** situation_id, encaisse_le.

## corrections_paiement — CorrectionPaiement

Finance : Correction fictive ou remboursement réel intégral

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| type | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine TypeCorrection |
| montant | DECIMAL(15,2) | N |  |
| motif | TEXT | N |  |
| decision_dette | VARCHAR(32) CHARACTER SET ascii COLLATE ascii_bin | N | Domaine DecisionDette |
| corrige_le | DATETIME(6) | N |  |
| paiement_id | BIGINT UNSIGNED | N | FK → paiements.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id; paiement_id. **Index candidats :** FK indexées ; PK.

## rectifications_montant — RectificationMontant

Finance : Journal financier distinct, immuable

| Colonne | Type SQL candidat | Nullable | Sémantique |
| --- | --- | --- | --- |
| id | BIGINT UNSIGNED | N | PK AUTO_INCREMENT |
| public_id | CHAR(26) CHARACTER SET ascii COLLATE ascii_bin | N | ULID canonique ; UNIQUE ; généré par application |
| ancien_montant | DECIMAL(15,2) | N |  |
| nouveau_montant | DECIMAL(15,2) | N |  |
| rectifie_le | DATETIME(6) | N |  |
| motif | TEXT | N |  |
| justificatifs | TEXT | N |  |
| reference_base_calcul | TEXT | N | Preuve de recalcul ; format à déterminer |
| base_calcul_avant | TEXT | N | Snapshot technique de la base précédente |
| situation_id | BIGINT UNSIGNED | N | FK → situations_financieres.id ;  |
| auteur_id | BIGINT UNSIGNED | N | FK → utilisateurs.id ;  |

**UNIQUE :** public_id. **Index candidats :** situation_id, rectifie_le, id.

## Montants — BD-08 / D38

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.

## Dates — BD-09

DATETIME(6) UTC, horloge serveur de confiance. DATETIME ne convertit pas automatiquement les fuseaux : normaliser en UTC à l'écriture et interpréter comme UTC à la lecture ; préciser formats API, affichage et configuration de connexion en 4.5/4.7. Aucun DEFAULT/ON UPDATE implicite sur événements historiques. Les échéances sont comparées à l'instant serveur, pas à l'heure client ; décision strictement avant échéance. Pas de TIMESTAMP(6) retenu.

## Journal technique générique — BD-03 / D32

La table journal_technique remplace la table dédiée aux investigations. Elle ne remplace ni HistoriqueStatut ni les journaux métier de stock et finance. Les 30 classes, 64 AS et 17 énumérations restent inchangées. Les neuf colonnes du journal sont une structure candidate, pas une nouvelle classe métier.

Pour D32 : type_entite=DIAGNOSTIC, entite_id=diagnostics.id, type_evenement=INVESTIGATION_DIAGNOSTIC, origine=MANUELLE, auteur_id et dossier_id obligatoires. Le workflow vérifie diagnostic du même dossier, affectation unique, technicien actif et autorisé, absence de fin incompatible, payload valide (constats non vides ; conclusion complémentaire facultative). Écriture append-only dans la même transaction ; auteur et instant serveur UTC. Constats initiaux et conclusion historique finalisée intacts, tarif unique. Aucun événement différé comme preuve de l'investigation.

La cible polymorphe n'a pas de FK SQL universelle : contrôler type, existence et appartenance sous verrou approprié ; interdire suppression laissant une trace orpheline. Les FK auteur/dossier RESTRICT sont réelles. Lecture filtrée selon droits. Aucun mot de passe, jeton ou secret dans le payload. Liste des événements, schéma/version payload, contrôle append-only, accès, rétention et protection de preuve à préciser 4.7–4.8 ; ne jamais purger une preuve métier requise. Le journal n'est pas une seconde source d'état.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).


[Politique D44-A–F](../transaction-design/05-reservation-policy-D44.md). 31 tables et 256 colonnes conservées ; structures techniques hors MPD, aucun DDL.
