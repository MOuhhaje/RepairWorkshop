# Dictionnaire des classes — v0.11

Source canonique [PlantUML intégral](DCL-COMPLET.puml). 30 classes, 17 énumérations. Identifiant et Instant abstraits ; MontantMAD décimal exact à deux décimales côté client ; Decimal : précision interne ouverte D38. `/` dérivé, `[0..1]` facultatif. Opérations métier indicatives, non signatures Eloquent.

## Utilisateur

Compte unique, rôle et vérification ; droits côté serveur.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| email | String |
| nom | String |
| prenom | String |
| actif | Boolean |
| role | Role |
| emailVerifieLe | Instant [0..1] |
| estActif() | Boolean |
| estVerifie() | Boolean |
| activer() | Opération |
| desactiver() | Opération |

## Client

Fiche distincte du compte ; anciennes fiches non rattachées.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| nom | String |
| prenom | String |
| telephone | String [0..1] |
| emailContact | String [0..1] |
| modifierCoordonnees() | Opération |
| estAdmissibleReception() | Boolean |

## CategorieAppareil

Classement et tarif par catégorie.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| libelle | String |
| renommer() | Opération |

## Appareil

Bien identifié, propriétaire unique.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| designation | String |
| marque | String [0..1] |
| modele | String [0..1] |
| numeroSerie | String [0..1] |
| modifierDescription() | Opération |

## DossierReparation

Agrégat central ; états distincts, une seule affectation et situation facultative jusqu'à finalisation.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| reference | String |
| recuLe | Instant |
| motifDepot | String |
| avancement | Avancement |
| resultat | ResultatTechnique |
| /premierDebutTravaux | Instant [0..1] |
| /cloture | Boolean |
| /restitue | Boolean |
| ouvrir() | Opération |
| affecter() | Opération |
| changerAvancement() | Opération |
| peutAnnuler(role) | Boolean |
| peutRestituer() | Boolean |

## AffectationTechnicien

Affectation initiale unique, auteur et date conservés ; aucune réaffectation.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| affecteLe | Instant |
| attribuerUneFois() | Opération |

## HistoriqueStatut

Journal des changements de statut et résultat, y compris INTERROMPU.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| avant | Avancement [0..1] |
| apres | Avancement |
| resultatAvant | ResultatTechnique [0..1] |
| resultatApres | ResultatTechnique |
| survenuLe | Instant |
| origine | OrigineAction |
| motif | String [0..1] |
| consigner() | Opération |

## Annulation

Événement définitif, garde selon premier démarrage et résultat établi.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| annuleLe | Instant |
| motif | String |
| travauxCommences | Boolean |
| roleAuteurAuMoment | Role |
| resultatAuMoment | ResultatTechnique |
| enregistrer() | Opération |

## Abandon

Signalement et décision du gérant distincts.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| signaleLe | Instant |
| motifSignalement | String |
| decideLe | Instant [0..1] |
| motifDecision | String [0..1] |
| decision | DecisionAbandon |
| signaler() | Opération |
| decider() | Opération |

## Restitution

Remise réelle, issue et solde historiques.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| restitueLe | Instant |
| resultatConserve | ResultatTechnique |
| soldeAuMoment | MontantMAD |
| enregistrerRemise() | Opération |

## TarifDiagnostic

Tarif courant configurable.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| montant | MontantMAD |
| modifieLe | Instant |
| modifierMontant() | Opération |

## AccordDiagnostic

Preuve numérique du propriétaire, tarif historique.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| montantAccepte | MontantMAD |
| accepteLe | Instant |
| versionConditions | String [0..1] |
| estValidePour(dossier) | Boolean |

## Diagnostic

Un diagnostic logique ; investigations tracées sans deuxième tarif.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| commenceLe | Instant [0..1] |
| realiseLe | Instant [0..1] |
| constats | Texte |
| conclusion | Texte [0..1] |
| enregistrerConstats() | Opération |
| finaliser() | Opération |
| estRealise() | Boolean |
| montantDu() | MontantMAD |

## ParametresAtelier

Durée configurable des devis, 15 jours par défaut.

| Attribut / opération | Type ou signature |
| --- | --- |
| dureeValiditeDevisJours | Integer = 15 |
| modifierDureeValidite() | Opération |

## Devis

Identité logique unique par dossier.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| reference | String |
| creerVersion() | Opération |
| versionEnVigueur() | VersionDevis |
| dernierAccepte() | VersionDevis [0..1] |

## VersionDevis

Proposition historique, échéance et montants ; immuable après accord.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| numero | Integer |
| creeeLe | Instant |
| soumiseLe | Instant [0..1] |
| expireLe | Instant [0..1] |
| remplaceeLe | Instant [0..1] |
| montantDiagnostic | MontantMAD |
| remise | MontantMAD |
| /total | MontantMAD |
| /etat | EtatVersionDevis |
| calculerTotal() | MontantMAD |
| soumettre() | Opération |
| estAcceptable(aDate) | Boolean |
| remplacer() | Opération |

## LigneDevis

Pièce ou prestation ; quantités et prix contrôlés.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| type | TypeLigneDevis |
| libelle | String |
| quantite | Integer |
| prixUnitaire | MontantMAD |
| /sousTotal | MontantMAD |
| calculerSousTotal() | MontantMAD |

## DecisionDevis

Décision définitive unique par version, propriétaire seul.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| choix | ChoixDevis |
| decideLe | Instant |
| enregistrerDecision() | Opération |

## Intervention

Planification puis début effectif ; plusieurs interventions, même affectation et version autorisante.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| debutLe | Instant [0..1] |
| finLe | Instant [0..1] |
| etat | EtatIntervention |
| operationsRealisees | Texte |
| observations | Texte [0..1] |
| demarrer() | Opération |
| suspendre() | Opération |
| terminer() | Opération |

## TestTechnique

Tests successifs, auteur et résultat conservés.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| libelle | String |
| realiseLe | Instant |
| resultat | ResultatTest |
| observations | Texte [0..1] |
| enregistrerResultat() | Opération |

## Piece

Stock physique, CUMP et valeurs dérivées ; précision ouverte.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| reference | String |
| designation | String |
| seuilMinimal | Integer |
| stockPhysique | Integer |
| cump | Decimal |
| /stockReserve | Integer |
| /stockDisponible | Integer |
| calculerDisponible() | Integer |
| estStockFaible() | Boolean |
| valoriserEntree() | Opération |

## DemandePiece

Besoin technique, sans effet stock.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| quantite | Integer |
| demandeeLe | Instant |
| motif | String [0..1] |
| enregistrerBesoin() | Opération |
| modifierAvantTraitement() | Opération |

## ReservationStock

Engagement atomique par version et dossier.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| quantiteInitiale | Integer |
| creeeLe | Instant |
| referenceOperation | Identifiant |
| /quantiteSortie | Integer |
| /quantiteLiberee | Integer |
| /restant | Integer |
| calculerRestant() | Integer |
| liberer(qte) | Opération |

## EvenementReservation

Journal d'engagement/libération.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| type | TypeEvenementReservation |
| quantite | Integer |
| survenuLe | Instant |
| origine | OrigineAction |
| motif | String [0..1] |
| consigner() | Opération |

## MouvementStock

Sortie, retour/perte liés, coût historique ; consommation dérivée.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| type | TypeMouvementStock |
| quantite | Integer |
| dateMouvement | Instant |
| coutUnitaireHistorique | Decimal [0..1] |
| motif | String [0..1] |
| /variationPhysique | Integer |
| /consommePresume | Integer [0..1] |
| calculerVariation() | Integer |
| calculerConsommePresume() | Integer |

## FraisReel

Frais hors diagnostic justifiés et autorisés ; catégories/barèmes ouverts.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| nature | NatureFrais |
| libelle | String |
| montant | MontantMAD |
| engageLe | Instant |
| justificatif | Texte |
| preuveAutorisation | Texte |
| quantiteImputee | Integer [0..1] |
| estJustifie() | Boolean |
| estAutorise() | Boolean |

## SituationFinanciere

Créée uniquement à la finalisation ; montant et date obligatoires, zéro valide ; solde dérivé.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| montantFinal | MontantMAD |
| finaliseLe | Instant |
| /encaisseNet | MontantMAD |
| /detteAbandonnee | MontantMAD |
| /soldeExigible | MontantMAD |
| /etat | EtatFinancier |
| creerAuMontantFinalise() | Opération |
| calculerNet() | MontantMAD |
| calculerSolde() | MontantMAD |

## Paiement

Espèces intégrales, historique conservé.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| montant | MontantMAD |
| encaisseLe | Instant |
| mode | ModePaiement = ESPECES |
| referenceRecu | String |
| /valide | Boolean |
| enregistrerEncaissement() | Opération |
| estValide() | Boolean |

## CorrectionPaiement

Correction unique, motif et dette maintenue/abandonnée.

| Attribut / opération | Type ou signature |
| --- | --- |
| id | Identifiant |
| type | TypeCorrection |
| montant | MontantMAD |
| motif | String |
| decisionDette | DecisionDette |
| corrigeLe | Instant |
| annulerErreur() | Opération |
| rembourserIntegralement() | Opération |

## Énumérations

| Enum | Valeurs |
| --- | --- |
| Role | GERANT, RECEPTIONNISTE, TECHNICIEN, GESTIONNAIRE_STOCK, CLIENT |
| Avancement | RECU, ATTENTE_ACCORD_DIAGNOSTIC, DIAGNOSTIC, ATTENTE_DEVIS, ATTENTE_DECISION, ATTENTE_PIECES, PRET_TRAVAUX, EN_REPARATION, SUSPENDU, EN_TEST, A_RESTITUER, ANNULE, CLOTURE |
| ResultatTechnique | NON_DETERMINE, SUCCES, ECHEC, NON_REALISE, INTERROMPU |
| OrigineAction | MANUELLE, AUTOMATIQUE |
| DecisionAbandon | EN_ATTENTE, ABANDON_CONFIRME, NON_CONFIRME |
| ChoixDevis | ACCEPTE, REFUSE |
| EtatVersionDevis | BROUILLON, SOUMIS, ACCEPTE, REFUSE, EXPIRE, REMPLACE |
| TypeLigneDevis | PIECE, MAIN_OEUVRE, AUTRE |
| EtatIntervention | PLANIFIEE, EN_COURS, SUSPENDUE, TERMINEE, ARRETEE |
| ResultatTest | REUSSI, ECHOUE |
| TypeEvenementReservation | RESERVATION, LIBERATION |
| TypeMouvementStock | ENTREE, SORTIE, RETOUR, PERTE_EN_STOCK, PERTE_APRES_SORTIE, AJUSTEMENT_PLUS, AJUSTEMENT_MOINS |
| NatureFrais | PIECE, MAIN_OEUVRE, EXTERNE, AUTRE |
| EtatFinancier | NON_FINALISE, NON_FACTURABLE, A_REGLER, REGLE, DETTE_ABANDONNEE |
| ModePaiement | ESPECES |
| TypeCorrection | ANNULATION_ERREUR, REMBOURSEMENT |
| DecisionDette | MAINTIEN, ABANDON_INTEGRAL |

`NON_FINALISE` est un état de lecture dérivé de l'absence de SituationFinanciere, pas un état persisté dans une instance créée. INTERROMPU distinct de ECHEC. Voir [CI](03-contraintes.md).


## RectificationMontant

Preuve métier distincte de CorrectionPaiement, proposée pour D43/RG84. Attributs : id Identifiant ; ancienMontant et nouveauMontant MontantMAD ; rectifieLe Instant ; motif, justificatifs et referenceBaseCalcul Texte (représentation technique ouverte). Opération enregistrerRectification(). Une situation possède 0..* rectifications, chacune un auteur gérant. SituationFinanciere.rectifierMontant() conserve la même instance et recalcule le solde ; aucune modification après tout paiement historique ou restitution/clôture. ReservationStock.estValideA(instant) est une opération conceptuelle ; durée configurable D44, représentation/échéance/relance à définir. HistoriqueStatut porte la fin explicite D40 ; aucune nouvelle classe de fin imposée.
