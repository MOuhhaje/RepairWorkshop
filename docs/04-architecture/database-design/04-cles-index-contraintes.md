# MPD — clés, index et contraintes (v0.14 ; expressions candidates)

Pas de script DDL exécutable. PK id sur 31 tables ; singleton parametres_atelier fixe, sans auto-incrément. Toutes les FK historiques RESTRICT/NO ACTION (pas de CASCADE, pas de SET NULL) ; nullable pour liens optionnels à la création, pas pour effacer historique. Les FK composites remplacent ou complètent les liens simples selon plan final : types, signe et collation identiques ; cibles UNIQUE explicites. InnoDB indexe FK ; ajouter index composites utiles et éviter doublons après EXPLAIN. CHECK MySQL ne lit pas d’autres lignes ; NULL admis seulement quand explicitement prévu. Vérifier restrictions MySQL concernant CHECK/FK/colonnes générées lors d’un prototype, avant migration.

## FK simples / traçabilité AS
| AS | Table enfant | FK | Parent | Null | Cardinalité parent → enfant |
| --- | --- | --- | --- | --- | --- |
| AS-01 | clients | utilisateur_id | utilisateurs | Oui | 0..1 |
| AS-02 | appareils | client_id | clients | Non | 0..N |
| AS-03 | appareils | categorie_id | categories_appareil | Non | 0..N |
| AS-04 | dossiers_reparation | appareil_id | appareils | Non | 0..N |
| AS-05 | dossiers_reparation | receptionne_par_id | utilisateurs | Non | 0..N |
| AS-06 | affectations_technicien | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-07 | affectations_technicien | technicien_id | utilisateurs | Non | 0..N |
| AS-08 | affectations_technicien | auteur_id | utilisateurs | Non | 0..N |
| AS-09 | historiques_statut | dossier_id | dossiers_reparation | Non | 1..N (minimum par workflow) |
| AS-10 | historiques_statut | initiateur_id | utilisateurs | Oui | 0..N |
| AS-11 | annulations | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-12 | annulations | auteur_id | utilisateurs | Non | 0..N |
| AS-13 | abandons | dossier_id | dossiers_reparation | Non | 0..N |
| AS-14 | abandons | signale_par_id | utilisateurs | Non | 0..N |
| AS-15 | abandons | decide_par_id | utilisateurs | Oui | 0..N |
| AS-16 | restitutions | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-17 | restitutions | remis_par_id | utilisateurs | Non | 0..N |
| AS-18 | tarifs_diagnostic | categorie_id | categories_appareil | Non | 0..1 |
| AS-19 | tarifs_diagnostic | modifie_par_id | utilisateurs | Non | 0..N |
| AS-20 | accords_diagnostic | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-21 | accords_diagnostic | client_signataire_id | utilisateurs | Non | 0..N |
| AS-22 | diagnostics | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-23 | diagnostics | accord_id | accords_diagnostic | Non | 0..1 |
| AS-24 | diagnostics | technicien_id | utilisateurs | Non | 0..N |
| Support | journal_technique | dossier_id | dossiers_reparation | Oui | 0..N |
| Support | journal_technique | auteur_id | utilisateurs | Oui | 0..N |
| AS-25 | devis | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-26 | versions_devis | devis_id | devis | Non | 1..N (minimum par workflow) |
| Support | versions_devis | dossier_id | dossiers_reparation | Non | 0..N |
| AS-28 | versions_devis | createur_id | utilisateurs | Non | 0..N |
| AS-29 | versions_devis | gerant_remise_id | utilisateurs | Oui | 0..N |
| AS-30 | lignes_devis | version_id | versions_devis | Non | 0..N |
| AS-31 | lignes_devis | piece_id | pieces | Oui | 0..N |
| AS-32 | decisions_devis | version_id | versions_devis | Non | 0..1 |
| AS-33 | decisions_devis | client_decideur_id | utilisateurs | Non | 0..N |
| AS-34 | interventions | dossier_id | dossiers_reparation | Non | 0..N |
| AS-35 | interventions | version_id | versions_devis | Non | 0..N |
| AS-36 | interventions | affectation_id | affectations_technicien | Non | 0..N |
| AS-37 | tests_techniques | intervention_id | interventions | Non | 0..N |
| AS-38 | tests_techniques | realise_par_id | utilisateurs | Non | 0..N |
| AS-39 | demandes_piece | dossier_id | dossiers_reparation | Non | 0..N |
| AS-40 | demandes_piece | piece_id | pieces | Non | 0..N |
| AS-41 | demandes_piece | demandeur_id | utilisateurs | Non | 0..N |
| AS-42 | reservations_stock | version_id | versions_devis | Non | 0..N |
| AS-43 | reservations_stock | dossier_id | dossiers_reparation | Non | 0..N |
| AS-44 | reservations_stock | piece_id | pieces | Non | 0..N |
| AS-45 | evenements_reservation | reservation_id | reservations_stock | Non | 1..N (minimum par workflow) |
| AS-46 | evenements_reservation | initiateur_id | utilisateurs | Oui | 0..N |
| AS-47 | mouvements_stock | piece_id | pieces | Non | 0..N |
| AS-48 | mouvements_stock | responsable_id | utilisateurs | Non | 0..N |
| AS-49 | mouvements_stock | reservation_id | reservations_stock | Oui | 0..N |
| AS-50 | mouvements_stock | intervention_id | interventions | Oui | 0..N |
| AS-51 | mouvements_stock | dossier_id | dossiers_reparation | Oui | 0..N |
| AS-52 | mouvements_stock | sortie_origine_id | mouvements_stock | Oui | 0..N |
| AS-53 | frais_reels | dossier_id | dossiers_reparation | Non | 0..N |
| AS-54 | frais_reels | version_id | versions_devis | Non | 0..N |
| AS-55 | frais_reels | sortie_id | mouvements_stock | Oui | 0..N |
| AS-56 | frais_reels | saisi_par_id | utilisateurs | Non | 0..N |
| AS-57 | situations_financieres | dossier_id | dossiers_reparation | Non | 0..1 |
| AS-58 | situations_financieres | version_base_id | versions_devis | Oui | 0..1 |
| Support | situations_financieres | finalise_par_id | utilisateurs | Non | 0..N |
| AS-59 | paiements | situation_id | situations_financieres | Non | 0..N |
| AS-60 | paiements | encaisse_par_id | utilisateurs | Non | 0..N |
| AS-61 | corrections_paiement | paiement_id | paiements | Non | 0..1 |
| AS-62 | corrections_paiement | auteur_id | utilisateurs | Non | 0..N |
| AS-63 | rectifications_montant | situation_id | situations_financieres | Non | 0..N |
| AS-64 | rectifications_montant | auteur_id | utilisateurs | Non | 0..N |
| AS-27 | versions_devis | devis_en_vigueur_id (générée) | devis | Oui | Lien logique, PAS une FK ; exactement 1 par devis via workflow ; UNIQUE assure au plus 1 |

## FK composites (stratégie validée, expressions candidates)
| Enfant | Colonnes | Parent | Cible UNIQUE |
| --- | --- | --- | --- |
| versions_devis | devis_id, dossier_id | devis | id, dossier_id |
| diagnostics | accord_id, dossier_id | accords_diagnostic | id, dossier_id |
| interventions | version_id, dossier_id | versions_devis | id, dossier_id |
| interventions | affectation_id, dossier_id | affectations_technicien | id, dossier_id |
| reservations_stock | version_id, dossier_id | versions_devis | id, dossier_id |
| mouvements_stock | reservation_id, dossier_id, piece_id | reservations_stock | id, dossier_id, piece_id |
| mouvements_stock | intervention_id, dossier_id | interventions | id, dossier_id |
| mouvements_stock | sortie_origine_id, piece_id | mouvements_stock | id, piece_id |
| frais_reels | version_id, dossier_id | versions_devis | id, dossier_id |
| situations_financieres | version_base_id, dossier_id | versions_devis | id, dossier_id |

Pour mouvements dont clés composites optionnelles sont partiellement NULL, une FK composite est contournée par NULL : les gardes SORTIE exigent toutes les clés, et les services vérifient le dossier, la pièce et le type de mouvement ; retour/perte rattachés à la sortie originale.

## Contraintes UNIQUE
| Table | Colonnes |
| --- | --- |
| utilisateurs | public_id |
| utilisateurs | email |
| clients | public_id |
| clients | utilisateur_id |
| categories_appareil | public_id |
| appareils | public_id |
| dossiers_reparation | public_id |
| dossiers_reparation | reference |
| dossiers_reparation | appareil_actif_id |
| affectations_technicien | dossier_id |
| affectations_technicien | id, dossier_id |
| annulations | dossier_id |
| restitutions | dossier_id |
| tarifs_diagnostic | categorie_id |
| accords_diagnostic | public_id |
| accords_diagnostic | dossier_id |
| accords_diagnostic | id, dossier_id |
| diagnostics | public_id |
| diagnostics | dossier_id |
| diagnostics | accord_id |
| devis | public_id |
| devis | dossier_id |
| devis | reference |
| devis | id, dossier_id |
| versions_devis | public_id |
| versions_devis | devis_id, numero |
| versions_devis | devis_en_vigueur_id |
| versions_devis | id, dossier_id |
| decisions_devis | version_id |
| interventions | public_id |
| interventions | id, dossier_id |
| pieces | public_id |
| pieces | reference |
| demandes_piece | public_id |
| reservations_stock | public_id |
| reservations_stock | id, dossier_id, piece_id |
| reservations_stock | reference_operation, piece_id |
| mouvements_stock | public_id |
| mouvements_stock | id, piece_id |
| frais_reels | public_id |
| situations_financieres | public_id |
| situations_financieres | dossier_id |
| situations_financieres | version_base_id |
| paiements | public_id |
| paiements | reference_recu |
| paiements | situation_valide_id |
| corrections_paiement | public_id |
| corrections_paiement | paiement_id |
| rectifications_montant | public_id |

## Index secondaires candidats (en plus des PK, UNIQUE et FK)
| Table | Colonnes ordonnées |
| --- | --- |
| dossiers_reparation | avancement, recu_le |
| dossiers_reparation | appareil_id, recu_le |
| affectations_technicien | technicien_id, dossier_id |
| historiques_statut | dossier_id, survenu_le, id |
| abandons | dossier_id, signale_le |
| journal_technique | type_entite, entite_id, survenu_le, id |
| journal_technique | dossier_id, survenu_le, id |
| interventions | dossier_id, debut_le |
| tests_techniques | intervention_id, realise_le |
| demandes_piece | dossier_id, piece_id |
| reservations_stock | piece_id, expire_le |
| reservations_stock | version_id, piece_id |
| evenements_reservation | reservation_id, type, survenu_le |
| mouvements_stock | piece_id, date_mouvement, id |
| mouvements_stock | reservation_id, type |
| mouvements_stock | sortie_origine_id, type |
| frais_reels | dossier_id, engage_le |
| paiements | situation_id, encaisse_le |
| rectifications_montant | situation_id, rectifie_le, id |

## CHECK candidats
| Table | Expression (sans DDL) | Motif |
| --- | --- | --- |
| utilisateurs | actif IN (0,1) | RG03/80 |
| annulations | travaux_commences IN (0,1) | Snapshot D24 |
| restitutions | solde_au_moment = 0 AND resultat_conserve <> 'NON_DETERMINE' | D17, D37 |
| tarifs_diagnostic | montant > 0 | CI-04 |
| accords_diagnostic | montant_accepte > 0 | Tarif accepté positif |
| diagnostics | realise_le IS NULL OR (commence_le IS NOT NULL AND realise_le >= commence_le) | Chronologie |
| parametres_atelier | id = 1 AND duree_validite_devis_jours > 0 AND (duree_reservation_secondes IS NULL OR duree_reservation_secondes > 0) | Singleton et durées positives ; existence garantie initialisation |
| versions_devis | numero > 0 AND montant_diagnostic >= 0 AND remise >= 0 | Montants et numéro |
| versions_devis | (soumise_le IS NULL AND expire_le IS NULL) OR (soumise_le IS NOT NULL AND expire_le IS NOT NULL AND soumise_le >= creee_le AND expire_le > soumise_le) | Chronologie soumission/échéance |
| versions_devis | remplacee_le IS NULL OR remplacee_le >= creee_le | Chronologie |
| interventions | (etat <> 'PLANIFIEE' OR (debut_le IS NULL AND fin_le IS NULL)) AND (etat NOT IN ('EN_COURS','SUSPENDUE','TERMINEE') OR debut_le IS NOT NULL) AND (etat NOT IN ('TERMINEE','ARRETEE') OR fin_le IS NOT NULL) AND (fin_le IS NULL OR debut_le IS NULL OR fin_le >= debut_le) | ARRETEE peut survenir avant début ; phase 4.8 garde exacte |
| pieces | stock_reserve <= stock_physique AND cump >= 0 | RG21 ; UNSIGNED assure non négativité en mode strict |
| demandes_piece | quantite > 0 | Quantité positive |
| reservations_stock | quantite_initiale > 0 AND expire_le > creee_le | Durée positive ; renouvellement à arbitrer |
| evenements_reservation | quantite > 0 | Quantité positive |
| mouvements_stock | quantite > 0 AND (cout_unitaire_historique IS NULL OR cout_unitaire_historique >= 0) | RG16/24 |
| situations_financieres | montant_final >= 0 | Zéro admis |
| paiements | montant > 0 AND mode = 'ESPECES' AND (invalide_le IS NULL OR invalide_le >= encaisse_le) | D06/D18/D29 ; absence de partiel via transaction |
| corrections_paiement | montant > 0 AND (type <> 'ANNULATION_ERREUR' OR decision_dette = 'MAINTIEN') | D29 ; égalité montant original par service |
| rectifications_montant | ancien_montant >= 0 AND nouveau_montant >= 0 | D43 ; même situation, avant paiement/restitution |
| utilisateurs | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| utilisateurs | role IN ('GERANT', 'RECEPTIONNISTE', 'TECHNICIEN', 'GESTIONNAIRE_STOCK', 'CLIENT') | Domaine Role ; NULL selon dictionnaire |
| clients | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| categories_appareil | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| appareils | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| dossiers_reparation | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| dossiers_reparation | avancement IN ('RECU', 'ATTENTE_ACCORD_DIAGNOSTIC', 'DIAGNOSTIC', 'ATTENTE_DEVIS', 'ATTENTE_DECISION', 'ATTENTE_PIECES', 'PRET_TRAVAUX', 'EN_REPARATION', 'SUSPENDU', 'EN_TEST', 'A_RESTITUER', 'ANNULE', 'CLOTURE') | Domaine Avancement ; NULL selon dictionnaire |
| dossiers_reparation | resultat IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| historiques_statut | avant IN ('RECU', 'ATTENTE_ACCORD_DIAGNOSTIC', 'DIAGNOSTIC', 'ATTENTE_DEVIS', 'ATTENTE_DECISION', 'ATTENTE_PIECES', 'PRET_TRAVAUX', 'EN_REPARATION', 'SUSPENDU', 'EN_TEST', 'A_RESTITUER', 'ANNULE', 'CLOTURE') | Domaine Avancement ; NULL selon dictionnaire |
| historiques_statut | apres IN ('RECU', 'ATTENTE_ACCORD_DIAGNOSTIC', 'DIAGNOSTIC', 'ATTENTE_DEVIS', 'ATTENTE_DECISION', 'ATTENTE_PIECES', 'PRET_TRAVAUX', 'EN_REPARATION', 'SUSPENDU', 'EN_TEST', 'A_RESTITUER', 'ANNULE', 'CLOTURE') | Domaine Avancement ; NULL selon dictionnaire |
| historiques_statut | resultat_avant IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| historiques_statut | resultat_apres IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| historiques_statut | origine IN ('MANUELLE', 'AUTOMATIQUE') | Domaine OrigineAction ; NULL selon dictionnaire |
| annulations | role_auteur_au_moment IN ('GERANT', 'RECEPTIONNISTE', 'TECHNICIEN', 'GESTIONNAIRE_STOCK', 'CLIENT') | Domaine Role ; NULL selon dictionnaire |
| annulations | resultat_au_moment IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| abandons | decision IN ('EN_ATTENTE', 'ABANDON_CONFIRME', 'NON_CONFIRME') | Domaine DecisionAbandon ; NULL selon dictionnaire |
| restitutions | resultat_conserve IN ('NON_DETERMINE', 'SUCCES', 'ECHEC', 'NON_REALISE', 'INTERROMPU') | Domaine ResultatTechnique ; NULL selon dictionnaire |
| accords_diagnostic | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| diagnostics | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| devis | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| versions_devis | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| lignes_devis | type IN ('PIECE', 'MAIN_OEUVRE', 'AUTRE') | Domaine TypeLigneDevis ; NULL selon dictionnaire |
| decisions_devis | choix IN ('ACCEPTE', 'REFUSE') | Domaine ChoixDevis ; NULL selon dictionnaire |
| interventions | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| interventions | etat IN ('PLANIFIEE', 'EN_COURS', 'SUSPENDUE', 'TERMINEE', 'ARRETEE') | Domaine EtatIntervention ; NULL selon dictionnaire |
| tests_techniques | resultat IN ('REUSSI', 'ECHOUE') | Domaine ResultatTest ; NULL selon dictionnaire |
| pieces | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| demandes_piece | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| reservations_stock | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| evenements_reservation | type IN ('RESERVATION', 'LIBERATION') | Domaine TypeEvenementReservation ; NULL selon dictionnaire |
| evenements_reservation | origine IN ('MANUELLE', 'AUTOMATIQUE') | Domaine OrigineAction ; NULL selon dictionnaire |
| mouvements_stock | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| mouvements_stock | type IN ('ENTREE', 'SORTIE', 'RETOUR', 'PERTE_EN_STOCK', 'PERTE_APRES_SORTIE', 'AJUSTEMENT_PLUS', 'AJUSTEMENT_MOINS') | Domaine TypeMouvementStock ; NULL selon dictionnaire |
| frais_reels | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| frais_reels | nature IN ('PIECE', 'MAIN_OEUVRE', 'EXTERNE', 'AUTRE') | Domaine NatureFrais ; NULL selon dictionnaire |
| situations_financieres | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| paiements | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| paiements | mode IN ('ESPECES') | Domaine ModePaiement ; NULL selon dictionnaire |
| corrections_paiement | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| corrections_paiement | type IN ('ANNULATION_ERREUR', 'REMBOURSEMENT') | Domaine TypeCorrection ; NULL selon dictionnaire |
| corrections_paiement | decision_dette IN ('MAINTIEN', 'ABANDON_INTEGRAL') | Domaine DecisionDette ; NULL selon dictionnaire |
| rectifications_montant | CHAR_LENGTH(public_id) = 26 | Format complet ULID canonique vérifié par application |
| lignes_devis | quantite > 0 AND prix_unitaire >= 0 | Contraintes locales indépendantes des FK |
| frais_reels | montant >= 0 | Montant non négatif ; forme pièce en service |


## Gardes de forme à appliquer en service transactionnel

Les expressions ci-dessous touchent des FK ; elles ne sont pas proposées comme CHECK SQL tant que les restrictions MySQL sur actions référentielles ne sont pas validées.

| Table | Expression logique | Motif |
| --- | --- | --- |
| abandons | (decision = 'EN_ATTENTE' AND decide_le IS NULL AND decide_par_id IS NULL AND motif_decision IS NULL) OR (decision <> 'EN_ATTENTE' AND decide_le IS NOT NULL AND decide_par_id IS NOT NULL AND motif_decision IS NOT NULL AND decide_le >= signale_le) | Cohérence de décision ; rôle dans service |
| versions_devis | remise = 0 OR gerant_remise_id IS NOT NULL | Remise tracée ; rôle au service |
| lignes_devis | quantite > 0 AND prix_unitaire >= 0 AND (type <> 'PIECE' OR piece_id IS NOT NULL) | CI-05 ; non-PIECE ne requiert pas de référence |
| mouvements_stock | (type <> 'SORTIE' OR (reservation_id IS NOT NULL AND intervention_id IS NOT NULL AND dossier_id IS NOT NULL AND cout_unitaire_historique IS NOT NULL)) AND ((type IN ('RETOUR','PERTE_APRES_SORTIE') AND sortie_origine_id IS NOT NULL) OR (type NOT IN ('RETOUR','PERTE_APRES_SORTIE') AND sortie_origine_id IS NULL)) AND (type NOT IN ('ENTREE','RETOUR') OR cout_unitaire_historique IS NOT NULL) | Forme du mouvement ; type de sortie origine et coûts identiques vérifiés transactionnellement |
| frais_reels | montant >= 0 AND (nature <> 'PIECE' OR (sortie_id IS NOT NULL AND quantite_imputee IS NOT NULL AND quantite_imputee > 0)) | Frais pièce contrôlés ; cumul inter-lignes via service |

## Journal générique

CHECK origine IN ('MANUELLE','AUTOMATIQUE') candidat. Lien logique D32 vers diagnostics (type_entite, entite_id) ; pas de FK polymorphe, pas d'AS supplémentaire. FK auteur/dossier réelles ; guards d'appartenance, type et payload dans le workflow. Voir dictionnaire. Tailles DECIMAL ouvertes, DATETIME(6) UTC. Aucun DDL testé.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).
