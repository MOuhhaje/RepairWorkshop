# D38 — arbitrages validés v0.15

Validation explicite du 8 décembre 2026. D38 est résolu pour les six choix ci-dessous ; D19/D22/D27/D30/D32/D36/D41/D43 restent normatifs. [Référentiel métier](../../02-requirements/00-decisions-regles-metier.md). Les détails opérationnels non décidés restent ouverts (D45).

| ID | Décision validée |
| --- | --- |
| D38-A | DECIMAL(15,2) MAD et DECIMAL(19,6) coûts |
| D38-B | Brick Math, HALF_UP, arrondi par poste MAD et CUMP à l'échelle retenue |
| D38-C | CUMP zéro si stock nul ; ajustements positifs au coût justifié et négatifs au coût courant |
| D38-D | Remise fixe MAD hors diagnostic ; pas de seconde déduction automatique des frais réels |
| D38-E | Frais nets sans marge ; main-d'œuvre en minutes au taux historique ; pertes atelier non facturables |
| D38-F | Base de calcul détaillée et versionnée ; règles D27/D43 préservées |

## A–B : représentation et calcul
Money : DECIMAL(15,2), max positif 9 999 999 999 999,99 MAD. UnitCost : DECIMAL(19,6), max 9 999 999 999 999,999999. Brick Math (BigDecimal/BigRational) exact, division rationnelle avant arrondi HALF_UP. CUMP à six décimales après chaque entrée/retour/ajustement positif ; postes facturables à deux décimales une seule fois puis somme exacte des postes arrondis. Aucun FLOAT/DOUBLE, pas de troncature ou arrondi implicite SQL. Contrôler limites et produits/agrégats ; bornes commerciales, version Brick Math et format API à préciser. Exemple 3 postes exacts 0,335 → 0,34 chacun → 1,02, pas arrondi global 1,01. Coût unitaire historique à six décimales avant multiplication.

## C : valorisation
CUMP entrant = (Q physique avant × CUMP avant + q × coût entrée)/(Q+q). Retour utilisable comme entrée au coût historique de sortie. Sortie fige le coût courant ; réservations/libérations sans effet physique/coût. Perte en stock et ajustement négatif au coût courant, moyenne inchangée si stock restant positif ; physique ne descend jamais sous réservé. Perte après sortie : pas de deuxième décrément. Ajustement positif au coût justifié. Si physique nul CUMP=0 ; historiques conservés. Retour/entrée après zéro au coût réel. Aucun retour ne recrée une réserve automatiquement. Motifs/preuves d'ajustement et traitement des anomalies restent ouverts.
Exemple 10×100 + 10×120 → 20 à 110 ; sortie 4 → 16 à 110 ; entrée 4×130 → 20 à 114 ; retour 1 au coût 110 → 21 à 113,809524. Perte après sortie 1 : physique 21, consommation de la sortie 4−1−1=2.

## D : remise
Fixe en MAD, gérant seul, 0 ≤ remise ≤ sous-total hors diagnostic. Total = diagnostic + sous-total réparation − remise. Toute modification d'une version soumise impose nouvelle version, et nouvel accord avant travaux (D41/D09). En cas d'échec, plafond du dernier devis accepté déjà net de remise ; aucune seconde déduction automatique. Ne pas falsifier coûts ni réduire silencieusement au plafond. 100+300+200−50=550 ; succès 550 ; refus avant travaux après diagnostic 100 ; frais admissibles 580 > 550 bloqués.

## E : frais réels
Diagnostic réalisé accepté une seule fois. Pièces : quantité nette consommée (sorties − retours − pertes) × coût historique de chaque sortie ; cumul imputé ≤ consommation admissible, sans doublon. Main-d'œuvre : minutes effectives justifiées × taux horaire historique autorisé / 60 ; ne pas déduire temps actif de la durée calendaire. Externes et autres : coût réel, preuve et autorisation historique. Aucune marge supplémentaire, pertes atelier non facturables, pièces retournées exclues. Perte non atelier : pas de facturation automatique ; cas exceptionnel non tranché. Sans devis accepté, seul diagnostic réalisé accepté facturable. Plafond dernier effectivement accepté, même si révision refusée ; au-delà blocage et correction conforme, jamais min(total, plafond). 90 min à 120/h = 180 ; 2×110 + 100 diagnostic = 500 ; plafond 600, admissible sous gardes.
MPD : les champs techniques candidats duree_minutes (entier positif), taux_horaire_snapshot (DECIMAL(15,2)) et unite_tarification sur ligne commerciale (code) permettent les calculs ; leur représentation relationnelle ou preuve structurée versionnée reste à arbitrer. Le MPD conserve ses 256 colonnes actuelles, avec exigence de données explicite et annexe de conception ; ne pas déduire un taux d'un forfait sans accord. Les taux chiffrés, unités commerciales des lignes, seuils, preuve détaillée de temps et dépenses avant début (sorties planifiées) restent ouverts. Ne pas imposer un nouveau barème.

## F : finalisation et rectification
| Issue / historique | Montant / garde |
| --- | --- |
| SUCCES | Total accepté applicable, tests requis validés |
| ECHEC / INTERROMPU après début | Diagnostic + frais admissibles sous dernier plafond accepté ; dépassement bloque |
| NON_REALISE avant début | Diagnostic réalisé accepté si applicable ; autres dépenses avant début non résolues, pas d'imputation automatique |
| Aucun devis accepté | Diagnostic réalisé accepté seul, sinon zéro |
| NON_DETERMINE | Refus |
| Rectification D43 | Gérant seul avant tout paiement historique et restitution/clôture, motif/preuves, même situation et historique |

Base de calcul détaillée versionnée : politique appliquée, issue, références d'accords, postes avec sources et autorisations, quantités, temps/taux historiques, coûts, arrondis, remise, plafond et total. Rectification conserve ancienne et nouvelle base, auteur/date/motif ; aucune modification rétroactive d'un coût ni suppression de preuve. Format technique, validation du payload, protection et accès en 4.7. Situation créée uniquement à finalisation réussie (zéro inclus) ; paiement exact >0 et corrections D29 distinctes. Rapprochement gestes physiques 4.8.

## Validation
T43/T53, T45, T55/T62/T63/T71, T84/T100, T93–96 ; vecteurs complémentaires en [matrice](07-traceabilite-et-validation.md). Aucun test exécuté. Références techniques : https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html ; https://github.com/brick/math.
