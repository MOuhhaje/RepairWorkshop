# Domaines — 17 énumérations UML (BD-04 validée)

VARCHAR(32) ASCII binaire + CHECK pour codes persistés ; PHP backed enums et unions TS. Pas de table de lookup ni de nouveaux états métier. Deux énumérations dérivées, jamais colonnes autonomes.

| Énumération | Valeurs | Stockage |
| --- | --- | --- |
| Role | GERANT, RECEPTIONNISTE, TECHNICIEN, GESTIONNAIRE_STOCK, CLIENT | VARCHAR + CHECK |
| Avancement | RECU, ATTENTE_ACCORD_DIAGNOSTIC, DIAGNOSTIC, ATTENTE_DEVIS, ATTENTE_DECISION, ATTENTE_PIECES, PRET_TRAVAUX, EN_REPARATION, SUSPENDU, EN_TEST, A_RESTITUER, ANNULE, CLOTURE | VARCHAR + CHECK |
| ResultatTechnique | NON_DETERMINE, SUCCES, ECHEC, NON_REALISE, INTERROMPU | VARCHAR + CHECK |
| OrigineAction | MANUELLE, AUTOMATIQUE | VARCHAR + CHECK |
| DecisionAbandon | EN_ATTENTE, ABANDON_CONFIRME, NON_CONFIRME | VARCHAR + CHECK |
| ChoixDevis | ACCEPTE, REFUSE | VARCHAR + CHECK |
| EtatVersionDevis | BROUILLON, SOUMIS, ACCEPTE, REFUSE, EXPIRE, REMPLACE | Projection |
| TypeLigneDevis | PIECE, MAIN_OEUVRE, AUTRE | VARCHAR + CHECK |
| EtatIntervention | PLANIFIEE, EN_COURS, SUSPENDUE, TERMINEE, ARRETEE | VARCHAR + CHECK |
| ResultatTest | REUSSI, ECHOUE | VARCHAR + CHECK |
| TypeEvenementReservation | RESERVATION, LIBERATION | VARCHAR + CHECK |
| TypeMouvementStock | ENTREE, SORTIE, RETOUR, PERTE_EN_STOCK, PERTE_APRES_SORTIE, AJUSTEMENT_PLUS, AJUSTEMENT_MOINS | VARCHAR + CHECK |
| NatureFrais | PIECE, MAIN_OEUVRE, EXTERNE, AUTRE | VARCHAR + CHECK |
| EtatFinancier | NON_FINALISE, NON_FACTURABLE, A_REGLER, REGLE, DETTE_ABANDONNEE | Projection |
| ModePaiement | ESPECES | VARCHAR + CHECK |
| TypeCorrection | ANNULATION_ERREUR, REMBOURSEMENT | VARCHAR + CHECK |
| DecisionDette | MAINTIEN, ABANDON_INTEGRAL | VARCHAR + CHECK |

Codes techniques du journal distincts des énumérations métier. OrigineAction réutilisée ; liste de codes et schéma payload ouverts.
