# MLD — 30 tables métier + journal technique générique (v0.14)

PK id, FK suffixe _id ; U = unicité, ? = nullable, G = généré ; pas de table supplémentaire pour les cinq composants transversaux. Les cardinalités minimales 1..* du journal et des versions exigent création atomique, pas une FK seule.

| Module | Relation | Attributs (PK / FK / valeurs) |
| --- | --- | --- |
| Identity | utilisateurs | id [PK], public_id, email, mot_de_passe_hash, nom, prenom, actif, role, email_verifie_le? |
| Reception | clients | id [PK], public_id, nom, prenom, telephone?, email_contact?, utilisateur_id [FK]? |
| Reception | categories_appareil | id [PK], public_id, libelle |
| Reception | appareils | id [PK], public_id, designation, marque?, modele?, numero_serie?, client_id [FK], categorie_id [FK] |
| Dossiers | dossiers_reparation | id [PK], public_id, reference, recu_le, motif_depot, avancement, resultat, fin_sans_travaux_le?, appareil_actif_id [G]?, appareil_id [FK], receptionne_par_id [FK] |
| Dossiers | affectations_technicien | id [PK], affecte_le, dossier_id [FK], technicien_id [FK], auteur_id [FK] |
| Dossiers | historiques_statut | id [PK], avant?, apres, resultat_avant?, resultat_apres, survenu_le, origine, motif?, code_action, dossier_id [FK], initiateur_id [FK]? |
| Dossiers | annulations | id [PK], annule_le, motif, travaux_commences, role_auteur_au_moment, resultat_au_moment, dossier_id [FK], auteur_id [FK] |
| Dossiers | abandons | id [PK], signale_le, motif_signalement, decide_le?, motif_decision?, decision, dossier_id [FK], signale_par_id [FK], decide_par_id [FK]? |
| Dossiers | restitutions | id [PK], restitue_le, resultat_conserve, solde_au_moment, dossier_id [FK], remis_par_id [FK] |
| Diagnostic | tarifs_diagnostic | id [PK], montant, modifie_le, categorie_id [FK], modifie_par_id [FK] |
| Diagnostic | accords_diagnostic | id [PK], public_id, montant_accepte, accepte_le, version_conditions?, preuve_accord, dossier_id [FK], client_signataire_id [FK] |
| Diagnostic | diagnostics | id [PK], public_id, commence_le?, realise_le?, constats, conclusion?, dossier_id [FK], accord_id [FK], technicien_id [FK] |
| Support transversal | journal_technique | id [PK], type_entite, entite_id [lien logique], type_evenement, survenu_le, origine, auteur_id [FK]?, dossier_id [FK]?, donnees |
| Settings | parametres_atelier | id [PK], duree_validite_devis_jours, duree_reservation_secondes? |
| Quotes | devis | id [PK], public_id, reference, dossier_id [FK] |
| Quotes | versions_devis | id [PK], public_id, numero, creee_le, soumise_le?, expire_le?, remplacee_le?, montant_diagnostic, remise, devis_en_vigueur_id [G]?, devis_id [FK], dossier_id [FK], createur_id [FK], gerant_remise_id [FK]? |
| Quotes | lignes_devis | id [PK], type, libelle, quantite, prix_unitaire, version_id [FK], piece_id [FK]? |
| Quotes | decisions_devis | id [PK], choix, decide_le, version_id [FK], client_decideur_id [FK] |
| Interventions | interventions | id [PK], public_id, debut_le?, fin_le?, etat, operations_realisees, observations?, dossier_id [FK], version_id [FK], affectation_id [FK] |
| Interventions | tests_techniques | id [PK], libelle, realise_le, resultat, observations?, intervention_id [FK], realise_par_id [FK] |
| Stock | pieces | id [PK], public_id, reference, designation, seuil_minimal, stock_physique, cump, stock_reserve, stock_disponible [G] |
| Stock | demandes_piece | id [PK], public_id, quantite, demandee_le, motif?, dossier_id [FK], piece_id [FK], demandeur_id [FK] |
| Stock | reservations_stock | id [PK], public_id, quantite_initiale, creee_le, reference_operation, expire_le, version_id [FK], dossier_id [FK], piece_id [FK] |
| Stock | evenements_reservation | id [PK], type, quantite, survenu_le, origine, motif?, reservation_id [FK], initiateur_id [FK]? |
| Stock | mouvements_stock | id [PK], public_id, type, quantite, date_mouvement, cout_unitaire_historique?, motif?, piece_id [FK], responsable_id [FK], reservation_id [FK]?, intervention_id [FK]?, dossier_id [FK]?, sortie_origine_id [FK]? |
| Finance | frais_reels | id [PK], public_id, nature, libelle, montant, engage_le, justificatif, preuve_autorisation, quantite_imputee?, dossier_id [FK], version_id [FK], sortie_id [FK]?, saisi_par_id [FK] |
| Finance | situations_financieres | id [PK], public_id, montant_final, finalise_le, base_calcul, dossier_id [FK], version_base_id [FK]?, finalise_par_id [FK] |
| Finance | paiements | id [PK], public_id, montant, encaisse_le, mode, reference_recu, invalide_le?, situation_valide_id [G]?, situation_id [FK], encaisse_par_id [FK] |
| Finance | corrections_paiement | id [PK], public_id, type, montant, motif, decision_dette, corrige_le, paiement_id [FK], auteur_id [FK] |
| Finance | rectifications_montant | id [PK], public_id, ancien_montant, nouveau_montant, rectifie_le, motif, justificatifs, reference_base_calcul, base_calcul_avant, situation_id [FK], auteur_id [FK] |

## Journal technique générique — BD-03 / D32

La table journal_technique remplace la table dédiée aux investigations. Elle ne remplace ni HistoriqueStatut ni les journaux métier de stock et finance. Les 30 classes, 64 AS et 17 énumérations restent inchangées. Les neuf colonnes du journal sont une structure candidate, pas une nouvelle classe métier.

Pour D32 : type_entite=DIAGNOSTIC, entite_id=diagnostics.id, type_evenement=INVESTIGATION_DIAGNOSTIC, origine=MANUELLE, auteur_id et dossier_id obligatoires. Le workflow vérifie diagnostic du même dossier, affectation unique, technicien actif et autorisé, absence de fin incompatible, payload valide (constats non vides ; conclusion complémentaire facultative). Écriture append-only dans la même transaction ; auteur et instant serveur UTC. Constats initiaux et conclusion historique finalisée intacts, tarif unique. Aucun événement différé comme preuve de l'investigation.

La cible polymorphe n'a pas de FK SQL universelle : contrôler type, existence et appartenance sous verrou approprié ; interdire suppression laissant une trace orpheline. Les FK auteur/dossier RESTRICT sont réelles. Lecture filtrée selon droits. Aucun mot de passe, jeton ou secret dans le payload. Liste des événements, schéma/version payload, contrôle append-only, accès, rétention et protection de preuve à préciser 4.7–4.8 ; ne jamais purger une preuve métier requise. Le journal n'est pas une seconde source d'état.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).
