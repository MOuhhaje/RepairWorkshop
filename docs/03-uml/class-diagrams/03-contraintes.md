# Contraintes d’intégrité — v0.11

Notation textuelle normative pour la proposition (pas du code OCL compilé). Les règles sources sont celles de v0.7 ; les conventions non fixées sont marquées.

## CI-01 — Identité

**Références :** RG01–05, RG43–44, RG57–58, RG65.

Email de compte unique, un rôle, compte actif ; Client lié à au plus un compte CLIENT, jamais à un compte interne ; une inscription crée une nouvelle fiche, aucun rattachement historique. Les anciennes fiches non liées restent consultables selon droits mais ne permettent pas de nouveau dossier. Compte vérifié avant accès métier et avant création de dossier. Aucun effacement historique.

## CI-02 — Appareil / dossier

**Références :** RG06–09, RG36, RG65.

Chaque appareil a un propriétaire et une catégorie. Nouveau dossier : compte propriétaire actif et vérifié au moment de création ; un seul dossier non clôturé par appareil (annulé ou abandonné non restitué compris, interprétation proposée de dossier actif). Contrôle concurrent atomique. Au plus une affectation par dossier pendant tout le cycle, technicien actif ; auteur gérant/réceptionniste. Aucun changement après affectation ; indisponibilité bloque opérations techniques sans substitution (D33/RG74). La désactivation ultérieure ne détruit pas les preuves historiques.

## CI-03 — Transitions et journal

**Références :** RG13, RG34–36, RG46, RG63–64.

Trace initiale à la réception, avant facultatif ; transitions suivantes autorisées et tracées (date, initiateur, origine, motif si nécessaire). Clôture bloque les modifications directes hors correction financière distincte. Avancement, résultat technique, état financier et restitution séparés. Annulation conservée indépendamment du statut CLOTURE. Pas de reprise directe d’un dossier annulé.

## CI-04 — Tarif et accord

**Références :** RG10, RG39, RG49, RG66.

Tarif configurable par catégorie, montant positif selon CU-10. Accord signé numériquement exclusivement par propriétaire vérifié ; horodatage serveur et montant accepté figés. Un seul diagnostic logique, investigations complémentaires tracées sans nouvelle facturation ni écrasement historique (D32/RG73). Diagnostic lié à accord du même dossier ; début après accord, technicien affecté ; montant facturable seulement après réalisation. Modification tarif courant sans effet rétroactif. Format de preuve à préciser.

## CI-05 — Devis / calcul

**Références :** RG14–16, RG19, RG39, RG55–56.

Un devis logique au plus par dossier (D34/RG75) ; numéros de version uniques et ordonnés par devis ; une version en vigueur ; lignes positives en quantité entière, prix non négatifs, remise non négative, total non négatif. Diagnostic historique inclus exactement une fois. Remise gérant uniquement, avec lien auteur si remise > 0. Pas de TVA automatique. Ligne PIECE exige une référence pièce ; autres lignes n’en exigent pas. Prix historiques indépendants du catalogue.

## CI-06 — Décision / version

**Références :** RG11, RG17–19, RG54–55, RG67.

Soumission seulement après diagnostic réalisé ; expiration fixée à la soumission (durée configurable 15 jours par défaut). Seule version soumise, en vigueur et non expirée peut recevoir décision propriétaire. Une décision terminale par version ; accepté immuable, même si remplacé. Le statut REMPLACE ne supprime pas DecisionDevis.ACCEPTE. Acceptation enregistrée dans le délai reste valide pour les travaux convenus. Révision suspend travaux concernés, conserve autorisations historiques et libère non-sorti au remplacement. Aucun nouveau travail sans nouvel accord ; dossier payé pas modifié directement.

## CI-07 — Demande et réservation

**Références :** RG20–22, RG37, RG42, RG50–51, RG68.

Référence pièce unique. Demande technique seule n’a aucun effet stock. Réservation liée à version acceptée en vigueur et à même dossier ; calculer besoins restants autorisés, déduire sorties historiques pertinentes et réservations existantes ; création de toutes les nouvelles lignes nécessaires dans une transaction, aucune si insuffisance ; accord conservé, attente pièces. Pas de double réservation concurrente. Libération seulement du restant non sorti devenu inutile (remplacement, annulation, abandon validé, clôture). Journal immuable ; physique et CUMP inchangés.

## CI-08 — Mouvements / CUMP

**Références :** RG21–24, RG26, RG42, RG52–53, RG70–71.

Tout mouvement a référence, responsable autorisé, date et quantité entière positive. Sortie pour travaux exige réserve, dossier, intervention et accord compatibles ; quantité ≤ restant réservé et physique ; stock physique et réservé diminuent ensemble, coût historique figé. Retour réel utilisable et perte après sortie exigent mouvement origine SORTIE, même pièce ; cumul retours+pertes ≤ sortie. Retour augmente physique au coût historique sans recréer réserve ; perte après sortie ne change pas physique. Perte en stock et ajustements négatifs ne violent pas réservé ≤ physique. Aucun effacement de mouvement, pas de double décrément ; CUMP recalculé sur entrée valorisée et retour selon convention. Précision interne, arrondi et coût ajustement à fixer selon D38.

## CI-09 — Intervention / tests

**Références :** RG09–13, RG23, RG34–37, RG46, RG63.

Une intervention référence le dossier, l’affectation et la version qui autorise ses travaux ; références cohérentes. Planification avant sortie possible, début effectif seulement après diagnostic, accord valide, technicien actif affecté et pièces requises selon étape ; pas de reprise annulé. Nouveau besoin hors accord suspend les travaux concernés ; nouveau cycle après accord. Succès exige les tests nécessaires validés ; critères par catégorie à confirmer. Toutes interventions du dossier utilisent l'unique affectation ; planification et sortie ne constituent pas démarrage. Nouvelle intervention si nouvelle autorisation nécessaire, sans double sortie (D35/RG76). Premier début effectif historique ne disparaît pas à la suspension. Le diagnostic n’est pas le démarrage de réparation (convention v0.7).

## CI-10 — Frais et plafond

**Références :** RG15, RG30, RG39–41, RG47–48, RG53, RG55–56, RG67, RG70–71.

FraisReel hors diagnostic : montant réel justifié, autorisé par version acceptée au moment de la dépense, même dossier. Si pièce, référence sortie et quantité imputée vérifiées ; retours exclus, pertes non automatiquement facturables, pas de double imputation. Dernier devis effectivement accepté (même remplacé) plafonne diagnostic + frais réels admissibles. Dépassement bloque finalisation, ne pas appliquer min() silencieusement. Sans devis jamais accepté seul diagnostic réalisé et accepté dû. Succès = total de la version acceptée applicable ; annulation/refus/échec selon issue et frais. Avant diagnostic sans frais dus : zéro. Finalisation fige montant et référence de calcul ; une issue connue est exigée. Catégories, barèmes, format/portée de remise, précision CUMP et arrondi non fixés selon D38/RG79 ; aucune règle tarifaire nouvelle.

## CI-11 — Paiement

**Références :** RG27–31, RG45, RG56, RG59.

Aucune situation financière avant finalisation réussie ; création atomique unique par dossier au montant finalisé positif ou nul, date présente (D36/RG77). Absence distincte de zéro ; aucune restitution ni paiement avant création. Paiement exclusivement espèces sur place par gérant/réceptionniste ; dette exigible positive, montant net encaissé exactement égal au solde, aucun acompte, partiel, doublon, transaction zéro. Au plus un paiement valide à un instant ; plusieurs paiements historiques possibles après correction. Contrôle atomique concurrent.

## CI-12 — Correction / dette

**Références :** RG13, RG31, RG33, RG60–61, RG69.

Une correction au plus par paiement, gérant seul, motif obligatoire ; montant intégral égal à l’original. ANNULATION_ERREUR seulement si argent jamais reçu, dette maintenue, aucun remboursement physique. REMBOURSEMENT exige remise effective d’espèces, dette maintenue ou abandon intégral motivé. Original et correction immuables. Encaissement fictif exclu du net, remboursement réel soustrait une fois. Nouvel encaissement seulement si dette exigible. Ne modifie ni résultat ni restitution/clôture.

## CI-13 — Annulation

**Références :** RG13, RG35–36, RG48, RG51, RG63–64.

Avant succès et clôture, avant premier début effectif gérant/réceptionniste ; après début gérant seul. Contrôle atomique avec démarrage. Arrêt travaux, trace motif/date/auteur/rôle/issue, libération réserves restantes. Prépare finalisation ; ne marque ni restitué ni clôturé. Une annulation définitive par dossier, pas de reprise ; NON_REALISE si jamais commencé sans résultat établi ; INTERROMPU si commencé sans conclusion ; ECHEC établi préservé (D37/RG78).

## CI-14 — Abandon

**Références :** RG38, RG48, RG51, RG62, RG72.

Signalement par gérant/réceptionniste ; décision officielle et motif par gérant seul. Libération des réservations inutiles selon décision ; dossier ouvert jusqu’à procédure de fin autorisée. Pas de vente, destruction, suppression ou clôture automatique. Restitution par gérant/réceptionniste. Délai et procédure exceptionnelle à définir.

## CI-15 — Restitution

**Références :** RG12–13, RG32, RG35–38, RG46, RG48, RG51, RG59, RG69.

Issue connue (INTERROMPU admissible), situation financière existante et montant finalisé, solde exigible nul, tests validés si succès, état admissible ; acteur gérant/réceptionniste. Restitution physique une seule fois, trace auteur/date, issue et solde au moment de la remise ; libérer réserves inutiles, clôturer normalement. Correction ultérieure peut restaurer dette mais ne rend pas restitution historique invalide et ne rouvre pas dossier.

## CI-16 — Lectures et confidentialité

**Références :** RG02, RG04, RG58, RG56, EF-24–30, CT-08–09, CT-18.

Autorisations par rôle, ressource et phase, côté serveur. Client uniquement ses dossiers liés ; technicien dossiers affectés ; stock informations nécessaires, pas finance privée ; gérant KPI globaux. Consultation, filtres URL, documents, export, statistiques = projections ; aucune liste filtrée persistée dans Redux, aucun reçu sans encaissement réel correspondant ; historique de corrections visible selon droits. Les champs de lecture détaillés et périodes KPI restent ouverts.


## Formules de référence

```text
version.total = version.montantDiagnostic + somme(ligne.quantite * ligne.prixUnitaire) - version.remise
reservation.restant = quantiteInitiale - somme(sorties liées) - somme(libérations)
stockReserve = somme(reservation.restant par pièce)
stockDisponible = stockPhysique - stockReserve
0 <= stockReserve <= stockPhysique
consommePresume(sortie) = sortie.quantite - somme(retours liés) - somme(pertes après sortie liées)
0 <= consommePresume <= sortie.quantite
CUMP_entree = (physiqueAvant * CUMP_avant + quantitéEntrée * coûtEntrée) / (physiqueAvant + quantitéEntrée)
```

`dernierAccepte` : rechercher les décisions ACCEPTÉES historiques dans le devis, pas simplement le statut courant. Le plafond est le total de la dernière version effectivement acceptée. Pour une issue non réussie avec devis accepté, `diagnostic réalisé dû + somme(frais réels admissibles)` doit être inférieur ou égal à ce plafond ; sinon bloquer. Les dépenses d'une version refusée ne sont pas automatiquement autorisées. Le diagnostic n'est jamais ajouté deux fois.

```text
encaisseNet = somme(paiements non annulés pour erreur fictive) - somme(remboursements effectifs)
detteAbandonnee = somme(montants explicitement abandonnés lors des remboursements)
soldeExigible = montantFinal - encaisseNet - detteAbandonnee
```

Formules pour situation finalisée, tous les montants non négatifs, `encaisseNet + detteAbandonnee <= montantFinal`. Le montant abandonné est l'intégralité de la dette redevenue exigible, dans le modèle de règlement unique sans partiel. Un paiement original de 850 annulé comme fictif : net 0, solde 850 ; 850 réellement reçu puis remboursé avec maintien : net 0, solde 850 ; abandon intégral motivé : net 0, dette abandonnée 850, solde 0. Après remplacement du paiement, seul le nouveau reste valide. Pas de solde calculé avant finalisation. Les KPI agrègent net et solde dérivés, pas un montant original brut.

## État financier dérivé (proposition)

NON_FINALISE en projection si SituationFinanciere absente (D36) ; NON_FACTURABLE si montantFinal = 0 ; DETTE_ABANDONNEE si dette abandonnée intégralement et solde 0 ; REGLE si solde 0 par encaissement valide ; A_REGLER si solde > 0. Les codes et transitions restent à valider en phase états-transitions.

## Contraintes transactionnelles

La multiplicité `0..*` ne suffit pas à imposer « au plus un actif/valide » ; appliquer une règle transactionnelle (choix de contraintes, verrouillage et isolation reporté à O10). Réservation complète, sortie/réserve, retours/pertes, acceptation concurrente, annulation/démarrage, finalisation/encaissement, correction et restitution doivent être recontrôlés au moment de l'écriture. Les événements physiques ne sont pas annulés par un rollback informatique : en cas d'incertitude, vérifier l'état enregistré et rapprocher les faits réels avant réessai ; procédure technique à définir.

## Traçabilité complémentaire D32–D38

| Décision | Contraintes | Règles |
|---|---|---|
| D32 | CI-04, CI-10 | RG73 |
| D33 | CI-02, CI-09, CI-16 | RG74 |
| D34 | CI-05, CI-06 | RG75 |
| D35 | CI-07–09 | RG76 |
| D36 | CI-10–12, CI-15 | RG77 |
| D37 | CI-03, CI-10, CI-13, CI-15 | RG78 |
| D38 | CI-05, CI-08, CI-10 | RG79 |


## Compléments normatifs D39–D45

| CI | RG | Contrainte |
|---|---|---|
| CI-01/16 | RG80 | Gérant seul pour activation/désactivation ; inactif ne vérifie pas ; historique préservé. |
| CI-03/04/06/07 | RG81 | Fin sans travaux explicite avant premier début, acteur autorisé, garde terminale, réserves inutiles libérées ; après début CU-42. |
| CI-05/06 | RG82 | Contenu soumis figé ; remplacement atomique dès création effective ; décision strictement avant échéance. |
| CI-09 | RG83, RG86 | Intervention terminée/arrêtée non rouverte ; tous tests requis validés ; même technicien. |
| CI-10/11/15 | RG84 | Rectification avant tout paiement historique et restitution/clôture uniquement ; gérant, preuve distincte, même situation ; concurrence. |
| CI-07/08/09 | RG85 | Réserve valide avant sortie ou travaux si nécessaire, durée configurable ; renouvellement/relance ouverts ; réserve complète. |
| CI-05/08/10 | RG87 | D38/D45 : aucun détail tarifaire ni technique non validé imposé. |

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](../04-architecture/backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.
