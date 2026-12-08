# Intégrité métier, projections et transactions — v0.14

Source : DCL-COMPLET, AS-01–64, CI-01–16, DET-01–08, D01–45, RG01–87 du commit add303705e59da2583aba139d013879d2077055e. Les compléments v0.11 prévalent sur les anciens libellés du dossier CI. Le MPD décrit des candidats, pas des DDL compilés.

## Unicités conditionnelles

MySQL ne supporte pas `CREATE UNIQUE INDEX ... WHERE`. Une colonne générée VIRTUAL nullable avec UNIQUE peut fournir une clé de garde. Les expressions suivantes sont indicatives ; le nom de colonne, la collation et la compatibilité réelle sont à vérifier sur MySQL 8.4.

```sql
-- Extraits de définition de colonnes, PAS un script de migration.
appareil_actif_id BIGINT UNSIGNED GENERATED ALWAYS AS
  (CASE WHEN avancement <> 'CLOTURE' THEN appareil_id ELSE NULL END) VIRTUAL,
UNIQUE (appareil_actif_id)

-- versions_devis
 devis_en_vigueur_id BIGINT UNSIGNED GENERATED ALWAYS AS
  (CASE WHEN remplacee_le IS NULL THEN devis_id ELSE NULL END) VIRTUAL,
UNIQUE (devis_en_vigueur_id)

-- paiements
 situation_valide_id BIGINT UNSIGNED GENERATED ALWAYS AS
  (CASE WHEN invalide_le IS NULL THEN situation_id ELSE NULL END) VIRTUAL,
UNIQUE (situation_valide_id)
```

- RG08 : CLOTURE seul libère la clé ; ANNULE/non restitué et abandon confirmé restent actifs tant que non clôturés, suivant CI-02.
- RG19/75/82 : UNIQUE garantit au plus une version courante ; créer le devis et sa première version ensemble. Au remplacement, verrouiller le devis, marquer l'ancienne remplacée puis créer la nouvelle et effectuer les changements connexes dans la même transaction. Si erreur, rollback. Aucune restauration directe. Les index sont immédiats, pas différables. La version la plus récente acceptée est recherchée dans l'historique des décisions, non par la clé courante.
- RG31/69/84 : `invalide_le` est une projection matérialisée de l'existence de CorrectionPaiement ; seul le workflow de correction peut la renseigner, dans la même transaction que la correction. L'original montant/date/auteur/reçu n'est pas modifié. Aucun effacement ni retour à NULL. Une nouvelle collecte n'est possible que si la dette reste exigible. Vérifier cohérence `invalide_le = corrige_le`, unique correction et absence de divergence ; une colonne générée ne peut pas consulter la table de corrections. Table de garde alternative non retenue (BD-06). Aucun paiement n'est autorisé avant situation créée ; les paiements invalidés comptent toujours dans l'historique D43.

## Attributs dérivés

| Projection | Source / formule | Persistance candidate |
|---|---|---|
| premierDebutTravaux | MIN(interventions.debut_le), NULL si aucun | Calcul ; aucun début inféré de planification ou sortie |
| cloture / restitue | avancement CLOTURE / existence restitution | Calcul et contrôle cohérence à la clôture |
| total / sousTotal devis | montant_diagnostic + SUM(qté × prix) - remise ; ligne qté × prix | Calcul à partir de contenu figé dès soumission ; validation total >= 0 et limites de précision |
| etat VersionDevis | remplacée d'abord, sinon décision acceptée/refusée, sinon soumise et échéance, sinon brouillon | Calcul avec instant serveur ; acceptée jamais expirée rétroactivement |
| quantité sortie | SUM(mouvements type SORTIE de la réserve) | Calcul, sans soustraire retour de l'historique des sorties |
| quantité libérée | SUM(événements LIBERATION) | Calcul |
| restant | initiale - sortie - libérée | Calcul >= 0 |
| stock réservé | SUM(restant par pièce) | Compteur matérialisé sur pieces pour verrou et garde ; journal = référence de rapprochement |
| stock disponible | physique - réservé | Colonne générée, non éditable |
| variation physique | ENTREE/RETOUR/AJUSTEMENT_PLUS : +q ; SORTIE/PERTE_EN_STOCK/AJUSTEMENT_MOINS : -q ; PERTE_APRES_SORTIE : 0 | Calcul |
| consommé présumé | sortie - SUM(retours) - SUM(pertes après sortie) | Calcul, pas de classe/événement consommation (D30) |
| valide paiement | absence de correction historique | Projection `invalide_le` synchronisée (BD-06) |
| net encaissé | somme paiements hors ANNULATION_ERREUR - remboursements réels | Calcul exact |
| dette abandonnée | somme abandons intégraux motivés lors de remboursements | Calcul exact |
| solde exigible | montant final courant - net - dette abandonnée | Calcul uniquement si situation existe |
| état financier | absence = NON_FINALISE ; zéro = NON_FACTURABLE ; abandon intégral = DETTE_ABANDONNEE ; solde nul via paiement = REGLE ; positif = A_REGLER | Projection, pas colonne redondante |

Le stock réservé matérialisé inclut le restant des réservations non encore libérées : une réserve expirée est inutilisable mais n'est pas implicitement libérée par l'horloge. Le moment et les modalités de libération/renouvellement sont à valider en 4.8. Tant que le restant n'est pas régularisé, la disponibilité ne doit pas être surévaluée. Le compteur ne constitue pas une deuxième source de vérité indépendante. Le stock physique est matérialisé et réconciliable au journal depuis initialisation documentée (entrée initiale, pas de stock créé silencieusement).

## CI et tests de référence

| CI | Contrôle local SQL candidat | Règles à appliquer en workflow Laravel | Tests existants |
|---|---|---|---|
| CI-01/16 | unique email ; client.utilisateur_id nullable unique ; role contrôlé | Inscription fraîche sans relier anciennes fiches, rôle CLIENT, propriétaire vérifié/actif, gérant seul activation ; événements d'activité compte dans journal générique à concevoir 4.7 ; accès lecture par ressource | T60,T61,T86 |
| CI-02 | FK appareil/client/catégorie ; garde active unique ; affectation dossier UNIQUE | D33 technicien unique sans changement, actif ; auteur et propriétaire ; aucune modification qui change propriétaire historique ; politique de transfert ouverte, MVP ne l'autorise pas implicitement | T11,T60,T75,T76,T85 |
| CI-03 | valeurs état/résultat ; journal dossier FK | Journal initial et changements dans transaction ; D40 fin explicite avant début, marqueur et motif/auteur journal, blocage incompatibles ; clôture et restitution cohérentes | T82,T83,T87,T88 |
| CI-04 | tarif courant catégorie UNIQUE ; montant positif ; accord et diagnostic uniques ; FK composite | preuve propriétaire, tarif et heure serveur immuables ; accord avant début ; D32 observations append-only dans journal_technique, un seul tarif réalisé, technicien unique | T70,T74 |
| CI-05/06 | devis dossier UNIQUE, version (devis,numero) unique, garde courante, décision UNIQUE | montant diag une fois, lignes autorisées, total >=0, remise gérant ; contenu commercial figé dès soumission ; décision propriétaire strictement avant échéance, remplacement atomique, conserver plafond historique | T49,T62,T77,T89,T90,T91 |
| CI-07 | FK composite dossier/version ; quantités positives, référence lot/pièce unique | Verrouiller toutes références nécessaires, accord en vigueur ; besoins complets restants ; aucune réserve partielle ; libération du non-sorti ; expiration/relance D44 | T29,T49,T50,T97,T98 |
| CI-08 | FK origine même pièce, quantité >0, garde stock réserve <= physique | Vérifier type origine SORTIE, dossier/intervention, coûts, somme retours+pertes <= sortie ; retour au coût historique ; perte après sortie zéro variation, pas de réserve automatique | T13,T32,T42,T43,T51,T53,T66,T67 |
| CI-09 | FK composites intervention/affectation/version et dossier ; états autorisés | D33/D35/D42, pas de réouverture terminée/arrêtée ; même technicien ; réserve valide avant sortie/démarrage ; catalogue tests requis D44 à valider | T69,T78,T79,T85,T92,T97,T99 |
| CI-10 | frais FK et montants positifs ou nuls ; base version même dossier | frais pièce sortie compatible et quantité imputée, retour exclu, perte atelier non facturable ; autres pertes non automatiquement facturées, pas de double ; diagnostic unique ; dernier accepté plafond ; dépassement bloque, jamais min silencieux | T55,T62,T63,T71,T84 |
| CI-11 | situation dossier UNIQUE, paiement garde unique et montant >0 | création unique à finalisation même zéro, absence différente de zéro ; exact solde exigible et espèces réellement reçues | T30,T80,T81 |
| CI-12 | correction paiement UNIQUE ; type/dette contrôlés | intégral, gérant, motif ; fictif sans cash et maintien ; réel remboursement et maintien/abandon ; synchroniser projection invalidation ; dette/solde dérivés | T54,T94 |
| CI-13/14 | annulation dossier UNIQUE ; abandon acteur/date | D24 avant succès/clôture, gérant seul après début, préserver issue ; abandon décision gérant, pas de clôture automatique ; libération non-sorti inutile | T69,T82,T83,T88 |
| CI-15 | restitution dossier UNIQUE, solde snapshot zéro | situation finalisée et issue connue ; tests requis si succès ; garder restitution historique malgré correction ultérieure | T80,T81,T95,T99 |
| D43 | rectification FK situation/auteur ; montants >=0 | verrou commun dossier/situation et gardes absence de TOUT paiement historique + absence restitution/clôture ; motif preuve et base recalcul ; chaîner ancien/nouveau et historique des bases, même situation ; paiement recontrôle montant courant | T93,T94,T95,T96 |

Chaque FK vers utilisateur garantit existence, pas rôle ni activité au moment historique. Vérifier autorisations lors de l'écriture et préserver les preuves ; changement de rôle et d'e-mail, protection dernier gérant, conservation et audit technique restent ouverts. Ne pas ajouter de suppression logique universelle qui masquerait des preuves financières. Politique de suppression des fiches sans dépendance à préciser ; toutes FK interdisent suppression parent référencé. Si soft delete est choisi plus tard, projections et unicités doivent rester cohérentes.

## Frontières transactionnelles (principes, pas implémentation)

- Création dossier + journal initial ; affectation unique ; diagnostic accord et constats ; devis et première version ; remplacement avec libération/suspension ; réservation complète ; sortie/retour/perte et compteurs ; finalisation montant ; rectification ; encaissement ; correction et invalidation ; restitution et clôture. Conserver les 25 frontières logiques existantes, ne pas en créer de nouvelle à cette phase.
- Verrou parent stable puis lignes concernées ; ordre global, niveau d'isolation, gestion deadlock/timeout, idempotence, reprise et rapprochement geste physique à préciser 4.8. Vérifier à nouveau les gardes dans la transaction. Pas de transaction ouverte pendant accord/encaissement/remise humaine ; aucun geste physique répété aveuglément.
- Contraintes UNIQUE et FK sont dernières barrières concurrentes ; les gardes métier et CHECK locaux sont complémentaires. Un CHECK ne lit pas d'autres tables et NOW() n'est pas utilisable pour vérifier une échéance évolutive. Ne pas définir de CHECK sur AUTO_INCREMENT ; paramètres id fixe. Les gardes de forme avec FK sont volontairement classées en service tant que la compatibilité actions référentielles n'est pas testée. Utiliser SQL mode strict, vérifier pas d'arrondi silencieux, dépassement, NULL ou INSERT IGNORE masquant erreur.

## CUMP et argent (D38)

Le CUMP entrant = (stock physique avant × CUMP avant + quantité entrée × coût entrée)/(physique avant + quantité entrée). Retour au coût historique de sortie ; réservations sans effet coût/physique ; pertes après sortie sans second décrément. DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester. CUMP zéro si physique nul ; ajustement positif coût justifié, négatif courant. Frais nets et plafond D27 ; remise fixe hors diagnostic. Preuves et format base_calcul 4.7.


## Journal technique générique — BD-03 / D32

La table journal_technique remplace la table dédiée aux investigations. Elle ne remplace ni HistoriqueStatut ni les journaux métier de stock et finance. Les 30 classes, 64 AS et 17 énumérations restent inchangées. Les neuf colonnes du journal sont une structure candidate, pas une nouvelle classe métier.

Pour D32 : type_entite=DIAGNOSTIC, entite_id=diagnostics.id, type_evenement=INVESTIGATION_DIAGNOSTIC, origine=MANUELLE, auteur_id et dossier_id obligatoires. Le workflow vérifie diagnostic du même dossier, affectation unique, technicien actif et autorisé, absence de fin incompatible, payload valide (constats non vides ; conclusion complémentaire facultative). Écriture append-only dans la même transaction ; auteur et instant serveur UTC. Constats initiaux et conclusion historique finalisée intacts, tarif unique. Aucun événement différé comme preuve de l'investigation.

La cible polymorphe n'a pas de FK SQL universelle : contrôler type, existence et appartenance sous verrou approprié ; interdire suppression laissant une trace orpheline. Les FK auteur/dossier RESTRICT sont réelles. Lecture filtrée selon droits. Aucun mot de passe, jeton ou secret dans le payload. Liste des événements, schéma/version payload, contrôle append-only, accès, rétention et protection de preuve à préciser 4.7–4.8 ; ne jamais purger une preuve métier requise. Le journal n'est pas une seconde source d'état.

## Dates — BD-09

DATETIME(6) UTC, horloge serveur de confiance. DATETIME ne convertit pas automatiquement les fuseaux : normaliser en UTC à l'écriture et interpréter comme UTC à la lecture ; préciser formats API, affichage et configuration de connexion en 4.5/4.7. Aucun DEFAULT/ON UPDATE implicite sur événements historiques. Les échéances sont comparées à l'instant serveur, pas à l'heure client ; décision strictement avant échéance. Pas de TIMESTAMP(6) retenu.

## Consolidation v0.15 — D38-A–F

DECIMAL(15,2) pour MAD et DECIMAL(19,6) pour CUMP/coûts unitaires historiques (D38-A). Brick Math exact, HALF_UP : six décimales au CUMP, deux par poste facturable puis somme exacte. Pas de FLOAT/DOUBLE ou arrondi implicite. Plages métier, limites quantités et compatibilité réelle à tester.
La base_calcul existante doit conserver une version de politique, sources, postes, autorisations, durée effective en minutes et taux historique lorsqu'applicable, coûts, arrondis et plafond ; rectification conserve avant/après. Les colonnes supplémentaires duree_minutes, taux_horaire_snapshot et unite_tarification restent candidates ; choix entre colonnes et preuves structurées non validé. 31 tables et 256 colonnes inchangées ; aucune migration. [Politique D38](../backend-design/06-arbitrages-D38.md).

## Consolidation v0.19 — TR-01–16 / D44-A–F
[Conception transactionnelle](../transaction-design/README.md) : 25 TX préservées, READ COMMITTED/verrous explicites, clés d'intention, outbox, rapprochement et révocation par génération. 48h par défaut, lot UTC, expiration/libération et relance chaque minute. Seuls compléments API : E30/E39/E48/E49/E54/E64/E68/E69/E70/E72 avec Idempotency-Key et E94. Paramètres candidats et autres arbitrages ouverts. Aucun code/test.
