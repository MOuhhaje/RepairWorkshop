# Politiques métier et matrice des permissions — v0.11

D15–D45 sont validées, dont D45 comme report et D38 complétée en v0.15 et D44 dont les modalités restent ouvertes. Les modalités détaillées ci-dessous qui dépassent le choix explicite sont des conventions de conception proposées, identifiées comme telles ; elles ne sont pas des règles légales ou fiscales vérifiées.

## Tarification et frais

- Diagnostic : tarif configurable par catégorie par le gérant, accord préalable, prix figé et facturable si réalisé, inclus une fois dans le devis.
- Succès : total du devis accepté, diagnostic inclus.
- Refus avant réparation après diagnostic : diagnostic dû. Avant diagnostic sans frais : zéro.
- Échec : diagnostic + frais effectivement engagés, justifiés, autorisés et distincts, plafonnés au dernier devis effectivement accepté (D27), même après refus de révision ; sans devis accepté seul diagnostic réalisé accepté facturable. Dépassement bloque la finalisation jusqu'à correction conforme.
- Convention proposée : pièces consommées non récupérables au coût historique, main-d'œuvre réelle au tarif convenu, frais externes préautorisés ; pas de marge supplémentaire sur frais d'échec, pas de facturation de pièces retournées. Les catégories et le calcul net sont validés par D38-E ; les taux chiffrés, preuves détaillées et cas résiduels restent ouverts.
- Remises gérant uniquement, nouvelle version dès modification d'un contenu soumis (D41), MAD deux décimales, aucun calcul TVA. Devis et reçus imprimables ; pas de garantie de conformité fiscale.

## Réservation, sortie et CUMP

Physique = unités présentes en stock. Réservé = unités engagées non sorties. Disponible = physique − réservé. Invariant : 0 ≤ réservé ≤ physique. La réservation n'affecte ni le physique ni le CUMP.

| Étape | Physique | Réservé | Disponible |
|---|---:|---:|---:|
| Initial | 10 | 0 | 10 |
| Réservation 3 | 10 | 3 | 7 |
| Sortie des 3 | 7 | 0 | 7 |
| Retour 1 non consommée | 8 | 0 | 8 |

D28 validée : réserver toutes les références requises atomiquement après acceptation ; si une manque, attendre sans réservation partielle. Les réservations sont liées à une version et un dossier ; lors du remplacement, libérer le non sorti et réserver le besoin restant après nouvel accord ; ne jamais réattribuer les quantités déjà sorties. Libérer aussi le non sorti en cas d'annulation et clôture. D30 : sortie présumée consommée ; retour et perte liés diminuent la consommation présumée. Cumul retours + pertes ≤ sortie. Retour réel réintègre le physique sans recréer automatiquement la réserve ; perte déjà sortie ne décrémente pas à nouveau le physique. Perte non automatiquement facturable. Mouvements : entrée, sortie, retour, perte, ajustement motivé ; pertes/ajustements respectent les réservations restantes.

CUMP après entrée = (valeur stock physique avant entrée + valeur entrée) / (quantité physique avant entrée + quantité entrée). Exemple : 10×100 + 10×120 = 2 200 / 20 = 110 MAD. Sortie au CUMP courant, coût figé historiquement ; retour au coût historique de sortie, traité comme entrée valorisée. D38-A–C : six décimales HALF_UP, CUMP zéro si physique nul, ajustements positifs au coût justifié et négatifs au coût courant.

## Paiement et restitution

Espèces exclusivement, en une fois, montant exact dû > 0. Gérant et réceptionniste enregistrent. Montant nul : restitution sans transaction de zéro. Avant finalisation, aucune situation financière ; créer une seule situation au montant finalisé, zéro compris (D36). En cas de succès, tests validés obligatoires ; préserver résultat établi. INTERROMPU est distinct d'ECHEC. Tout montant dû doit être réglé avant restitution selon politique du mini-projet.

Gérant seul annule une erreur d'enregistrement ou enregistre le remboursement intégral réellement remis en espèces ; original, auteur, date, motif et montant conservés. Aucun double remboursement ; annulation ne masque pas un encaissement réel. Un nouveau règlement est possible uniquement si une dette reste exigible. D29 : erreur d'encaissement fictif maintient dette ; remboursement réel intégral avec dette maintenue ou abandonnée selon motif explicite tracé. Un dossier restitué demeure clôturé ; correction financière distincte, aucun nouvel encaissement si dette nulle. Aucun appareil abandonné détruit, vendu ou supprimé automatiquement.

## Comptes et devis

Compte client autonome, rôle CLIENT unique, e-mail vérifié avant accès métier, e-mail de compte unique. Aucun rattachement à une fiche préexistante dans le MVP, même si coordonnées identiques ; une nouvelle fiche est créée selon convention proposée. D25 : tout nouveau dossier requiert un compte CLIENT actif vérifié du propriétaire ; anciennes fiches non liées restent historiques. D26 : accord numérique horodaté par client propriétaire dans espace client ; personnel communique tarif mais ne valide jamais à sa place. Gérant seul crée les comptes internes. Téléphone obligatoire et récupération mot de passe par e-mail : détails proposés.

Devis soumis : durée configurable de 15 jours par défaut, date d'échéance figée. Seule version en vigueur, soumise et non expirée acceptable. Une version acceptée avant échéance ne devient pas invalide pendant les travaux convenus (convention proposée). Modification = nouvelle version + nouvel accord ; suspendre travaux concernés. Un devis logique par dossier, numéros de versions uniques, une décision par version (D34). Anciennes versions conservées. Dossier payé : pas de modification directe.

## Annulation et abandon

D24 : annulation avant travaux par gérant/réceptionniste, après démarrage gérant seul, interdite après succès/clôture. Interprétation : démarrage = réparation effective, pas diagnostic. Arrêter travaux, tracer motif/date/auteur, libérer réservations non sorties, conserver coûts/accords et préparer montant dû ; aucune restitution implicite. D31 : réceptionniste peut signaler abandon ; gérant décide ; restitution via CU-33 par les deux rôles si conditions remplies.

## Matrice de permissions (D23–D45)

| Permission | Gérant | Réceptionniste | Technicien | Gestionnaire stock | Client |
|---|:---:|:---:|:---:|:---:|:---:|
| Gérer utilisateurs internes | ✓ | — | — | — | — |
| Activer/désactiver comptes clients et internes (D39) | ✓ | — | — | — | — |
| Gérer tarifs | ✓ | — | — | — | — |
| Gérer clients et appareils | ✓ | ✓ | — | — | — |
| Lier un compte à une ancienne fiche | — | — | — | — | — |
| Créer dossiers | ✓ | ✓ | — | — | — |
| Consulter tous dossiers | ✓ | ✓ | — | — | — |
| Consulter dossiers affectés | ✓ | ✓ | ✓ | — | — |
| Affecter technicien (une fois) | ✓ | ✓ | — | — | — |
| Accepter tarif diagnostic | — | — | — | — | ✓ |
| Communiquer tarif diagnostic | ✓ | ✓ | — | — | — |
| Constater fin explicite sans travaux (D40) | ✓ | ✓ | — | — | — |
| Annuler dossier avant travaux | ✓ | ✓ | — | — | — |
| Annuler dossier après démarrage | ✓ | — | — | — | — |
| Signaler abandon | ✓ | ✓ | — | — | — |
| Décider abandon | ✓ | — | — | — | — |
| Réaliser diagnostic | — | — | ✓ | — | — |
| Établir/soumettre devis | ✓ | ✓ | — | — | — |
| Accepter/refuser son devis | — | — | — | — | ✓ |
| Réparer | — | — | ✓ | — | — |
| Demander pièces | — | — | ✓ | — | — |
| Gérer pièces, stock et demandes | ✓ | — | — | ✓ | — |
| Enregistrer tests | — | — | ✓ | — | — |
| Finaliser montant dû | ✓ | ✓ | — | — | — |
| Rectifier montant finalisé avant tout paiement historique et restitution (D43) | ✓ | — | — | — | — |
| Enregistrer paiement espèces | ✓ | ✓ | — | — | — |
| Annuler/rembourser | ✓ | — | — | — | — |
| Appliquer remise | ✓ | — | — | — | — |
| Restituer appareil | ✓ | ✓ | — | — | — |
| Consulter ses données personnelles | ✓ | ✓ | ✓ | ✓ | ✓ |
| Consulter ses réparations/devis | — | — | — | — | ✓ |
| Consulter statistiques globales | ✓ | — | — | — | — |

La permission de rattachement présente dans l'ancienne matrice est neutralisée par D20 (exclusion MVP). Le technicien est limité à ses dossiers affectés ; le stock ne voit que les informations nécessaires aux pièces, pas les informations financières privées. Le gérant ne contourne aucun accord du client. La création de dossier exige le compte vérifié du propriétaire. Les accès documentaires, le format technique de preuve d'accord et la consultation des tarifs nécessaires au travail seront précisés dans les cas d'utilisation sans élargir les droits validés.

## Compléments D32–D38

Diagnostic logique unique ; investigations tracées sans double facturation. Affectation unique et non remplaçable ; indisponibilité du technicien bloque ses actions, aucune substitution. Plusieurs interventions du même technicien possibles, planification après accord avant sortie, début effectif distinct ; nouvelle autorisation peut créer nouvelle intervention. Situation financière créée uniquement à finalisation réussie, même zéro. Annulation sans conclusion après début = INTERROMPU, avant travaux sans résultat établi = NON_REALISE ; ECHEC établi conservé. D38-A–F sont validés en v0.15 ; voir consolidation normative ci-dessous. D19/D22/D27 s'appliquent.


## Compléments D39–D45 (normatifs)

- **D39** : ET-O01 — Gérant seul pour activation/désactivation des comptes internes et clients ; conserver historique et vérification si adresse inchangée.
- **D40** : ET-O02 — Gérant ou réceptionniste constate explicitement la fin sans réparation avant début effectif ; après début, arrêt définitif via CU-42 et D24.
- **D41** : ET-O03 — Remplacement atomique dès création effective de nouvelle version en vigueur ; contenu commercial figé dès soumission.
- **D42** : ET-O04 — Intervention terminée ou arrêtée non réouvrable ; nouvelle intervention pour reprise admissible après terminaison ; même intervention après suspension admissible, même technicien.
- **D43** : ET-O05 — Gérant seul rectifie montant finalisé avec motif et preuves, avant tout paiement historique et avant restitution/clôture ; situation unique et historique des rectifications conservés.
- **D44** : ET-O06 — Durée de réservation configurable et relance automatique à détailler en phase 4 ; tests requis validés avant succès.
- **D45** : ET-O07 — Reporter les choix techniques en phase 4 et maintenir explicitement ouverts les détails métier/opérationnels non résolus.

D44 : durée configurable distincte de validité du devis. Une réservation non valide ne peut autoriser une sortie ; expiration, libération, renouvellement, traitement des travaux en cours, valeur par défaut et déclencheur de relance automatique à arbitrer en phase 4. Aucune perte d'accord ni double sortie, réservation complète seulement. D43 ne remplace pas CorrectionPaiement ; preuve historique distincte. D40 est une étape de fin explicite dans le parcours de CU-29, distincte de CU-42 et CU-33. D45 conserve les modalités résiduelles de D38, O10–O12, catalogue des tests par catégorie, délais d'abandon, droits de lecture détaillés, protection dernier gérant, changement d'adresse et rapprochement physique ouverts.

## Consolidation tarifaire normative v0.15

D38-A–F validés en v0.15 : MAD DECIMAL(15,2), CUMP/coûts DECIMAL(19,6), Brick Math exact et HALF_UP (coût 6 décimales, poste MAD 2 puis somme), CUMP zéro si physique nul, ajustement positif au coût justifié/négatif au coût courant, remise fixe hors diagnostic par gérant sans seconde déduction automatique des frais réels, frais nets sans marge (pièces nettes au coût historique, main-d’œuvre effective en minutes au taux historique autorisé, pertes atelier non facturables), base de calcul détaillée versionnée. Plafond D27 et rectification D43 inchangés.

Aucun plafond automatique tronqué : si frais admissibles > dernier accepté, finalisation bloquée. Sans devis accepté, seul diagnostic réalisé accepté. Perte hors atelier non automatiquement facturable. Les règles ci-dessus prévalent sur conventions antérieures ; aucun nouveau taux horaire ni frais avant début imposé. [D38-A–F](../04-architecture/backend-design/06-arbitrages-D38.md).

## D44-A–F (v0.19)
[Politique validée](../04-architecture/transaction-design/05-reservation-policy-D44.md) : G seul configure durée réserve via E94, 48 h par défaut, nouveaux lots uniquement ; relance automatique ne confère aucun droit humain supplémentaire, travaux jamais repris implicitement. Permissions existantes inchangées hors configuration explicitement validée.
