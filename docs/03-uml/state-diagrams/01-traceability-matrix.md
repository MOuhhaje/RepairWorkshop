# Matrice de traçabilité — États-transitions (v0.11)

Source : commit `00a2c0decebef1ab45b9570bbadac998f99f8a54` ; [exigences et règles](https://github.com/MOuhhaje/RepairWorkshop/tree/00a2c0decebef1ab45b9570bbadac998f99f8a54/docs/02-requirements), [UML](https://github.com/MOuhhaje/RepairWorkshop/tree/00a2c0decebef1ab45b9570bbadac998f99f8a54/docs/03-uml). Les liens de tests existants sont pertinents, pas une preuve de couverture exhaustive ni d’exécution. EF-02/CA-02 transversal. Les fonctions sans cycle métier autonome restent dans les autres modèles.

## DET → CU, EF, CA, DA, DS, classes

| DET | CU | EF | CA | DA | DS | Classes |
| --- | --- | --- | --- | --- | --- | --- |
| DET-01 | CU-01,CU-02,CU-03,CU-04,CU-07 | EF-01,EF-02,EF-03,EF-06,EF-31 | CA-01,CA-02,CA-03,CA-06,CA-31 | DA-01,DA-02 | DS-01,DS-02,DS-08,DS-15 | Utilisateur,Client,AffectationTechnicien |
| DET-02 | CU-07,CU-09,CU-11,CU-12,CU-14,CU-15,CU-16,CU-17,CU-21,CU-26,CU-27,CU-29,CU-33,CU-41,CU-42 | EF-06,EF-07,EF-09,EF-11,EF-12,EF-13,EF-14,EF-15,EF-16,EF-23,EF-34,EF-35,EF-37,EF-38,EF-39,EF-44,EF-45 | CA-06,CA-07,CA-09,CA-11,CA-12,CA-13,CA-14,CA-15,CA-16,CA-23,CA-34,CA-35,CA-37,CA-38,CA-39,CA-44,CA-45 | DA-02,DA-03,DA-04,DA-05,DA-06,DA-07,DA-08,DA-09,DA-10 | DS-02,DS-03,DS-04,DS-05,DS-06,DS-07,DS-08,DS-09,DS-11,DS-12,DS-13,DS-14 | DossierReparation,AffectationTechnicien,HistoriqueStatut,Annulation,Abandon,Restitution,Diagnostic,VersionDevis,Intervention,SituationFinanciere |
| DET-03 | CU-10,CU-11,CU-12,CU-13,CU-42 | EF-09,EF-15,EF-32,EF-36,EF-37,EF-45 | CA-09,CA-15,CA-32,CA-36,CA-37,CA-45 | DA-03,DA-10 | DS-03,DS-09,DS-12 | Diagnostic,AccordDiagnostic,TarifDiagnostic,DossierReparation,AffectationTechnicien |
| DET-04 | CU-13,CU-14,CU-15,CU-16,CU-17,CU-18,CU-19,CU-21,CU-22 | EF-10,EF-11,EF-12,EF-13,EF-15,EF-38,EF-39,EF-41,EF-42 | CA-10,CA-11,CA-12,CA-13,CA-15,CA-38,CA-39,CA-41,CA-42 | DA-04,DA-05,DA-06 | DS-04,DS-05,DS-06,DS-07 | Devis,VersionDevis,DecisionDevis,LigneDevis,ParametresAtelier,ReservationStock |
| DET-05 | CU-09,CU-17,CU-24,CU-26,CU-27,CU-42 | EF-07,EF-13,EF-14,EF-15,EF-16,EF-18,EF-45,EF-46 | CA-07,CA-13,CA-14,CA-15,CA-16,CA-18,CA-45,CA-46 | DA-05,DA-06,DA-07,DA-10 | DS-06,DS-07,DS-08,DS-12 | Intervention,AffectationTechnicien,VersionDevis,TestTechnique,DossierReparation,MouvementStock |
| DET-06 | CU-15,CU-17,CU-20,CU-21,CU-22,CU-24,CU-26,CU-33,CU-41,CU-42 | EF-12,EF-13,EF-18,EF-19,EF-38,EF-39,EF-40,EF-46 | CA-12,CA-13,CA-18,CA-19,CA-38,CA-39,CA-40,CA-46 | DA-04,DA-05,DA-06,DA-07,DA-10 | DS-05,DS-06,DS-07,DS-08,DS-12,DS-13,DS-14 | ReservationStock,EvenementReservation,Piece,MouvementStock,VersionDevis,Intervention |
| DET-07 | CU-28,CU-29,CU-30,CU-31,CU-32,CU-33,CU-36,CU-42 | EF-21,EF-22,EF-23,EF-25,EF-33,EF-34,EF-35,EF-43,EF-45 | CA-21,CA-22,CA-23,CA-25,CA-33,CA-34,CA-35,CA-43,CA-45 | DA-08,DA-09,DA-10 | DS-09,DS-10,DS-11,DS-12,DS-14,DS-15 | SituationFinanciere,FraisReel,Diagnostic,VersionDevis,Paiement,CorrectionPaiement,Restitution,DossierReparation |
| DET-08 | CU-30,CU-31,CU-32,CU-35 | EF-21,EF-22,EF-28,EF-43 | CA-21,CA-22,CA-28,CA-43 | DA-08,DA-09 | DS-10,DS-11 | Paiement,CorrectionPaiement,SituationFinanciere,DossierReparation |

## DET → décisions, règles et tests

| DET | D | RG | Tests existants |
| --- | --- | --- | --- |
| DET-01 | D02,D05,D12,D20,D23,D25,D33 | RG01, RG02, RG03, RG43, RG44, RG57, RG58, RG65, RG74 | T10, T21, T22, T46, T47, T60, T85 |
| DET-02 | D01,D03,D07,D09,D10,D17,D19,D21,D24,D25,D26,D27,D28,D29,D31,D32,D33,D34,D35,D36,D37 | RG07, RG08, RG09, RG10, RG11, RG12, RG13, RG14, RG17, RG18, RG19, RG23, RG32, RG34, RG35, RG36, RG37, RG38, RG39, RG40, RG42, RG46, RG48, RG49, RG50, RG51, RG54, RG62, RG63, RG64, RG65, RG66, RG67, RG68, RG69, RG72, RG73, RG74, RG75, RG76, RG77, RG78 | T01, T05, T07, T08, T11, T20, T23, T24, T26, T27, T28, T29, T31, T34, T36, T37, T44, T49, T50, T52, T57, T58, T59, T60, T61, T62, T63, T65, T68, T69, T70, T72, T73, T74, T75, T76, T77, T78, T79, T80, T82, T83, T85 |
| DET-03 | D07,D15,D24,D26,D32,D33 | RG09, RG10, RG13, RG35, RG39, RG49, RG66, RG73, RG74 | T23, T33, T34, T59, T61, T70, T72, T74, T85 |
| DET-04 | D03,D09,D15,D19,D21,D22,D27,D28,D34,D35,D38 | RG10, RG14, RG15, RG16, RG17, RG18, RG19, RG42, RG50, RG51, RG54, RG55, RG56, RG67, RG68, RG75 | T07, T12, T26, T44, T45, T47, T49, T50, T56, T62, T77, T79 |
| DET-05 | D03,D09,D10,D24,D28,D30,D33,D35,D37 | RG09, RG11, RG12, RG18, RG22, RG23, RG35, RG36, RG37, RG51, RG63, RG64, RG70, RG74, RG76, RG78 | T01, T08, T13, T26, T31, T57, T58, T59, T66, T69, T75, T78, T79, T82, T85 |
| DET-06 | D04,D11,D19,D24,D28,D30,D31,D35,D38 | RG21, RG22, RG23, RG42, RG50, RG51, RG52, RG53, RG68, RG70, RG71 | T02, T13, T27, T29, T41, T42, T43, T49, T50, T51, T53, T57, T66, T67 |
| DET-07 | D06,D07,D08,D13,D15,D16,D17,D18,D22,D27,D29,D32,D36,D37,D38 | RG13, RG27, RG28, RG29, RG30, RG31, RG32, RG33, RG38, RG40, RG45, RG46, RG47, RG48, RG59, RG60, RG61, RG67, RG69, RG77 | T03, T04, T19, T20, T24, T25, T30, T35, T36, T38, T39, T40, T54, T62, T63, T64, T65, T73, T80, T81, T82 |
| DET-08 | D06,D13,D18,D22,D29,D36 | RG13, RG27, RG28, RG29, RG30, RG31, RG33, RG45, RG60, RG61, RG69, RG77 | T03, T04, T19, T30, T38, T39, T40, T54, T64, T65, T80 |

## Décisions → DET (38 décisions conservées)

| D | DET ou contexte |
| --- | --- |
| D01 | DET-02 |
| D02 | DET-01 |
| D03 | DET-02, DET-04, DET-05 |
| D04 | DET-06 |
| D05 | DET-01 |
| D06 | DET-07, DET-08 |
| D07 | DET-02, DET-03, DET-07 |
| D08 | DET-07 |
| D09 | DET-02, DET-04, DET-05 |
| D10 | DET-02, DET-05 |
| D11 | DET-06 |
| D12 | DET-01 |
| D13 | DET-07, DET-08 |
| D14 | Transversal : API Laravel imposée ; architecture O10. |
| D15 | DET-03, DET-04, DET-07 |
| D16 | DET-07 |
| D17 | DET-02, DET-07 |
| D18 | DET-07, DET-08 |
| D19 | DET-02, DET-04, DET-06 |
| D20 | DET-01 |
| D21 | DET-02, DET-04 |
| D22 | DET-04, DET-07, DET-08 |
| D23 | DET-01 |
| D24 | DET-02, DET-03, DET-05, DET-06 |
| D25 | DET-01, DET-02 |
| D26 | DET-02, DET-03 |
| D27 | DET-02, DET-04, DET-07 |
| D28 | DET-02, DET-04, DET-05, DET-06 |
| D29 | DET-02, DET-07, DET-08 |
| D30 | DET-05, DET-06 |
| D31 | DET-02, DET-06 |
| D32 | DET-02, DET-03, DET-07 |
| D33 | DET-01, DET-02, DET-03, DET-05 |
| D34 | DET-02, DET-04 |
| D35 | DET-02, DET-04, DET-05, DET-06 |
| D36 | DET-02, DET-07, DET-08 |
| D37 | DET-02, DET-05, DET-07 |
| D38 | DET-04, DET-06, DET-07 |

## CU → DET (42 identifiants)

| CU | DET associés |
| --- | --- |
| CU-01 | DET-01 |
| CU-02 | DET-01 |
| CU-03 | DET-01 |
| CU-04 | DET-01 |
| CU-05 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-06 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-07 | DET-01, DET-02 |
| CU-08 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-09 | DET-02, DET-05 |
| CU-10 | DET-03 |
| CU-11 | DET-02, DET-03 |
| CU-12 | DET-02, DET-03 |
| CU-13 | DET-03, DET-04 |
| CU-14 | DET-02, DET-04 |
| CU-15 | DET-02, DET-04, DET-06 |
| CU-16 | DET-02, DET-04 |
| CU-17 | DET-02, DET-04, DET-05, DET-06 |
| CU-18 | DET-04 |
| CU-19 | DET-04 |
| CU-20 | DET-06 |
| CU-21 | DET-02, DET-04, DET-06 |
| CU-22 | DET-04, DET-06 |
| CU-23 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-24 | DET-05, DET-06 |
| CU-25 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-26 | DET-02, DET-05, DET-06 |
| CU-27 | DET-02, DET-05 |
| CU-28 | DET-07 |
| CU-29 | DET-02, DET-07 |
| CU-30 | DET-07, DET-08 |
| CU-31 | DET-07, DET-08 |
| CU-32 | DET-07, DET-08 |
| CU-33 | DET-02, DET-06, DET-07 |
| CU-34 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-35 | DET-08 |
| CU-36 | DET-07 |
| CU-37 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-38 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-39 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-40 | Autres modèles / spécifications ; pas de cycle autonome détaillé. |
| CU-41 | DET-02, DET-06 |
| CU-42 | DET-02, DET-03, DET-05, DET-06, DET-07 |

## Scénarios de validation complémentaires proposés (non intégrés au plan officiel)

| ID provisoire | Scénario | Attendu | DET |
| --- | --- | --- | --- |
| VT-01 | Acceptation puis expiration de l’échéance | ACCEPTE reste acquis ; version remplacée conserve DecisionDevis | DET-04 |
| VT-02 | Sortie puis libération du restant | SOLDEE_MIXTE ; retour ne rouvre pas réserve | DET-06 |
| VT-03 | Planification et sortie, annulation réception avant démarrage | NON_REALISE, intervention arrêtée ; pièces sorties historiques | DET-02,05,06 |
| VT-04 | Diagnostic commencé mais non réalisé, annulation | Aucun tarif de diagnostic réalisé ; résultat selon début de réparation | DET-02,03,07 |
| VT-05 | Remboursement après clôture, nouveau règlement si dette maintenue | CLOTURE inchangé ; dette réglée par nouvelle instance Paiement | DET-02,07,08 |
| VT-06 | Refus de révision après travaux | Travaux bloqués ; plafond conservé ; pas de résultat INTERROMPU sans annulation autorisée | DET-02,04,05 |
| VT-07 | Technicien désactivé après planification | Affectation inchangée, pas de début ; reprise uniquement avec même technicien actif | DET-01,02,05 |
| VT-08 | Compte client désactivé puis réactivé, selon politique autorisée | Vérification historique conservée ; accès métier dépend des gardes | DET-01 |

## D39–D45 — traçabilité complémentaire

| Décision | RG | DET | CU | EF | Tests |
|---|---|---|---|---|---|
| D39 | RG80 | DET-01 | CU-03, CU-04 | EF-02, EF-03, EF-31 | T86 |
| D40 | RG81 | DET-02, DET-03, DET-04 | CU-12, CU-16, CU-29, CU-33, CU-42 | EF-15, EF-34, EF-35, EF-39, EF-45 | T87, T88 |
| D41 | RG82 | DET-04 | CU-14–19, CU-22 | EF-11, EF-12, EF-13, EF-39, EF-41, EF-42 | T89–91 |
| D42 | RG83 | DET-02, DET-05 | CU-26, CU-27 | EF-14, EF-15, EF-16 | T92 |
| D43 | RG84 | DET-07, DET-08 | CU-29, CU-30, CU-32, CU-33 | EF-21, EF-23, EF-34, EF-35, EF-43 | T93–96 |
| D44 | RG85, RG86 | DET-02, DET-05, DET-06 | CU-21, CU-22, CU-24, CU-26, CU-27 | EF-14, EF-16, EF-18, EF-19, EF-23, EF-38, EF-39 | T97–99 |
| D45 | RG87 | DET-01–08 | CU-19, CU-24, CU-29 | EF-34, EF-40, EF-42 | T100 |

T86–100 officiels, non exécutés. Référentiel courant [v0.11](../../02-requirements/00-decisions-regles-metier.md) ; liens historiques v0.10 conservés.
