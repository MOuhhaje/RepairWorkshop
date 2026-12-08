# Catalogue Eloquent — v0.15
Base : [d326ed0](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0) · [MLD](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/04-architecture/database-design/01-mld.md) · [AS](https://github.com/MOuhhaje/RepairWorkshop/tree/d326ed0207bf31dd2762febd00ba40b474622ca0/docs/04-architecture/database-design/04-cles-index-contraintes.md).

31 modèles candidats : 30 métier et JournalTechnique. Les noms de table explicites évitent l'inflexion anglaise de Laravel. PK id incrémentale sauf ParametresAtelier ; public_id ULID uniquement sur les ressources ayant la colonne du MPD. Route binding explicite sur public_id pour ressources publiques, pas sur id interne ; autorisation obligatoire. Les clés composites de BD-05 sont des contraintes SQL, pas des PK Eloquent composites. Les relations Eloquent simples n'assurent pas seules la cohérence des FK composites.

Pas de created_at/updated_at implicites si absents du MPD : désactiver timestamps conventionnels et renseigner explicitement les instants métier UTC au serveur ; format de persistance microsecondes à tester. Modèles typés : enums PHP pour domaines persistés, immutable_datetime pour événements, bool/int pour booléens/quantités, Value Objects Money et UnitCost validés (BK-10/D38-A–B) ; pas de float. Projections EtatVersionDevis, EtatFinancier via services de lecture ; champs générés jamais dans assignation. Attributs sensibles exclus des Resources. Pas de SoftDeletes universel, ni de update/delete générique des historiques. Mass assignment par liste explicite et DTO ; aucun role, auteur, état, coût, timestamp de preuve ou total accepté du client comme source d'autorité. Modèle Utilisateur adapte provider, champ hash et email_verifie_le aux contrats Laravel ; détails en 4.7. Ne pas activer HasUlids sur PK id par inadvertance : génération de public_id seulement. Eager loading et projections sélectionnées ; éviter serialization d'objets Eloquent directement et N+1. Relations inverses listées comme contrat de conception, à implémenter seulement si utilisées.

| Module | Modèle | Table | ULID | Responsabilité | Casts particuliers |
| --- | --- | --- | --- | --- | --- |
| Identity | Utilisateur | utilisateurs | oui | Authenticatable, rôle, actif, vérification email ; hash masqué | role:Role, actif:bool, email_verifie_le:immutable_datetime |
| Reception | Client | clients | oui | Compte facultatif ; fiche historique non rattachable automatiquement | — |
| Reception | CategorieAppareil | categories_appareil | oui | Catégorie et tarif courant | — |
| Reception | Appareil | appareils | oui | Propriété historique | — |
| Dossiers | DossierReparation | dossiers_reparation | oui | État technique et avancement distincts ; garde active générée | avancement:Avancement, resultat:ResultatTechnique |
| Dossiers | AffectationTechnicien | affectations_technicien | non | Une affectation immuable par dossier | affecte_le:immutable_datetime |
| Dossiers | HistoriqueStatut | historiques_statut | non | Append-only ; transition et acteur | avant/apres:Avancement, resultat_avant/apres:ResultatTechnique, origine:OrigineAction |
| Dossiers | Annulation | annulations | non | Événement unique et motif ; pas de réouverture | role_auteur_au_moment:Role, resultat_au_moment:ResultatTechnique, travaux_commences:bool |
| Dossiers | Abandon | abandons | non | Signalement puis décision G ; pas de suppression physique | decision:DecisionAbandon |
| Dossiers | Restitution | restitutions | non | Événement unique, solde snapshot zéro | resultat_conserve:ResultatTechnique, solde_au_moment:Money |
| Diagnostic | TarifDiagnostic | tarifs_diagnostic | non | Tarif courant par catégorie ; pas de réécriture des accords | montant:Money |
| Diagnostic | AccordDiagnostic | accords_diagnostic | oui | Snapshot du tarif et preuve du propriétaire, append-only | montant_accepte:Money |
| Diagnostic | Diagnostic | diagnostics | oui | Diagnostic logique unique ; constats initiaux historiques | commence_le/realise_le:immutable_datetime |
| Quotes | Devis | devis | oui | Un devis logique par dossier | — |
| Quotes | VersionDevis | versions_devis | oui | Contenu figé dès soumission ; état dérivé et garde courante | montant_diagnostic/remise:Money |
| Quotes | LigneDevis | lignes_devis | non | Quantité entière et prix snapshot, figé après soumission | type:TypeLigneDevis, prix_unitaire:Money |
| Quotes | DecisionDevis | decisions_devis | non | Une décision propriétaire par version, append-only | choix:ChoixDevis |
| Stock | Piece | pieces | oui | Physique/réservé matérialisés ; disponible généré | cump:UnitCost, quantités:int |
| Stock | DemandePiece | demandes_piece | oui | Besoins exprimés, pas réservation | quantite:int |
| Stock | ReservationStock | reservations_stock | oui | Réserve initiale et validité ; restant dérivé | quantite_initiale:int |
| Stock | EvenementReservation | evenements_reservation | non | Journal des réserves/libérations | type:TypeEvenementReservation, origine:OrigineAction |
| Stock | MouvementStock | mouvements_stock | oui | Historique physique/valorisation, origine retour/perte | type:TypeMouvementStock, cout_unitaire_historique:UnitCost? |
| Interventions | Intervention | interventions | oui | Tentatives, état, début effectif ; jamais réouvrir terminal | etat:EtatIntervention |
| Interventions | TestTechnique | tests_techniques | non | Trace test ; ne réouvre pas intervention terminée | resultat:ResultatTest |
| Finance | FraisReel | frais_reels | oui | Dépense autorisée justifiée et lien version historique | nature:NatureFrais, montant:Money |
| Finance | SituationFinanciere | situations_financieres | oui | Créée à finalisation, dette/solde dérivés | montant_final:Money |
| Finance | Paiement | paiements | oui | Original immuable sauf projection technique invalide_le | montant:Money, mode:ModePaiement |
| Finance | CorrectionPaiement | corrections_paiement | oui | Correction intégrale unique, dette explicitée | type:TypeCorrection, decision_dette:DecisionDette, montant:Money |
| Finance | RectificationMontant | rectifications_montant | oui | Historique ancien/nouveau, preuves, auteur | ancien_montant/nouveau_montant:Money |
| Settings | ParametresAtelier | parametres_atelier | non | Singleton id=1 non incrémenté | durées:int |
| Shared / Audit | JournalTechnique | journal_technique | non | Support append-only ; discriminants contrôlés, aucune FK polymorphe | origine:OrigineAction, donnees:array/DTO validé |

## Relations : 64 AS + 4 FK support
| AS | Enfant | Méthode enfant | Colonne | Parent | Inverse | Nullabilité |
| --- | --- | --- | --- | --- | --- | --- |
| AS-01 | Client | utilisateur : belongsTo | utilisateur_id | Utilisateur | client : hasOne | NULL |
| AS-02 | Appareil | client : belongsTo | client_id | Client | appareils : hasMany | NOT NULL |
| AS-03 | Appareil | categorie : belongsTo | categorie_id | CategorieAppareil | appareils : hasMany | NOT NULL |
| AS-04 | DossierReparation | appareil : belongsTo | appareil_id | Appareil | dossiers : hasMany | NOT NULL |
| AS-05 | DossierReparation | receptionnePar : belongsTo | receptionne_par_id | Utilisateur | dossiersReceptionnes : hasMany | NOT NULL |
| AS-06 | AffectationTechnicien | dossier : belongsTo | dossier_id | DossierReparation | affectation : hasOne | NOT NULL |
| AS-07 | AffectationTechnicien | technicien : belongsTo | technicien_id | Utilisateur | affectationsTechniques : hasMany | NOT NULL |
| AS-08 | AffectationTechnicien | auteur : belongsTo | auteur_id | Utilisateur | affectationsCreees : hasMany | NOT NULL |
| AS-09 | HistoriqueStatut | dossier : belongsTo | dossier_id | DossierReparation | historiquesStatut : hasMany | NOT NULL |
| AS-10 | HistoriqueStatut | initiateur : belongsTo | initiateur_id | Utilisateur | transitionsInitiees : hasMany | NULL |
| AS-11 | Annulation | dossier : belongsTo | dossier_id | DossierReparation | annulation : hasOne | NOT NULL |
| AS-12 | Annulation | auteur : belongsTo | auteur_id | Utilisateur | annulations : hasMany | NOT NULL |
| AS-13 | Abandon | dossier : belongsTo | dossier_id | DossierReparation | abandons : hasMany | NOT NULL |
| AS-14 | Abandon | signalePar : belongsTo | signale_par_id | Utilisateur | abandonsSignales : hasMany | NOT NULL |
| AS-15 | Abandon | decidePar : belongsTo | decide_par_id | Utilisateur | abandonsDecides : hasMany | NULL |
| AS-16 | Restitution | dossier : belongsTo | dossier_id | DossierReparation | restitution : hasOne | NOT NULL |
| AS-17 | Restitution | remisPar : belongsTo | remis_par_id | Utilisateur | restitutions : hasMany | NOT NULL |
| AS-18 | TarifDiagnostic | categorie : belongsTo | categorie_id | CategorieAppareil | tarifDiagnostic : hasOne | NOT NULL |
| AS-19 | TarifDiagnostic | modifiePar : belongsTo | modifie_par_id | Utilisateur | tarifsModifies : hasMany | NOT NULL |
| AS-20 | AccordDiagnostic | dossier : belongsTo | dossier_id | DossierReparation | accordDiagnostic : hasOne | NOT NULL |
| AS-21 | AccordDiagnostic | clientSignataire : belongsTo | client_signataire_id | Utilisateur | accordsSignes : hasMany | NOT NULL |
| AS-22 | Diagnostic | dossier : belongsTo | dossier_id | DossierReparation | diagnostic : hasOne | NOT NULL |
| AS-23 | Diagnostic | accord : belongsTo | accord_id | AccordDiagnostic | diagnostic : hasOne | NOT NULL |
| AS-24 | Diagnostic | technicien : belongsTo | technicien_id | Utilisateur | diagnostics : hasMany | NOT NULL |
| AS-25 | Devis | dossier : belongsTo | dossier_id | DossierReparation | devis : hasOne | NOT NULL |
| AS-26 | VersionDevis | devis : belongsTo | devis_id | Devis | versions : hasMany | NOT NULL |
| AS-27 | VersionDevis | — | devis_en_vigueur_id (générée) | Devis | versionEnVigueur : hasOne filtrée | logique |
| AS-28 | VersionDevis | createur : belongsTo | createur_id | Utilisateur | versionsCreees : hasMany | NOT NULL |
| AS-29 | VersionDevis | gerantRemise : belongsTo | gerant_remise_id | Utilisateur | remisesAppliquees : hasMany | NULL |
| AS-30 | LigneDevis | version : belongsTo | version_id | VersionDevis | lignes : hasMany | NOT NULL |
| AS-31 | LigneDevis | piece : belongsTo | piece_id | Piece | lignesDevis : hasMany | NULL |
| AS-32 | DecisionDevis | version : belongsTo | version_id | VersionDevis | decision : hasOne | NOT NULL |
| AS-33 | DecisionDevis | clientDecideur : belongsTo | client_decideur_id | Utilisateur | decisionsDevis : hasMany | NOT NULL |
| AS-34 | Intervention | dossier : belongsTo | dossier_id | DossierReparation | interventions : hasMany | NOT NULL |
| AS-35 | Intervention | version : belongsTo | version_id | VersionDevis | interventions : hasMany | NOT NULL |
| AS-36 | Intervention | affectation : belongsTo | affectation_id | AffectationTechnicien | interventions : hasMany | NOT NULL |
| AS-37 | TestTechnique | intervention : belongsTo | intervention_id | Intervention | tests : hasMany | NOT NULL |
| AS-38 | TestTechnique | realisePar : belongsTo | realise_par_id | Utilisateur | testsRealises : hasMany | NOT NULL |
| AS-39 | DemandePiece | dossier : belongsTo | dossier_id | DossierReparation | demandesPieces : hasMany | NOT NULL |
| AS-40 | DemandePiece | piece : belongsTo | piece_id | Piece | demandes : hasMany | NOT NULL |
| AS-41 | DemandePiece | demandeur : belongsTo | demandeur_id | Utilisateur | demandesPieces : hasMany | NOT NULL |
| AS-42 | ReservationStock | version : belongsTo | version_id | VersionDevis | reservations : hasMany | NOT NULL |
| AS-43 | ReservationStock | dossier : belongsTo | dossier_id | DossierReparation | reservations : hasMany | NOT NULL |
| AS-44 | ReservationStock | piece : belongsTo | piece_id | Piece | reservations : hasMany | NOT NULL |
| AS-45 | EvenementReservation | reservation : belongsTo | reservation_id | ReservationStock | evenements : hasMany | NOT NULL |
| AS-46 | EvenementReservation | initiateur : belongsTo | initiateur_id | Utilisateur | evenementsReservation : hasMany | NULL |
| AS-47 | MouvementStock | piece : belongsTo | piece_id | Piece | mouvements : hasMany | NOT NULL |
| AS-48 | MouvementStock | responsable : belongsTo | responsable_id | Utilisateur | mouvementsEnregistres : hasMany | NOT NULL |
| AS-49 | MouvementStock | reservation : belongsTo | reservation_id | ReservationStock | mouvements : hasMany | NULL |
| AS-50 | MouvementStock | intervention : belongsTo | intervention_id | Intervention | mouvements : hasMany | NULL |
| AS-51 | MouvementStock | dossier : belongsTo | dossier_id | DossierReparation | mouvements : hasMany | NULL |
| AS-52 | MouvementStock | sortieOrigine : belongsTo | sortie_origine_id | MouvementStock | retoursEtPertes : hasMany | NULL |
| AS-53 | FraisReel | dossier : belongsTo | dossier_id | DossierReparation | fraisReels : hasMany | NOT NULL |
| AS-54 | FraisReel | version : belongsTo | version_id | VersionDevis | fraisReels : hasMany | NOT NULL |
| AS-55 | FraisReel | sortie : belongsTo | sortie_id | MouvementStock | fraisImputes : hasMany | NULL |
| AS-56 | FraisReel | saisiPar : belongsTo | saisi_par_id | Utilisateur | fraisSaisis : hasMany | NOT NULL |
| AS-57 | SituationFinanciere | dossier : belongsTo | dossier_id | DossierReparation | situationFinanciere : hasOne | NOT NULL |
| AS-58 | SituationFinanciere | versionBase : belongsTo | version_base_id | VersionDevis | situationBase : hasOne | NULL |
| AS-59 | Paiement | situation : belongsTo | situation_id | SituationFinanciere | paiements : hasMany | NOT NULL |
| AS-60 | Paiement | encaissePar : belongsTo | encaisse_par_id | Utilisateur | paiementsEncaisses : hasMany | NOT NULL |
| AS-61 | CorrectionPaiement | paiement : belongsTo | paiement_id | Paiement | correction : hasOne | NOT NULL |
| AS-62 | CorrectionPaiement | auteur : belongsTo | auteur_id | Utilisateur | correctionsPaiement : hasMany | NOT NULL |
| AS-63 | RectificationMontant | situation : belongsTo | situation_id | SituationFinanciere | rectifications : hasMany | NOT NULL |
| AS-64 | RectificationMontant | auteur : belongsTo | auteur_id | Utilisateur | rectificationsMontant : hasMany | NOT NULL |
| S1 | JournalTechnique | dossier : belongsTo | dossier_id | DossierReparation | journalTechnique : hasMany | NULL |
| S2 | JournalTechnique | auteur : belongsTo | auteur_id | Utilisateur | journalTechnique : hasMany | NULL |
| S3 | VersionDevis | dossier : belongsTo | dossier_id | DossierReparation | versionsDevis : hasMany | NOT NULL |
| S4 | SituationFinanciere | finalisePar : belongsTo | finalise_par_id | Utilisateur | situationsFinalisees : hasMany | NOT NULL |

AS-27 : hasOne filtrée par remplacee_le NULL, index généré assure au plus un courant ; workflow assure au moins un. Ne pas confondre dernière version acceptée et version courante. AS-09/26/45 : minimum un enfant par workflow. D32 : JournalTechnique cible DIAGNOSTIC par type_entite + entite_id ; pas de morphTo arbitraire depuis payload client, liste autorisée et vérification cible/dossier/acteur. Le journal n'est pas une classe métier ni une source d'état. AS-52 : vérifier origine SORTIE, même pièce et cohérence dossier ; pas de cumul retour+perte supérieur à sortie. D33 : aucun changement technicien. AS-58 unique nullable selon MPD ; base de calcul historique et rectification à confirmer en conception.

Références Laravel : https://laravel.com/docs/13.x/eloquent ; https://laravel.com/docs/13.x/eloquent-relationships ; https://laravel.com/docs/13.x/eloquent-mutators ; https://laravel.com/docs/13.x/routing. Aucune classe PHP écrite.

## Consolidation v0.15
BK-01–BK-10 et D38-A–F validés. Noms de classes/méthodes et détails non arbitrés restent indicatifs. [Politique tarifaire normative](06-arbitrages-D38.md) prévaut sur les mentions antérieures de report D38. Aucun code ou test exécuté.

Money (MAD) DECIMAL(15,2) et UnitCost DECIMAL(19,6) : casts/objets de valeur exacts Brick Math, HALF_UP explicite. La forme physique des preuves de temps/taux historique reste ouverte ; pas de colonne supplémentaire validée.
