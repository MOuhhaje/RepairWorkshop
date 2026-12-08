# RepairWorkshop — 03-Requirements

Git commit: `d33fc6d9be4135cebc8e4e9c4604f85e2df85416`

Original source content, grouped for project import. Relative links in the original text refer to the original repository paths.

## Original file: `docs/02-requirements/00-decisions-regles-metier.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/00-decisions-regles-metier.md)

# Décisions et règles métier — v0.11

Référentiel courant. D01–D45 validées, identifiants conservés. D24–D31 résolvent UML-O01–O08. D30 remplace l'obligation de consommation séparée ; D25/D26 remplacent le parcours nouveau dossier sans compte. D32–D38 intègrent les choix CL-O01–O07 ; D38 a historiquement validé le report ; D38-A–F sont désormais validés en v0.15. Les détails explicitement marqués proposés restent à confirmer.

## Décisions

| ID | Décision |
| --- | --- |
| D01 | Tous les appareils électroniques. |
| D02 | Gérant, réceptionniste, technicien et gestionnaire de stock. |
| D03 | Acceptation du devis par le client obligatoire avant réparation. |
| D04 | Gestion du stock de pièces. |
| D05 | Espace client authentifié. |
| D06 | Paiement intégral en une fois, sans acompte ni paiement partiel. |
| D07 | Diagnostic payant, même sans réparation. |
| D08 | En cas d'échec de réparation, facturation des frais réellement engagés. |
| D09 | Modification du devis accepté : nouvelle version et nouvelle acceptation obligatoires. |
| D10 | Affectation des techniciens par le gérant et le réceptionniste. |
| D11 | Décrémentation du stock à la sortie effective des pièces, jamais à la seule acceptation du devis. |
| D12 | Inscription autonome du client. |
| D13 | Paiement sur place enregistré par le personnel ; pas de paiement en ligne. |
| D14 | API Laravel. |
| D15 | O01 — Tarif du diagnostic configurable par catégorie, accepté avant diagnostic et inclus dans le devis. |
| D16 | O02 — Frais réels justifiés et autorisés en cas d'échec, diagnostic compris, plafonnés au devis accepté. |
| D17 | O03 — Restitution après règlement intégral des frais dus ; restitution sans paiement lorsque le montant est nul. |
| D18 | O04 — Espèces uniquement ; annulation et remboursement intégral réservés au gérant. |
| D19 | O05 — Réservation des pièces après acceptation du devis, sortie effective et valorisation CUMP. |
| D20 | O06 — Inscription autonome avec vérification e-mail ; aucun rattachement aux anciennes fiches ou anciens dossiers dans le MVP. |
| D21 | O07 — Versionnement, nouvelle acceptation et validité configurable de 15 jours par défaut. |
| D22 | O08 — MAD, deux décimales, remises par gérant, devis et reçus, sans calcul automatique de TVA. |
| D23 | O09 — Un rôle par utilisateur et matrice des permissions validée. |
| D24 | UML-O01 — CU-42 : annulation par gérant ou réceptionniste avant travaux, par gérant seul après démarrage ; interdite après succès ou clôture. |
| D25 | UML-O02 — Compte client vérifié obligatoire avant ouverture de tout nouveau dossier. |
| D26 | UML-O03 — Accord numérique horodaté du client propriétaire dans son espace client avant diagnostic. |
| D27 | UML-O04 — Frais réels justifiés et autorisés, diagnostic inclus, plafonnés au dernier devis effectivement accepté. |
| D28 | UML-O05 — Réservation atomique complète, sans réservation partielle. |
| D29 | UML-O06 — Dette maintenue ou abandonnée selon motif explicite ; correction de saisie et remboursement réel distincts. |
| D30 | UML-O07 — Sortie considérée consommée sauf retour ou perte explicitement enregistré. |
| D31 | UML-O08 — Décision d'abandon par gérant ; restitution par gérant ou réceptionniste. |
| D32 | CL-O01 — Un diagnostic logique par dossier ; investigations complémentaires tracées, un seul tarif historique facturable si réalisé. |
| D33 | CL-O02 — Un seul technicien pendant tout le cycle de réparation ; affectation initiale par gérant/réceptionniste, aucun changement de technicien dans le MVP. |
| D34 | CL-O03 — Un devis logique par dossier, versions successives conservées et une décision par version. |
| D35 | CL-O04 — Plusieurs interventions, planification avant sortie et nouvelle intervention pour nouvelle autorisation si nécessaire ; aucune réaffectation contraire à D33. |
| D36 | CL-O05 — Situation financière créée uniquement à la finalisation du montant, y compris zéro ; aucune situation financière avant finalisation. |
| D37 | CL-O06 — INTERROMPU si travaux commencés et arrêtés sans conclusion technique ; préserver résultat établi, NON_REALISE si travaux jamais commencés sans résultat établi. |
| D38 | CL-O07 — Détails tarifaires (précision interne CUMP, arrondis, remises, frais et barèmes) reportés à la conception technique ; D19/D22/D27 et contraintes existantes demeurent. |
| D39 | ET-O01 — Gérant seul pour activation/désactivation des comptes internes et clients ; conserver historique et vérification si adresse inchangée. |
| D40 | ET-O02 — Gérant ou réceptionniste constate explicitement la fin sans réparation avant début effectif ; après début, arrêt définitif via CU-42 et D24. |
| D41 | ET-O03 — Remplacement atomique dès création effective de nouvelle version en vigueur ; contenu commercial figé dès soumission. |
| D42 | ET-O04 — Intervention terminée ou arrêtée non réouvrable ; nouvelle intervention pour reprise admissible après terminaison ; même intervention après suspension admissible, même technicien. |
| D43 | ET-O05 — Gérant seul rectifie montant finalisé avec motif et preuves, avant tout paiement historique et avant restitution/clôture ; situation unique et historique des rectifications conservés. |
| D44 | ET-O06 — Durée de réservation configurable et relance automatique à détailler en phase 4 ; tests requis validés avant succès. |
| D45 | ET-O07 — Reporter les choix techniques en phase 4 et maintenir explicitement ouverts les détails métier/opérationnels non résolus. |

## Règles consolidées

| ID | Règle |
| --- | --- |
| RG01 | Chaque utilisateur possède une adresse e-mail unique. |
| RG02 | Un utilisateur possède un seul rôle ; droits par rôle, ressource et phase de travaux ; annulation conditionnelle D24, décision d'abandon D31. |
| RG03 | Un utilisateur désactivé ne peut pas se connecter. D39 : activation/désactivation gérant seul. |
| RG04 | Un client ne peut accéder qu'à ses propres données. |
| RG05 | Un client avec historique ne peut être supprimé définitivement. Aucune suppression de fiche liée à un compte ou dépendance bloquante ; anciennes fiches conservées sans rattachement MVP. |
| RG06 | Chaque appareil appartient à un client. |
| RG07 | Un dossier concerne un seul appareil ; tout nouveau dossier exige le compte actif CLIENT vérifié du propriétaire (D25). |
| RG08 | Un appareil peut avoir plusieurs réparations successives, mais un seul dossier actif à la fois. |
| RG09 | Une réparation nécessite un technicien actif affecté initialement par gérant/réceptionniste ; unique et non remplaçable dans le dossier (D10,D33). |
| RG10 | Diagnostic logique unique après accord numérique horodaté du propriétaire ; investigations complémentaires sans double tarif ; diagnostic réalisé avant soumission du devis (D15,D26,D32). |
| RG11 | Le démarrage ou la reprise des travaux concernés exige le devis en vigueur accepté dans sa période de validité ; une version expirée non acceptée ne peut être acceptée (D03,D09,D21). |
| RG12 | Une réparation ne peut être déclarée réussie sans validation des tests techniques. Tous tests requis validés (D44). |
| RG13 | Dossier clôturé non modifiable directement ; correction financière distincte et tracée autorisée au gérant sans réouverture technique (D29). |
| RG14 | Un dossier possède au plus un devis logique, avec versions successives (D34). |
| RG15 | Total du devis = diagnostic accepté + pièces + main-d'œuvre et autres lignes autorisées − remises autorisées ; diagnostic inclus une seule fois, montants MAD à deux décimales, sans calcul TVA (D15,D22). |
| RG16 | Les prix sont positifs ou nuls ; les quantités sont des entiers strictement positifs. |
| RG17 | Seul le client concerné peut accepter ou refuser son devis. |
| RG18 | Un devis accepté est immuable ; sa modification requiert une nouvelle version et une nouvelle acceptation. Les travaux concernés sont suspendus jusqu'à réacceptation (D09,D21). Contenu figé dès soumission (D41). |
| RG19 | Une version de devis en vigueur par dossier ; numéros uniques par devis et une décision terminale par version ; historique conservé. Un devis payé ne se modifie pas directement. |
| RG20 | Chaque pièce possède une référence unique. |
| RG21 | Le stock physique, le stock réservé et le stock disponible ne peuvent être négatifs ; réservé ≤ physique et disponible = physique − réservé (D19). |
| RG22 | Une réservation ne dépasse pas le disponible ; une sortie liée à une réparation ne dépasse pas la quantité réservée restante ni le physique, sous contrôle atomique. |
| RG23 | Sortie liée à réservation, dossier et intervention planifiée ou démarrée du même technicien et de la version acceptée ; présumée consommée sauf retour/perte enregistré. Planification/sortie ne signifie pas début effectif. |
| RG24 | Chaque mouvement conserve sa date, sa quantité et son responsable. |
| RG25 | Une alerte est déclenchée lorsque le stock atteint ou descend sous le seuil minimal. |
| RG26 | Une pièce ayant un historique de mouvements ne peut pas être supprimée définitivement. |
| RG27 | Chaque paiement est associé à un dossier de réparation. |
| RG28 | Le montant d'un paiement est strictement positif. |
| RG29 | Les acomptes et paiements partiels sont interdits. |
| RG30 | Un paiement en espèces correspond exactement au montant final dû (diagnostic, devis accepté ou frais réels plafonnés) ; aucun paiement fictif pour montant nul (D06,D15–D18). |
| RG31 | Un dossier payant ne peut posséder qu'un seul paiement valide. |
| RG32 | Après succès, restitution seulement si tests validés et montant dû intégralement réglé, ou montant nul (D17). |
| RG33 | Seul le gérant peut annuler un encaissement erroné ou enregistrer un remboursement intégral effectif ; conserver l'original, motif, montant, date et auteur ; aucune suppression ni double correction (D18). |
| RG34 | Tout changement de statut respecte les transitions autorisées. |
| RG35 | Dossier annulé non repris directement, historique conservé ; annulation distincte de restitution et clôture (D24). |
| RG36 | Tout changement de statut est traçable. |
| RG37 | Si les pièces indispensables ne peuvent être réservées après acceptation, le dossier attend les pièces ; une reprise nécessite les pièces requises sorties ou réservées pour le dossier selon son étape. |
| RG38 | La restitution est enregistrée avec sa date et son responsable. |
| RG39 | Tarif par catégorie accepté avant diagnostic unique ; valeur historique conservée ; facturable une seule fois si réalisé, même sans réparation, inclus une fois dans devis (D32). |
| RG40 | Frais d'échec/annulation après travaux : uniquement frais réels justifiés et préautorisés, diagnostic inclus, plafonnés au dernier devis effectivement accepté ; devis refusé/soumis ne constitue pas autorisation (D27). Sans devis jamais accepté, seul diagnostic réalisé et accepté facturable. |
| RG41 | Aucun double comptage ; pièce retournée exclue des consommations facturables ; perte exclue des consommations présumées et non automatiquement facturable. |
| RG42 | L'acceptation du devis déclenche la réservation selon disponibilité, sans diminution du physique ; seule la sortie effective diminue le physique et consomme la réservation correspondante (D19). |
| RG43 | L'inscription autonome crée seulement un compte de rôle client unique ; vérification e-mail obligatoire avant accès à l'espace client (D20,D23). |
| RG44 | Aucun rattachement, fusion ou récupération d'une ancienne fiche ou de ses dossiers par un nouveau compte dans le MVP, même si e-mail ou téléphone concordent (D20). |
| RG45 | Encaissement en espèces uniquement, sur place, enregistré par gérant ou réceptionniste ; aucun paiement bancaire, carte ou virement (D18). |
| RG46 | Résultat technique, restitution, avancement et situation financière distincts ; INTERROMPU distinct de SUCCES et ECHEC. Absence de situation financière = montant non finalisé (D36,D37). |
| RG47 | Frais fictifs, non autorisés, non justifiés ou dépassement du dernier devis accepté interdits ; finalisation bloquée jusqu'à correction conforme, sans transfert automatique au client. |
| RG48 | Après refus, annulation ou échec, restitution possible avec résultat technique conservé, montant dû intégralement réglé ou nul ; un diagnostic non réalisé sans autres frais autorisés ne donne lieu à aucun paiement (D17). |
| RG49 | Gérant configure tarif par catégorie ; accord numérique du client conserve identifiant, dossier, montant, date/heure serveur et version des conditions présentées (détail de preuve proposé). Personnel ne valide pas à sa place. |
| RG50 | Après acceptation, réservation atomique complète des besoins restants ; si une référence insuffisante aucune nouvelle réservation partielle, dossier en attente, accord conservé ; nouvelle tentative autorisée (D28). |
| RG51 | Réservations liées à dossier/version ; annulation, abandon validé si devenues inutiles, remplacement ou clôture libèrent les quantités non sorties ; nouvelle réservation sur nouveau devis accepté, sans dupliquer sorties historiques. Fin explicite D40 et durée configurable D44 ; expiration/relance à détailler. |
| RG52 | Retour réel d'une pièce utilisable déjà sortie, lié à sortie d'origine ; quantité cumulée retournée + perdue ≤ quantité sortie ; réintègre physique sans recréer automatiquement une réservation (D30). |
| RG53 | Les entrées valorisent le stock par CUMP ; la sortie conserve son coût unitaire historique ; le retour reprend le coût de sortie. Une réservation n'affecte pas le CUMP. Précision interne et arrondi à fixer en architecture. |
| RG54 | Tout devis soumis enregistre une date d'expiration calculée à partir de sa durée configurable (15 jours par défaut) ; seules les versions en vigueur, soumises et non expirées peuvent être acceptées. Une acceptation valide reste valable pour les travaux convenus. Décision strictement avant échéance serveur ; D41. |
| RG55 | Seul le gérant applique une remise ; après acceptation, toute remise exige une nouvelle version et un nouvel accord. Le total ne peut être négatif ; la remise ne supprime pas le diagnostic dû en cas de refus/échec sans politique explicite. Toute remise après soumission exige nouvelle version. |
| RG56 | Montants client en MAD, deux décimales ; aucun calcul automatique de TVA dans le MVP. Les devis et reçus sont imprimables ; le reçu est un document interne, non une garantie de conformité fiscale. |
| RG57 | Une inscription publique vérifie l'e-mail avant accès aux données métier ; un e-mail de compte déjà utilisé ne crée pas un deuxième compte ; aucune ancienne fiche n'est automatiquement liée. |
| RG58 | Les comptes internes sont gérés par le gérant ; technicien limité aux dossiers affectés, stock limité aux données nécessaires aux pièces, client limité à ses propres ressources ; aucune exception pour l'accord du devis. |
| RG59 | Un dossier au montant nul a un état financier non facturable/soldé sans encaissement ; aucune transaction de 0 DH n'est enregistrée. |
| RG60 | Correction d'encaissement fictif distincte du remboursement réel en espèces intégral, unique, enregistré par gérant après remise effective ; une erreur de saisie ne masque pas de l'argent réellement reçu ; nouveau paiement seulement si dette exigible. |
| RG61 | Dette maintenue ou abandonnée selon motif explicite du gérant ; annulation d'encaissement fictif maintient dette ; remboursement réel réduit encaissements nets, dette maintenue ou abandonnée selon décision tracée ; restitution historique intacte (D29). |
| RG62 | Gérant seul décide officiellement de l'abandon ; réceptionniste peut signaler, gérant ou réceptionniste exécute restitution selon RG32/RG48 ; aucune clôture automatique, suppression, destruction ou revente ; dossier reste ouvert jusqu'à fin autorisée (D31). |
| RG63 | Annulation avant démarrage des travaux : gérant ou réceptionniste ; après démarrage : gérant seul. Annulation interdite après succès ou clôture. Diagnostic ne constitue pas le démarrage des travaux de réparation (interprétation de D24). |
| RG64 | Annulation trace auteur/date/motif, arrête travaux et libère réservations restantes ; conserve résultat établi ou fixe NON_REALISE avant travaux, INTERROMPU après début sans conclusion ; prépare montant dû sans clôture/restitution (D37). |
| RG65 | Nouveau dossier interdit sans compte CLIENT actif vérifié lié à la fiche propriétaire ; ancienne fiche non liée reste historique, sans rattachement autorisé (D25). |
| RG66 | Accord diagnostic numérique explicite du client propriétaire vérifié, horodaté côté serveur, montant figé ; absence/refus bloque diagnostic ; employé ne peut accepter ni modifier l'accord historique (D26). |
| RG67 | Dernier devis effectivement accepté conservé comme référence historique de plafond malgré remplacement/refus/expiration d'une nouvelle version. Chaque dépense doit avoir été autorisée lorsqu'engagée ; sans devis accepté, seulement diagnostic réalisé accepté (D27). |
| RG68 | Réservation complète des besoins restants en une transaction ; insuffisance d'une seule référence entraîne attente sans nouvelle réservation partielle, physique inchangé ; acceptation reste valide (D28). |
| RG69 | Correction financière trace type, motif, décision de dette, montant, auteur/date et original ; annulation d'erreur maintient dette, remboursement réel intégral avec dette maintenue ou abandon intégral de dette explicitement motivé ; aucune double correction. Une correction post-clôture ne rouvre pas le dossier (D29). |
| RG70 | Consommation présumée = sortie − retours − pertes liées ; quantités entières non négatives, retours et pertes cumulés ≤ sortie. Aucun événement de consommation supplémentaire obligatoire (D30). |
| RG71 | Perte d'une pièce déjà sortie est liée à la sortie et ne diminue pas le physique une deuxième fois ; perte dans le stock diminue le physique sous invariants. Retour réintègre le physique au coût historique ; perte exclue de consommation présumée et ne devient pas automatiquement facturable. |
| RG72 | Gérant décide/justifie l'abandon ; réceptionniste peut signaler mais non décider ; restitution par gérant ou réceptionniste après contrôle financier/technique applicable, aucune disposition automatique (D31). |
| RG73 | Au plus un diagnostic logique par dossier, complété par investigations sans nouvelle facturation ; après finalisation, observations complémentaires tracées sans écraser l'historique ni créer de nouveau tarif (D32). |
| RG74 | Au plus une affectation par dossier ; technicien actif à l'affectation initiale, attribuée par gérant/réceptionniste ; aucun remplacement ni seconde affectation pendant ce dossier. Si indisponible, suspendre les opérations techniques et traiter selon parcours autorisé sans substitution (D33). |
| RG75 | Au plus un devis logique par dossier ; au moins une version dès création du devis, numéros uniques par devis, une décision terminale au plus par version ; versions et accords historiques conservés (D34). |
| RG76 | Plusieurs interventions possibles, toutes du même dossier et de son unique affectation, chacune rattachée à la version acceptée autorisant ses travaux ; planification avant sortie autorisée sans démarrage effectif ; nouvelle intervention si nouvelle autorisation nécessaire, aucun double comptage des sorties (D35). TERMINEE/ARRETEE non réouvrables (D42). |
| RG77 | Situation financière absente avant finalisation réussie du montant, puis créée atomiquement et unique par dossier, montant non nul au sens de présence (zéro autorisé). Absence distincte de zéro : aucun paiement ni restitution avant finalisation. Après création, réutiliser la même situation sans duplication et préserver montant historique après paiement (D36). Rectification D43 avant tout paiement historique et restitution/clôture uniquement. |
| RG78 | Annulation avant travaux sans résultat établi : NON_REALISE ; après début effectif sans conclusion : INTERROMPU ; ECHEC établi conservé ; succès/clôture interdits à l'annulation. INTERROMPU est une issue distincte, ni succès ni échec technique, admissible à finalisation et restitution sous conditions (D37). |
| RG79 | D38-A–F validés en v0.15 : MAD DECIMAL(15,2), CUMP/coûts DECIMAL(19,6), Brick Math exact et HALF_UP (coût 6 décimales, poste MAD 2 puis somme), CUMP zéro si physique nul, ajustement positif au coût justifié/négatif au coût courant, remise fixe hors diagnostic par gérant sans seconde déduction automatique des frais réels, frais nets sans marge (pièces nettes au coût historique, main-d’œuvre effective en minutes au taux historique autorisé, pertes atelier non facturables), base de calcul détaillée versionnée. Plafond D27 et rectification D43 inchangés. Les modalités résiduelles (taux chiffrés, preuve du temps, dépenses avant début, pertes non atelier et limites métier) restent ouvertes selon D45. |
| RG80 | Gérant seul active/désactive comptes clients et internes ; accès protégé et vérification bloqués si inactif ; historique et vérification conservés à réactivation si adresse inchangée. Aucun remplacement de technicien, aucune suppression de dette (D39). |
| RG81 | Fin sans travaux explicite par gérant/réceptionniste avant premier début effectif, après refus/expiration ou réparation non pertinente et dossier admissible ; conserver issue établie sinon NON_REALISE, bloquer nouvelles décisions/travaux incompatibles, arrêter interventions planifiées et libérer non-sorti inutile ; préparer CU-29 puis CU-33. Après début, arrêt définitif via CU-42/D24, jamais via cette fin (D40). |
| RG82 | Contenu commercial figé dès soumission ; toute modification ultérieure impose nouvelle version. Nouvelle version en vigueur et remplacement de l'ancienne, suspension des travaux concernés et libération des réserves non sorties inutiles coordonnés atomiquement dès création effective ; décision historique conservée. Décision seulement avant échéance serveur, expiration à échéance sans décision, accord valide jamais rétroactivement expiré (D41). |
| RG83 | Intervention TERMINEE ou ARRETEE non réouvrable ; tests autorisés sur terminée sans reprise de travaux ; nouvelle intervention pour reprise admissible après terminaison, même affectation/version applicable ou nouvelle autorisation ; reprise de SUSPENDUE seulement sous gardes, sans effacer premier début ni dupliquer sorties (D42). |
| RG84 | Rectification du montant finalisé par gérant seul, motif/justificatifs et recalcul selon issue, accord historique/plafond et frais admissibles ; aucun paiement historique (même corrigé) ni restitution/clôture. Conserver ancien/nouveau montant, date, auteur, preuves ; même situation, zéro ou positif, recalcul solde ; recontrôler atomiquement contre encaissement/restitution ; après paiement, CU-31 seulement selon règles (D43). |
| RG85 | Réservations à durée configurable ; une réserve non valide ne permet ni sortie ni démarrage/reprise si nécessaire. Expiration/renouvellement/libération et relance automatique à spécifier phase 4 ; préserver sorties, accord historique, invariants, aucune réservation partielle ou reprise implicite. Relance recontrôle autorisation et tous besoins restants ; aucune double réservation (D44). |
| RG86 | SUCCES exige tous tests requis validés par technicien unique actif ; résultat technique établi distinct de l'interruption ; catalogue par catégorie à valider avant implémentation (D44). |
| RG87 | D45 reporte les choix techniques et conserve les précisions métier/opérationnelles ouvertes ; aucun paramètre tarifaire, délai, catalogue de tests ou mécanisme technique non validé n'est imposé. |

## Parcours cible (synthèse, pas encore diagramme d'activités UML)

```mermaid
flowchart TD
 A[Compte client vérifié] --> B[Réception et affectation]
 B --> C[Accord numérique diagnostic]
 C -->|Refus ou annulation| Z[Fin sans diagnostic]
 C -->|Accord| D[Diagnostic réalisé]
 D --> E[Devis avec échéance]
 E -->|Refus sans devis accepté| F[Diagnostic dû]
 E -->|Acceptation| G{Réservation complète possible ?}
 G -->|Non| H[Attente sans réservation partielle]
 H --> G
 G -->|Oui| I[Sortie effective présumée consommée]
 I --> J[Intervention et tests]
 J -->|Succès| K[Total du devis accepté]
 J -->|Échec ou annulation autorisée| L[Frais réels plafonnés au dernier accepté]
 J -->|Révision| E
 Z --> M[Finaliser montant dû]
 F --> M
 K --> M
 L --> M
 M --> N{Montant positif ?}
 N -->|Oui| P[Encaissement espèces intégral]
 N -->|Non| Q[Restitution et clôture]
 P --> Q
```

Annulation CU-42 : avant travaux gérant/réceptionniste ; après démarrage gérant seul ; interdite après succès/clôture. Historique et résultat préservés, réserve non sortie libérée, pas de restitution implicite. Révision : conserver dernier accord historique et coûts autorisés, suspendre travaux concernés, nouvelle acceptation. Situation financière distincte : payé/non payé/non facturable ; corrections gérant, dette maintenue ou abandonnée motivée, sans réouverture technique. Abandon : décision gérant, dossier ouvert jusqu'à fin autorisée. Voir politiques et spécifications UML.

## Compléments normatifs D38-A–F — v0.15

D38-A–F validés en v0.15 : MAD DECIMAL(15,2), CUMP/coûts DECIMAL(19,6), Brick Math exact et HALF_UP (coût 6 décimales, poste MAD 2 puis somme), CUMP zéro si physique nul, ajustement positif au coût justifié/négatif au coût courant, remise fixe hors diagnostic par gérant sans seconde déduction automatique des frais réels, frais nets sans marge (pièces nettes au coût historique, main-d’œuvre effective en minutes au taux historique autorisé, pertes atelier non facturables), base de calcul détaillée versionnée. Plafond D27 et rectification D43 inchangés.

[Registre détaillé](../04-architecture/backend-design/06-arbitrages-D38.md). D38 historique conservée ; aucune autre décision D modifiée.



---

## Original file: `docs/02-requirements/01-functional-requirements.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/01-functional-requirements.md)

# Exigences fonctionnelles — v0.11

EF-01–46 conservées et actualisées selon D32–D38. M = Must, S = Should, C = Could. Aucune implémentation attestée.

| ID | Domaine | Acteur | Priorité | Exigence |
| --- | --- | --- | --- | --- |
| EF-01 | Authentification | Tous | M | Se connecter et se déconnecter. |
| EF-02 | Autorisation | Système | M | Contrôler rôle unique, ressource, phase avant/après démarrage et décisions réservées au gérant ; empêcher accord par personnel. D39 : activation/désactivation par gérant seul. |
| EF-03 | Utilisateurs | Gérant | M | Gérer les comptes internes, leur rôle unique, activation et désactivation. Étendre aux comptes clients : activation/désactivation réservées au gérant ; historique préservé. |
| EF-04 | Clients | Gérant, réceptionniste | M | CRUD des fiches sous contraintes d'historique ; conserver anciennes fiches sans rattachement ; nouveaux dossiers seulement pour compte vérifié. |
| EF-05 | Appareils | Gérant, réceptionniste | M | Enregistrer et consulter les appareils de toutes catégories électroniques ; modifier les données autorisées. |
| EF-06 | Dossiers | Gérant, réceptionniste | M | Créer un dossier seulement pour appareil d'un client actif vérifié ; consulter selon autorisations. |
| EF-07 | Affectation | Gérant, réceptionniste | M | Affecter un technicien actif à un dossier. Affectation initiale unique, aucun remplacement. |
| EF-08 | Dossiers affectés | Technicien | M | Consulter les dossiers affectés au technicien. Accès du technicien unique ; compte inactif bloque actions. |
| EF-09 | Diagnostic | Technicien affecté | M | Réaliser/enregistrer uniquement après accord numérique horodaté du propriétaire. Un diagnostic logique, investigations complémentaires tracées. |
| EF-10 | Calcul du devis | Gérant, réceptionniste | M | Calculer le total MAD : diagnostic inclus une fois, pièces, main-d'œuvre, autres lignes autorisées, remises gérant ; sans calcul TVA. Un devis logique par dossier. |
| EF-11 | Soumission | Gérant, réceptionniste | M | Soumettre le devis en vigueur avec date d'expiration selon durée configurable. Contenu commercial figé dès soumission. |
| EF-12 | Décision client | Client | M | Accepter ou refuser une version en vigueur soumise et non expirée ; acceptation déclenche le processus de réservation. Une décision terminale par version. Décision strictement avant échéance serveur ; fin explicite bloque nouvelle décision. |
| EF-13 | Versionnement | Gérant, réceptionniste | M | Conserver les versions ; remplacer le devis et demander nouvel accord avant reprise des travaux concernés. Numéros uniques par devis logique ; aucun second devis. Remplacement atomique dès création effective de nouvelle version en vigueur ; contenu soumis non modifiable. |
| EF-14 | Démarrage | Technicien affecté | M | Contrôler devis accepté, diagnostic, affectation, pièces réservées/sorties et disponibilités requises avant intervention. Intervention planifiée avant sortie possible, début effectif distinct ; toutes interventions du même technicien. Nouvelle intervention après terminaison ; reprise suspendue sous gardes ; réserve requise valide. |
| EF-15 | Statuts | Personnel autorisé | M | Tracer transitions autorisées, distinguer annulation, résultat technique, restitution et clôture ; aucune reprise d'annulé. INTERROMPU si annulation après début sans conclusion ; résultat établi conservé. Fin explicite avant travaux par gérant/réceptionniste ; après début CU-42 ; aucune reprise d'intervention terminée. |
| EF-16 | Tests techniques | Technicien | M | Enregistrer le résultat des tests et l'issue technique. INTERROMPU distinct d'un échec établi. Tous tests requis validés avant succès ; catalogue à confirmer. |
| EF-17 | Références stock | Gérant, gestionnaire de stock | M | CRUD des références de pièces de rechange. |
| EF-18 | Mouvements | Gérant, gestionnaire de stock | M | Tracer entrées, sorties réservées présumées consommées, retours et pertes liés aux sorties, pertes en stock et ajustements ; pas de double décrément. Sortie liée à intervention planifiée ou en cours ; ne marque pas début. Sortie exige réserve valide selon durée configurée. |
| EF-19 | Demande de pièces | Technicien, gestionnaire de stock | M | Demander les pièces, consulter disponibilités et traiter les besoins après acceptation ; attente si réservation impossible. Relance automatique à détailler phase 4. |
| EF-20 | Alerte de stock | Système | S | Signaler le stock disponible au seuil minimal ou en dessous (convention proposée). |
| EF-21 | Paiement | Gérant, réceptionniste | M | Enregistrer sur place un paiement intégral unique en espèces, exactement égal au montant dû positif. Situation financière existante et montant finalisé requis. Recontrôler montant courant contre rectification concurrente. |
| EF-22 | Correction paiement | Gérant | M | Distinguer annulation fictive et remboursement réel intégral ; tracer motif et décision de dette, conserver original. |
| EF-23 | Restitution après succès | Gérant, réceptionniste | M | Restituer après tests validés et paiement intégral si dû, ou sans paiement si montant nul ; clôturer. Situation financière créée et solde nul exigés. Tous tests requis validés ; rectification concurrente contrôlée. |
| EF-24 | Espace client | Client vérifié | M | Consulter ses propres appareils, dossiers, devis, paiements et reçus, sans accès aux anciennes fiches non liées. |
| EF-25 | Tableau de bord | Gérant | M | Calculer KPI, encaissements nets et dette exigible après corrections ; échec restitué distinct du succès. INTERROMPU exclu des succès et échecs établis ; absence de situation exclue des dettes finalisées. |
| EF-26 | Recherche et filtres | Personnel autorisé | M | Rechercher les dossiers et combiner statut et technicien avec URL partageable. |
| EF-27 | Historique | Personnel autorisé | S | Consulter les événements de statut et les mouvements de stock. |
| EF-28 | Documents | Personnel autorisé, client pour ses documents | M | Générer et imprimer devis et reçus en MAD, sans calcul TVA ; reçu après encaissement. |
| EF-29 | Notifications | Système | C | Notifier les événements configurés. |
| EF-30 | Export | Gérant | C | Exporter les données autorisées vers Excel. |
| EF-31 | Inscription autonome | Client non connecté | M | Créer un compte client à rôle unique et vérifier l'e-mail ; créer une fiche nouvelle sans rattachement historique. Compte inactif ne peut vérifier e-mail ; réactivation conserve preuve si adresse inchangée. |
| EF-32 | Diagnostic payant | Gérant, réceptionniste, technicien | M | Conserver tarif historique accepté numériquement par propriétaire avant diagnostic ; facturer si réalisé, inclure une fois dans devis. Un seul tarif facturable par diagnostic logique. |
| EF-33 | Frais d'échec | Gérant, réceptionniste | M | Enregistrer frais réels justifiés et autorisés, diagnostic compris ; dernier devis effectivement accepté comme plafond ; retours exclus, pertes non automatiquement imputées. D38-E : frais nets sans marge, pièces nettes au coût historique, minutes effectives au taux historique autorisé ; pertes atelier non facturables. |
| EF-34 | Montant final dû | Système, personnel autorisé | M | Finaliser selon issue, y compris annulation ; sans devis accepté seul diagnostic réalisé accepté facturable ; plafond historique et absence de doublon. Créer exactement une situation financière à la première finalisation réussie, zéro inclus ; aucune avant. Fin explicite avant travaux admissible ; rectification motivée gérant seul avant tout paiement historique et restitution/clôture ; même situation, ancien/nouveau et preuves conservés. D45 : détails ouverts. Base de calcul détaillée versionnée (D38-F), D27/D43 maintenus. |
| EF-35 | Restitution sans réparation | Gérant, réceptionniste | M | Restituer après refus, annulation ou échec et règlement intégral si dû, zéro sans paiement ; conserver issue et clôture. INTERROMPU admissible sous conditions ; absence de situation bloque restitution. Fin explicite avant travaux admissible ; recontrôler contre rectification. |
| EF-36 | Tarifs du diagnostic | Gérant | M | Configurer un tarif par catégorie et conserver les valeurs historiques. |
| EF-37 | Accord diagnostic | Client vérifié propriétaire ; personnel pour communication | M | Présenter le tarif ; recueillir exclusivement l'accord numérique explicite du client dans son espace, horodaté côté serveur, avant diagnostic. |
| EF-38 | Réservations | Système, gérant, gestionnaire de stock | M | Réserver atomiquement tous besoins restants après acceptation ; si insuffisance aucune nouvelle réserve partielle, accord conservé. Durée configurable ; relance automatique à détailler ; réserve non valide inutilisable, relance complète atomique. |
| EF-39 | Libération des réservations | Système, gérant, gestionnaire de stock | M | Libérer restant non sorti lors annulation, remplacement, clôture ou abandon validé si inutile. Expiration/libération et renouvellement à détailler ; jamais de modification physique ni perte d'accord. |
| EF-40 | Valorisation CUMP | Système, gestionnaire de stock | M | Calculer le coût moyen à chaque entrée valorisée et conserver le coût historique de sortie/retour. D38-A–C : DECIMAL(19,6), HALF_UP, coût historique, zéro si physique nul ; ajustement positif coût justifié, négatif coût courant. |
| EF-41 | Validité du devis | Gérant, système | M | Configurer la durée (15 jours par défaut), figer l'échéance à la soumission et refuser acceptation expirée. Décision strictement avant échéance serveur. |
| EF-42 | Remises | Gérant | M | Appliquer une remise autorisée avant acceptation ; après accord, réviser le devis et demander une nouvelle acceptation. D38-D : remise fixe MAD hors diagnostic, au plus sous-total réparation ; pas de seconde déduction automatique des frais réels. Après soumission nouvelle version. |
| EF-43 | Suivi des corrections financières | Gérant, réceptionniste en lecture | M | Consulter encaissements nets, corrections, motif de maintien/abandon de dette ; nouvel encaissement seulement si exigible ; historique restitution intact. Historique des rectifications de montant distinct de correction paiement, en lecture selon droits existants. |
| EF-44 | Abandon du dossier | Gérant ; réceptionniste pour signalement | S | Gérant décide de l'abandon ; dossier reste ouvert sans fin autorisée ; restitution par gérant/réceptionniste via CU-33. |
| EF-45 | Annulation dossier | Gérant, réceptionniste avant travaux ; gérant seul après démarrage | M | Annuler avant succès/clôture, arrêter travaux, tracer motif/date/auteur, libérer réservations et préparer montant dû ; sans restitution ni reprise directe. Déterminer NON_REALISE ou INTERROMPU selon début si aucun résultat établi, préserver ECHEC. Après début seul CU-42 permet arrêt définitif ; fin sans travaux D40 distincte. |
| EF-46 | Consommation présumée | Système, gérant, gestionnaire de stock | M | Dériver consommation de sorties moins retours/pertes liés ; tracer exceptions sans second décrément physique ; coût historique conservé et frais réels vérifiés. |



---

## Original file: `docs/02-requirements/02-non-functional-requirements.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/02-non-functional-requirements.md)

# Exigences non fonctionnelles — v0.11

ENF-01–34 conservées et actualisées. Seuils proposés et environnement à définir ; aucun test exécuté.

| ID | Qualité | Priorité | Exigence | Critère d'acceptation |
| --- | --- | --- | --- | --- |
| ENF-01 | Sécurité | M | Protéger les mots de passe. | Hash sécurisé côté serveur ; aucun mot de passe en clair dans la base, les réponses ou logs. |
| ENF-02 | Autorisation | M | Contrôler rôle, ressource et phase côté Laravel. | Réceptionniste ne peut annuler après démarrage ni décider abandon ; aucun personnel ne valide accord client. |
| ENF-03 | Confidentialité | M | Isoler les données clients et limiter celles du stock. | Deux comptes ne voient pas leurs données mutuelles ; gestionnaire stock voit uniquement données nécessaires aux pièces. |
| ENF-04 | Transport | M | Protéger les communications et secrets. | HTTPS en ligne ; aucun secret serveur dans le bundle ni dans Git. |
| ENF-05 | Validation | M | Valider toutes les entrées côté serveur. | Payload invalide rejeté sans écriture partielle ; message exploitable. |
| ENF-06 | Performance | S | Limiter les temps de chargement. | Objectif proposé : p95 < 2 s sur parcours principaux, avec environnement, réseau et jeu de données documentés. |
| ENF-07 | Capacité | S | Supporter les recherches et filtres sur un volume représentatif. | Jeu proposé de 1 000 dossiers : recherche et filtres corrects ; vérifier la stratégie de pagination sans filtrage incomplet. |
| ENF-08 | Résilience | M | Gérer les indisponibilités réseau. | Serveur arrêté : erreur explicite et nouvelle tentative possible, aucune confirmation fictive. |
| ENF-09 | Persistance | M | Conserver les données validées. | Après F5 et redémarrage applicatif, les données persistées restent disponibles. |
| ENF-10 | Responsive | M | Rendre les écrans principaux utilisables sur mobile et desktop. | Tests aux largeurs proposées 360, 768, 1440 px sans débordement global. |
| ENF-11 | États UI | M | Afficher chargement, erreur, vide et rempli. | Les quatre états sont déclenchables sur chaque écran chargeant des données. |
| ENF-12 | Ergonomie des erreurs | M | Afficher le motif des refus métier. | Au moins trois refus métier distincts démontrables avec message compréhensible. |
| ENF-13 | Accessibilité | S | Permettre la navigation clavier. | Labels associés aux champs, focus visible et contrôles utilisables au clavier. |
| ENF-14 | Cohérence visuelle | S | Uniformiser les composants. | Revue des formulaires, boutons, tableaux et statuts selon charte validée. |
| ENF-15 | Intégrité référentielle | M | Éviter les relations orphelines. | Création d'un dossier, devis ou paiement lié à une entité inexistante refusée. |
| ENF-16 | Atomicité | M | Cohérence réservations complètes, annulations, sorties/retours/pertes et corrections financières. | Échec d'une référence ou écriture liée : rollback complet de l'opération ; aucune réservation partielle ni correction orpheline. Affectation initiale et première finalisation atomiques, sans doublon. Remplacement et rectification atomiques ; relance complète atomique. |
| ENF-17 | Exactitude monétaire | M | Montants MAD exacts, CUMP historique, plafond dernier accepté et dette. | Calcul exact, frais réels plafonnés, diagnostic unique ; remboursement net/dette exacts et arrondis documentés. D38-A–B : DECIMAL(15,2) MAD et DECIMAL(19,6) coûts, Brick Math exact, HALF_UP au poste MAD et CUMP six décimales ; aucun flottant. Vérifier les bornes et vecteurs avant implémentation. |
| ENF-18 | Traçabilité | M | Tracer accords numériques, annulations, sorties/retours/pertes, abandon et corrections. | Date/heure serveur, auteurs, motifs, montant historique et liens préservés ; décision de dette vérifiable. Investigations, interventions et résultat INTERROMPU traçables. Rectification trace ancien/nouveau, auteur, date, motif et preuves ; activation/désactivation et fin explicite tracées. |
| ENF-19 | Sauvegarde | S | Pouvoir restaurer les données. | Restaurer une sauvegarde sur environnement de test et vérifier les données. |
| ENF-20 | Modularité | M | Séparer les domaines métier. | Responsabilités des modules et slices identifiables en revue. |
| ENF-21 | Réutilisabilité | M | Réutiliser composants et hooks. | Deux hooks personnalisés utilisés chacun deux fois au minimum. |
| ENF-22 | Testabilité | M | Automatiser les tests. | Au moins six tests passent ; couvrir les refus critiques en priorité. |
| ENF-23 | Compatibilité | S | Supporter les navigateurs principaux. | Parcours principaux validés sur Chrome, Firefox et Edge (cible proposée). |
| ENF-24 | Documentation | M | Rendre le projet installable par un tiers. | Installation et lancement réussis en suivant uniquement le README. |
| ENF-25 | Protection inscription | M | Limiter abus et élévation de privilèges. | Rôle injecté refusé ou neutralisé ; rôle client unique, limite de tentatives à définir. |
| ENF-26 | Concurrence | M | Empêcher doubles réservations, sorties, corrections et conflits de transitions. | Une seule réservation/encaissement/correction concurrente admissible ; annulation et démarrage concurrents recontrôlés atomiquement. Deux affectations ou finalisations concurrentes ne créent qu'une instance. Conflits remplacement/décision, rectification/paiement/restitution et relances recontrôlés. |
| ENF-27 | Intégrité des devis | M | Préserver versions et délais. | Accepté immuable ; version obsolète/expirée non acceptable ; historique préservé. |
| ENF-28 | Identité client | M | Vérifier compte avant accès et nouveau dossier, sans liaison historique. | Compte non vérifié ou ancienne fiche non liée refusés à la création de dossier même par employé. |
| ENF-29 | Intégrité du stock | M | Maintenir invariants et consommation présumée. | 0 ≤ réservé ≤ physique ; disponible = physique − réservé ; retours + pertes liées ≤ sortie ; aucun double décrément. |
| ENF-30 | Audit financier | M | Distinguer erreur, remboursement effectif et décision de dette. | Original préservé, correction unique ; net et dette cohérents, clôture technique intacte. |
| ENF-31 | Validité temporelle | M | Contrôler les échéances serveur indépendamment du client. | Un changement d'horloge navigateur ne permet pas d'accepter un devis expiré ; date et fuseau de référence documentés. |
| ENF-32 | Vérification e-mail | M | Sécuriser la confirmation du compte. | Lien à durée limitée, usage unique, associé au compte ; aucun accès métier avant vérification ; durée à fixer. |
| ENF-33 | Preuve d'accord | M | Préserver l'identité et l'intégrité de l'accord numérique. | Accord attribué au client propriétaire vérifié, horodatage serveur et montant historique immuables ; acteur tiers ou falsification refusés. |
| ENF-34 | Intégrité du cycle de vie | M | Préserver séparation annulation, abandon, restitution et clôture. | Annulation ne marque pas restitué ; correction post-clôture n'altère pas résultat technique ni restitution ; transitions concurrentes revalidées. Absence de situation distincte de zéro ; interruption distincte d'échec ; planification distincte du démarrage. Fin sans travaux distincte d'annulation après début ; intervention terminée non rouverte ; montant rectifiable uniquement avant historique paiement/remise. |



---

## Original file: `docs/02-requirements/03-technical-constraints.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/03-technical-constraints.md)

# Contraintes techniques et académiques — v0.12 (CT inchangées)

Source : cahier des charges OFPPT M204/C12, sections 2 à 6. D14 fixe le choix parmi MockAPI et Laravel. La phase 4.1 valide les [AT-01–AT-16](../04-architecture/01-technology-decisions.md), dont Laravel 13, PHP 8.5, MySQL 8.4 LTS et Sanctum SPA. Le fournisseur d'hébergement et les détails restent ouverts.

| ID | Contrainte | Vérification |
| --- | --- | --- |
| CT-01 | API Laravel | D14 sélectionne Laravel parmi les deux options autorisées ; vérifier la communication front-end/API. |
| CT-02 | Entités liées | Au moins quatre entités reliées par des relations métier. |
| CT-03 | CRUD | Au moins deux entités avec CRUD complet ; candidats clients et pièces. |
| CT-04 | Refus métier | Au moins trois opérations refusées avec message clair. |
| CT-05 | Redux Toolkit | configureStore ; createSlice par domaine. |
| CT-06 | Asynchronisme | createAsyncThunk et pending, fulfilled, rejected. |
| CT-07 | React Redux | Provider, useSelector, useDispatch. |
| CT-08 | Sélecteurs | Sélecteurs hors composants ; au moins un createSelector mémorisé. |
| CT-09 | Données dérivées | Recherche et filtres via sélecteur ; aucune liste filtrée dans le store. |
| CT-10 | React Router v6 | Au moins six routes avec Routes et Route element. |
| CT-11 | Routage avancé | Paramétrée useParams, protégée, imbriquée Outlet et 404 path=*. |
| CT-12 | Bootstrap | Bootstrap ou react-bootstrap. |
| CT-13 | Animation et assets | Au moins une transition ou keyframes et assets importés de src/assets. |
| CT-14 | Hooks personnalisés | Au moins deux hooks, chacun utilisé au moins deux fois. |
| CT-15 | Tests | Au moins six tests réussis. |
| CT-16 | États de chargement | Chargement, erreur, vide et rempli sur chaque écran chargé. |
| CT-17 | KPI | Au moins quatre indicateurs chiffrés calculés. |
| CT-18 | Filtres URL | Recherche + deux filtres combinables dans l'URL. |
| CT-19 | Rôles | Au moins deux rôles distincts ; cinq retenus par D02/D05. |
| CT-20 | Déploiement | En ligne et F5 sur route interne. |
| CT-21 | Git | Au moins vingt commits lisibles répartis sur toute la période. |
| CT-22 | README | Projet en trois lignes, trois captures, prérequis/installation/lancement serveur et app, comptes de test, réalisé/non réalisé, bugs, architecture et répartition. |
| CT-23 | Document de conception | 3–6 pages : problème/utilisateurs, trois règles, hors périmètre, données, état global JS commenté, tableau Redux/local/calculé, actions/sélecteurs, routes, maquettes/composants/props et répartition. |
| CT-24 | Équipe et avancement | Binôme, trinôme sur dérogation ; travail individuel non autorisé à ce stade. Séance : document, app connectée, CRUD, Redux DevTools, commits des membres. |
| CT-25 | Soutenance | 15 minutes max : 2 problème, 6 démonstration, 2 bilan, 5 questions ; deux rôles, CRUD, refus, filtres URL copiée, KPI vérifié, serveur arrêté, F5 en ligne et time travel Redux ; chaque membre explique le code. |
| CT-26 | Bilan | Comptes composants/slices/thunks/sélecteurs/tests, longueur max, commits par personne, temps estimé, tâches difficiles/faciles, réflexion de 15 lignes ; code et URL déployée. |

## Traçabilité des choix validés

Voir [CT-01–CT-26 ↔ AT](../04-architecture/03-technology-traceability.md). Les obligations académiques ne sont ni réduites ni réputées satisfaites par la sélection technologique. Aucune implémentation ni test exécuté.

Architecture globale v0.13 : [AG-01–AG-12 et traçabilité](../04-architecture/09-architecture-traceability.md). Apache/PHP, monorepo, même origine et environnements isolés documentés ; CT-01–CT-26 inchangées. Aucun code ni test exécuté.

## Consolidation frontend v0.17
[FE-01–12 et CT](../04-architecture/frontend-design/06-traceabilite.md). CT-03 : deux CRUD conditionnels documentés (API-E85 et API-E93) ; preuve applicative attendue. CT-09 : sélecteur de critères URL + filtrage global serveur ; conformité pédagogique à confirmer. CT-15/20/21–26 non réputées satisfaites. Aucun test exécuté.



---

## Original file: `docs/02-requirements/04-acceptance-criteria.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/04-acceptance-criteria.md)

# Critères d'acceptation — v0.11

CA-01–46 : un CA par EF. Critères ENF/CT dans catalogues respectifs ; valeurs fictives, résultats attendus uniquement.

| Critère | Exigence | Condition |
| --- | --- | --- |
| CA-01 | EF-01 | Identifiants valides : session ouverte ; invalides ou compte désactivé : refus ; déconnexion : session invalidée. |
| CA-02 | EF-02 | Hors rôle/ressource refusé ; rôle unique ; personnel ne valide ni accord diagnostic ni devis pour client ; réceptionniste ne peut annuler après démarrage. |
| CA-03 | EF-03 | E-mail dupliqué refusé ; compte désactivé bloqué ; assignation de plusieurs rôles refusée. Gérant seul active/désactive client ou interne ; réactivation sans changement e-mail conserve preuve. |
| CA-04 | EF-04 | CRUD sous dépendances, historique et comptes liés protégés ; aucun rattachement historique ; fiche non liée non utilisable pour nouveau dossier. |
| CA-05 | EF-05 | Sans client associé : refus ; plusieurs appareils par client acceptés. |
| CA-06 | EF-06 | Compte propriétaire CLIENT actif vérifié obligatoire ; fiche ancienne non liée, compte non vérifié ou deuxième dossier actif : refus ; un appareil par dossier. |
| CA-07 | EF-07 | Les deux rôles peuvent affecter ; un non-technicien ou un rôle non autorisé est refusé. Deuxième technicien refusé, même avant travaux ; répétition sans doublon. |
| CA-08 | EF-08 | Les dossiers affectés sont visibles ; l'accès aux autres dossiers est refusé selon la matrice proposée. Seul le technicien unique actif accède aux opérations. |
| CA-09 | EF-09 | Sans accord numérique horodaté du propriétaire, diagnostic bloqué ; diagnostic réalisé avant devis. Deux investigations conservent un seul diagnostic logique. |
| CA-10 | EF-10 | Diagnostic 100 + pièces 350 + main-d'œuvre 150 = 600 MAD ; diagnostic compté une fois ; remises réservées gérant ; prix/quantités invalides refusés. Deuxième devis logique refusé. |
| CA-11 | EF-11 | Devis valide soumis, date d'expiration fixée et visible au client propriétaire. Modification directe après soumission refusée. |
| CA-12 | EF-12 | Client propriétaire vérifié décide sur version en vigueur soumise non expirée ; acceptation lance réservation, refus ne déclenche pas réparation. Deuxième décision sur même version refusée. À échéance exacte ou après fin explicite, décision refusée. |
| CA-13 | EF-13 | Ancienne version acceptée inchangée ; travaux concernés suspendus ; nouvelle version soumise et réacceptée ; réservations non sorties de l'ancienne libérées selon convention. Versions numérotées uniques dans un seul devis. Remplacement atomique dès création de nouvelle version ; échec conserve ancien état. |
| CA-14 | EF-14 | Sans accord, diagnostic, affectation ou pièces requises réservées/sorties pour le dossier, travaux concernés bloqués ; absence de pièces requises ne bloque pas. Planification et sortie ne fixent pas le début effectif ; toutes interventions ont même affectation. Réserve requise non valide bloque démarrage ; intervention terminée non rouverte. |
| CA-15 | EF-15 | Transitions interdites refusées ; date/auteur conservés ; annulation ne vaut pas restitution/clôture ni reprise. Annulation avant travaux NON_REALISE ou après début sans conclusion INTERROMPU ; préserver ECHEC établi. Fin avant travaux par gérant/réception ; après début refus hors CU-42. |
| CA-16 | EF-16 | Sans tests réussis, résultat succès interdit ; échec enregistré sans le déclarer réparé. INTERROMPU non compté comme échec établi. Tous tests requis validés, catalogue à confirmer ; reprise après terminaison nouvelle intervention. |
| CA-17 | EF-17 | Référence dupliquée refusée ; référence sans historique ni dépendance supprimable ; avec mouvements : refus de suppression définitive. |
| CA-18 | EF-18 | Physique 10 réservé 3, sortie 3 → physique 7 réservé 0 disponible 7 et consommé présumé 3 ; retour ou perte liés et tracés ; aucune double diminution. Sortie possible sur intervention planifiée sans démarrage. Sortie avec réserve non valide refusée. |
| CA-19 | EF-19 | Demande seule ne modifie pas physique ni réservé ; après acceptation et insuffisance dossier en attente. Relance automatique à détailler. |
| CA-20 | EF-20 | Seuil 5 : alerte si disponible ≤ 5 ; convention de seuil proposée. |
| CA-21 | EF-21 | 850 MAD dus : 850 espèces accepté une fois ; zéro, négatif, partiel, excédent, carte, virement et doublon refusés. Sans situation financière créée, paiement refusé. Montant rectifié concurrent recontrôlé avant paiement. |
| CA-22 | EF-22 | Gérant seul ; annulation fictive maintient dette, remboursement effectif intégral avec motif explicite de maintien/abandon ; original préservé, double correction refusée. |
| CA-23 | EF-23 | Tests validés et paiement complet si dû ; zéro dû sans paiement ; restitution datée et clôture ; dossier non modifiable directement. Absence de situation financière interdit restitution. Rectification concurrente recontrôlée ; tous tests requis validés. |
| CA-24 | EF-24 | Client vérifié lit ses ressources nouvelles uniquement ; anciens dossiers non rattachés ; autres clients refusés API/UI. |
| CA-25 | EF-25 | KPI égaux au calcul manuel ; échec restitué exclu du succès ; encaissement fictif exclu et remboursement réel déduit une seule fois, dette selon motif. INTERROMPU ni succès ni échec établi ; absence de montant exclue des dettes exigibles. |
| CA-26 | EF-26 | Les trois critères s'appliquent ensemble ; copie de l'URL et F5 restaurent les critères ; résultats dérivés par sélecteur. |
| CA-27 | EF-27 | Événements ordonnés, dates et responsables visibles selon permission. |
| CA-28 | EF-28 | Devis/reçu imprimables, montant MAD à deux décimales ; reçu après paiement ; document autorisé uniquement, pas de calcul TVA. |
| CA-29 | EF-29 | Destinataire autorisé reçoit la notification d'un événement prévu, sans fuite d'information. |
| CA-30 | EF-30 | L'export correspond au filtre et ne contient pas de données hors périmètre d'accès. |
| CA-31 | EF-31 | Compte CLIENT unique, e-mail vérifié avant espace, doublon refusé ; injection de rôle interne refusée ou neutralisée ; ancienne fiche jamais associée. Vérification compte inactif refusée. |
| CA-32 | EF-32 | Accord numérique à 100 puis tarif 120 : dossier garde 100 ; diagnostic réalisé puis refus : 100 dus ; diagnostic inclus une fois. Une seule facturation malgré investigations. |
| CA-33 | EF-33 | Dernier accepté 600, révision 850 refusée : frais autorisés total 450 admissibles, 650 bloqués ; sans devis accepté seul diagnostic réalisé accepté ; pièce retournée exclue, perte non automatiquement facturable. Barèmes et modalités détaillées restent ouverts, plafond et justification impératifs. Frais nets sans marge ; 90 min à 120 MAD/h = 180 MAD ; perte atelier non facturable. |
| CA-34 | EF-34 | Succès : total accepté ; refus/annulation/échec selon prestations autorisées, plafond dernier accepté ; sans accord devis, seul diagnostic réalisé accepté ; sans prestation due zéro. Avant finalisation aucune situation ; création atomique unique, y compris zéro. Gérant peut rectifier avant tout paiement historique et restitution/clôture avec preuves ; même situation, historique ancien/nouveau ; zéro/positif selon calcul admissible. Après paiement même corrigé refus. Base de calcul versionnée, arrondis par poste HALF_UP et dépassement du plafond bloquant. |
| CA-35 | EF-35 | Annulé/échoué/refusé non restituable tant que dette due non réglée ; zéro sans paiement ; résultat et date/auteur conservés. INTERROMPU restituable si conditions ; absence de montant finalisé bloquante. Fin explicite et rectification concurrente contrôlées. |
| CA-36 | EF-36 | Seul gérant modifie tarif ; catégorie possède tarif positif ; changement n'altère pas les accords déjà enregistrés. |
| CA-37 | EF-37 | Client vérifié propriétaire accepte montant depuis espace ; date/heure serveur et montant figés ; accord employé/tiers refusé, diagnostic bloqué si absent. |
| CA-38 | EF-38 | Physique 10, besoin 3 : réservé 3 disponible 7 ; si l'une des références manque aucune nouvelle réservation partielle, accord conservé. Durée configurable ; expiration/relance à spécifier ; aucune réserve partielle ni doublon. |
| CA-39 | EF-39 | Annulation/remplacement/clôture libère le non sorti ; abandon validé si inutile ; pas de mouvement physique ; nouvelle version exige accord. Réserve non valide inutilisable ; traitement du restant à détailler sans altérer physique/accord. |
| CA-40 | EF-40 | 10 unités à 100 + 10 à 120 : CUMP 110 MAD ; sortie à 110 conservée malgré nouvelle entrée ; retour valorisé au coût de sortie ; aucune variation CUMP à la réservation. CUMP à 6 décimales HALF_UP ; stock nul → CUMP zéro ; retour au coût historique ; ajustement négatif ne viole pas les réserves. |
| CA-41 | EF-41 | Durée par défaut 15 jours ; modification de configuration n'altère pas une échéance déjà fixée ; acceptation à/après expiration refusée selon convention d'instant ; devis accepté avant échéance demeure valide pour travaux convenus. À échéance exacte refus ; accord antérieur valide. |
| CA-42 | EF-42 | Réceptionniste ne peut appliquer une remise ; gérant autorisé ; total négatif refusé ; remise après acceptation requiert version et accord nouveaux. Remise fixe MAD hors diagnostic, montant ≤ sous-total réparation ; pas de seconde déduction des frais réels. Après soumission nouvelle version obligatoire. |
| CA-43 | EF-43 | 850 reçu puis remboursé 850 : net 0 ; dette 850 si maintenue ou 0 si abandon motivé ; annulation fictive maintient dette ; restitution historique inchangée. Historique rectifications consultable sans confusion avec remboursements. |
| CA-44 | EF-44 | Réceptionniste signale mais ne décide pas ; gérant décide ; sans fin autorisée reste ouvert ; restitution par gérant/réceptionniste, aucune disposition automatique. |
| CA-45 | EF-45 | Avant travaux gérant/réceptionniste autorisés ; après démarrage gérant seul ; après succès/clôture refus ; annulation conserve historique, libère réserve non sortie et prépare frais sans restitution/clôture. Après travaux sans conclusion, résultat INTERROMPU ; résultat établi préservé. Fin sans travaux ne contourne pas D24. |
| CA-46 | EF-46 | Sortie 4, retour 1, perte liée 1 : consommé présumé 2 ; retour augmente physique, perte liée ne le réduit pas à nouveau ; cumul >4 refusé ; aucune consommation séparée requise. |



---

## Original file: `docs/02-requirements/05-traceability-matrix.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/05-traceability-matrix.md)

# Matrice de traçabilité — v0.11

Couverture documentaire ; tests proposés, non exécutés. Les tests non nommés restent à spécifier.

## EF

| EF | Objectifs | RG / CT | Décisions | CA | Tests proposés |
| --- | --- | --- | --- | --- | --- |
| EF-01 | OBJ01 | RG03 | D02,D05 | CA-01 | T09, T10 |
| EF-02 | OBJ01, OBJ06, OBJ03 | RG02, RG04, RG58, RG63, RG66, RG72, RG80 | D02, D05, D14, D23, D24, D26, D31, D39 | CA-02 | T47, T86 |
| EF-03 | OBJ03 | RG01, RG03, RG58, RG80 | D02, D23, D39 | CA-03 | T47, T86 |
| EF-04 | OBJ01 | RG05, RG44, RG65 | D02, D20, D25 | CA-04 | À spécifier |
| EF-05 | OBJ01 | RG06 | D01 | CA-05 | À spécifier |
| EF-06 | OBJ01, OBJ02 | RG07, RG08, RG65 | D01, D25 | CA-06 | T11, T60 |
| EF-07 | OBJ03 | RG02, RG09, RG74 | D10, D33 | CA-07 | T28, T75, T76, T85 |
| EF-08 | OBJ03 | RG02, RG09, RG74 | D02, D33 | CA-08 | T75 |
| EF-09 | OBJ02 | RG10, RG49, RG66, RG73, RG74 | D07, D15, D26, D32, D33 | CA-09 | T34, T74, T85 |
| EF-10 | OBJ04, OBJ09 | RG14, RG15, RG16, RG41, RG55, RG56, RG75, RG79 | D07, D15, D22, D34, D38 | CA-10 | T12, T77 |
| EF-11 | OBJ04, OBJ07 | RG10, RG14, RG19, RG54, RG82 | D03, D21, D41 | CA-11 | T89 |
| EF-12 | OBJ07 | RG11, RG17, RG42, RG50, RG54, RG75, RG82 | D03, D05, D19, D21, D34, D41 | CA-12 | T44, T77, T91 |
| EF-13 | OBJ04, OBJ06 | RG11, RG18, RG19, RG51, RG54, RG55, RG75, RG76, RG82 | D09, D19, D21, D22, D34, D35, D41 | CA-13 | T07, T26, T45, T49, T77, T79, T89, T90 |
| EF-14 | OBJ02 | RG09, RG10, RG11, RG37, RG50, RG63, RG68, RG74, RG76, RG83, RG85, RG86 | D03, D09, D19, D21, D24, D28, D33, D35, D42, D44 | CA-14 | T01, T69, T75, T76, T78, T79, T85, T92, T97 |
| EF-15 | OBJ02 | RG34, RG35, RG36, RG46, RG63, RG64, RG76, RG78, RG81, RG83 | D02, D24, D35, D37, D40, D42 | CA-15 | T57, T78, T82, T83, T87, T88, T92 |
| EF-16 | OBJ02,OBJ07 | RG12, RG46, RG78, RG83, RG85, RG86 | D08, D37, D42, D44 | CA-16 | T08, T92, T99 |
| EF-17 | OBJ05 | RG20,RG26 | D04 | CA-17 | À spécifier |
| EF-18 | OBJ05 | RG21, RG22, RG23, RG24, RG42, RG52, RG53, RG70, RG71, RG76, RG85, RG86 | D04, D11, D19, D30, D35, D44 | CA-18 | T02, T13, T27, T42, T51, T66, T78, T97 |
| EF-19 | OBJ03, OBJ05 | RG37, RG42, RG50, RG85, RG86 | D04, D11, D19, D44 | CA-19 | T27 |
| EF-20 | OBJ05 | RG25, RG21 | D04, D19 | CA-20 | À spécifier |
| EF-21 | OBJ06 | RG27, RG28, RG29, RG30, RG31, RG45, RG59, RG60, RG77, RG84 | D06, D13, D17, D18, D36, D43 | CA-21 | T03, T04, T19, T38, T80, T95 |
| EF-22 | OBJ06 | RG33, RG60, RG61, RG69 | D06, D13, D18, D29 | CA-22 | T39, T40, T64, T65 |
| EF-23 | OBJ02, OBJ06 | RG12, RG13, RG32, RG38, RG59, RG77, RG84, RG85, RG86 | D06, D17, D36, D43, D44 | CA-23 | T05, T20, T36, T99 |
| EF-24 | OBJ07 | RG04, RG17, RG44, RG57, RG58 | D05, D20, D23 | CA-24 | T06 |
| EF-25 | OBJ08 | RG46, CT-17, RG61, RG69, RG77, RG78 | D08, D18, D29, D36, D37 | CA-25 | T18, T31, T64, T82 |
| EF-26 | OBJ09 | CT-08,CT-09,CT-18 | D02 | CA-26 | T14, T15 |
| EF-27 | OBJ02,OBJ05 | RG24,RG36,RG42 | D11 | CA-27 | À spécifier |
| EF-28 | OBJ07, OBJ09 | RG15, RG30, RG56 | D13, D22 | CA-28 | T48 |
| EF-29 | OBJ07 | RG04 | D05 | CA-29 | À spécifier |
| EF-30 | OBJ08,OBJ09 | RG02 | D02 | CA-30 | À spécifier |
| EF-31 | OBJ01, OBJ07 | RG01, RG43, RG44, RG57, RG58, RG80 | D12, D20, D23, D39 | CA-31 | T21, T22, T46, T86 |
| EF-32 | OBJ04, OBJ06 | RG15, RG39, RG41, RG49, RG66, RG73 | D07, D15, D26, D32 | CA-32 | T23, T33, T74 |
| EF-33 | OBJ04, OBJ06 | RG40, RG41, RG47, RG53, RG67, RG70, RG71, RG79 | D08, D16, D19, D27, D30, D38 | CA-33 | T24, T25, T35, T55, T62, T63, T71, T84 |
| EF-34 | OBJ04, OBJ06, OBJ09 | RG15, RG30, RG39, RG40, RG41, RG47, RG55, RG56, RG59, RG64, RG67, RG77, RG78, RG79, RG81, RG84, RG87 | D06, D07, D08, D15, D16, D17, D22, D24, D27, D36, D37, D38, D40, D43, D45 | CA-34 | T24, T35, T55, T62, T63, T72, T80, T81, T87, T93, T94, T95, T96, T100 |
| EF-35 | OBJ02, OBJ06, OBJ07 | RG13, RG35, RG38, RG39, RG40, RG46, RG48, RG59, RG64, RG72, RG77, RG78, RG81, RG84 | D07, D08, D17, D24, D31, D36, D37, D40, D43 | CA-35 | T31, T36, T37, T68, T73, T80, T81, T82, T87, T95 |
| EF-36 | OBJ04 | RG39, RG49 | D15 | CA-36 | T33 |
| EF-37 | OBJ04 | RG10, RG39, RG49, RG66 | D15, D26 | CA-37 | T23, T34, T61, T70 |
| EF-38 | OBJ05 | RG21, RG22, RG42, RG50, RG68, RG85, RG86 | D19, D28, D44 | CA-38 | T02, T13, T27, T29, T50, T97, T98 |
| EF-39 | OBJ05 | RG51, RG64, RG72, RG81, RG82, RG85, RG86 | D19, D21, D24, D31, D40, D41, D44 | CA-39 | T41, T49, T57, T87, T90, T97 |
| EF-40 | OBJ05 | RG53, RG52, RG79, RG87 | D19, D38, D45 | CA-40 | T43, T53, T84, T100 |
| EF-41 | OBJ04 | RG54, RG19, RG82 | D21, D41 | CA-41 | T44, T56, T91 |
| EF-42 | OBJ04, OBJ06 | RG55, RG18, RG79, RG82, RG87 | D22, D21, D38, D41, D45 | CA-42 | T45, T84, T89, T100 |
| EF-43 | OBJ06 | RG33, RG60, RG61, RG31, RG69, RG84 | D18, D06, D29, D43 | CA-43 | T39, T40, T54, T64, T65, T93, T94, T96 |
| EF-44 | OBJ02 | RG62, RG35, RG72 | D17, D31 | CA-44 | T52, T68 |
| EF-45 | OBJ02, OBJ03, OBJ06 | RG13, RG34, RG35, RG36, RG48, RG51, RG63, RG64, RG78, RG81 | D24, D27, D37, D40 | CA-45 | T57, T58, T59, T69, T72, T73, T82, T83, T88 |
| EF-46 | OBJ05, OBJ06 | RG23, RG41, RG52, RG53, RG70, RG71, RG76 | D30, D19, D35 | CA-46 | T42, T55, T66, T67, T71, T79 |

## ENF

| ENF | Sources | Critère | Tests proposés |
| --- | --- | --- | --- |
| ENF-01 | D05,D12,D14; RG01 | Hash sécurisé côté serveur ; aucun mot de passe en clair dans la base, les réponses ou logs. | À spécifier |
| ENF-02 | D23,D24,D26,D31; RG02,RG58,RG63,RG66,RG72 | Réceptionniste ne peut annuler après démarrage ni décider abandon ; aucun personnel ne valide accord client. | T47, T58 |
| ENF-03 | D05,D20,D23; RG04,RG44,RG58 | Deux comptes ne voient pas leurs données mutuelles ; gestionnaire stock voit uniquement données nécessaires aux pièces. | T06 |
| ENF-04 | D14; R05 | HTTPS en ligne ; aucun secret serveur dans le bundle ni dans Git. | À spécifier |
| ENF-05 | D14; RG16,RG22,RG30 | Payload invalide rejeté sans écriture partielle ; message exploitable. | À spécifier |
| ENF-06 | OBJ09; R07 | Objectif proposé : p95 < 2 s sur parcours principaux, avec environnement, réseau et jeu de données documentés. | À spécifier |
| ENF-07 | OBJ09; CT-18 | Jeu proposé de 1 000 dossiers : recherche et filtres corrects ; vérifier la stratégie de pagination sans filtrage incomplet. | À spécifier |
| ENF-08 | CT-16; R07 | Serveur arrêté : erreur explicite et nouvelle tentative possible, aucune confirmation fictive. | T16 |
| ENF-09 | OBJ01; D14 | Après F5 et redémarrage applicatif, les données persistées restent disponibles. | À spécifier |
| ENF-10 | OBJ07; CT-12 | Tests aux largeurs proposées 360, 768, 1440 px sans débordement global. | À spécifier |
| ENF-11 | CT-16 | Les quatre états sont déclenchables sur chaque écran chargeant des données. | T16 |
| ENF-12 | CT-04; RG11,RG22,RG30 | Au moins trois refus métier distincts démontrables avec message compréhensible. | À spécifier |
| ENF-13 | OBJ07 | Labels associés aux champs, focus visible et contrôles utilisables au clavier. | À spécifier |
| ENF-14 | OBJ07; CT-12 | Revue des formulaires, boutons, tableaux et statuts selon charte validée. | À spécifier |
| ENF-15 | RG06,RG07,RG14,RG27; D14 | Création d'un dossier, devis ou paiement lié à une entité inexistante refusée. | À spécifier |
| ENF-16 | D19, D24, D28, D29, D30, D33, D36, D41, D43, D44; RG21, RG50, RG64, RG68, RG69, RG71, RG74, RG77, RG82, RG84, RG85, RG86 | Échec d'une référence ou écriture liée : rollback complet de l'opération ; aucune réservation partielle ni correction orpheline. Affectation initiale et première finalisation atomiques, sans doublon. Remplacement et rectification atomiques ; relance complète atomique. | T32, T50, T81, T90, T98 |
| ENF-17 | D15, D16, D19, D22, D27, D29, D38; RG15, RG40, RG53, RG67, RG69, RG79 | Calcul exact, frais réels plafonnés, diagnostic unique ; remboursement net/dette exacts et arrondis documentés. Précision CUMP et mode d'arrondi non fixés ; spécifier avant implémentation. | T43, T84 |
| ENF-18 | D24, D26, D29, D30, D31, D32, D35, D37, D39, D40, D43; RG24, RG36, RG49, RG64, RG66, RG69, RG71, RG72, RG73, RG76, RG78, RG80, RG81, RG84 | Date/heure serveur, auteurs, motifs, montant historique et liens préservés ; décision de dette vérifiable. Investigations, interventions et résultat INTERROMPU traçables. Rectification trace ancien/nouveau, auteur, date, motif et preuves ; activation/désactivation et fin explicite tracées. | T74, T93 |
| ENF-19 | D14; R07 | Restaurer une sauvegarde sur environnement de test et vérifier les données. | À spécifier |
| ENF-20 | CT-05,CT-09 | Responsabilités des modules et slices identifiables en revue. | À spécifier |
| ENF-21 | CT-14 | Deux hooks personnalisés utilisés chacun deux fois au minimum. | À spécifier |
| ENF-22 | CT-15 | Au moins six tests passent ; couvrir les refus critiques en priorité. | À spécifier |
| ENF-23 | OBJ07 | Parcours principaux validés sur Chrome, Firefox et Edge (cible proposée). | À spécifier |
| ENF-24 | CT-22 | Installation et lancement réussis en suivant uniquement le README. | À spécifier |
| ENF-25 | D12,D20,D23; RG43,RG57 | Rôle injecté refusé ou neutralisé ; rôle client unique, limite de tentatives à définir. | T21 |
| ENF-26 | D24, D28, D29, D30, D33, D36, D41, D43, D44; RG22, RG31, RG63, RG68, RG69, RG70, RG74, RG77, RG82, RG84, RG85, RG86 | Une seule réservation/encaissement/correction concurrente admissible ; annulation et démarrage concurrents recontrôlés atomiquement. Deux affectations ou finalisations concurrentes ne créent qu'une instance. Conflits remplacement/décision, rectification/paiement/restitution et relances recontrôlés. | T29, T30, T51, T69, T76, T81, T90, T95, T98 |
| ENF-27 | D09,D21; RG18,RG19,RG54 | Accepté immuable ; version obsolète/expirée non acceptable ; historique préservé. | T26, T56 |
| ENF-28 | D20,D25; RG44,RG57,RG65 | Compte non vérifié ou ancienne fiche non liée refusés à la création de dossier même par employé. | T22, T60 |
| ENF-29 | D19,D28,D30; RG21,RG22,RG68,RG70,RG71 | 0 ≤ réservé ≤ physique ; disponible = physique − réservé ; retours + pertes liées ≤ sortie ; aucun double décrément. | T41, T42, T66, T67 |
| ENF-30 | D18,D29; RG33,RG60,RG61,RG69 | Original préservé, correction unique ; net et dette cohérents, clôture technique intacte. | T39, T40, T54, T64 |
| ENF-31 | D21; RG54 | Un changement d'horloge navigateur ne permet pas d'accepter un devis expiré ; date et fuseau de référence documentés. | T44 |
| ENF-32 | D20; RG43,RG57 | Lien à durée limitée, usage unique, associé au compte ; aucun accès métier avant vérification ; durée à fixer. | T46 |
| ENF-33 | D26; RG49,RG66 | Accord attribué au client propriétaire vérifié, horodatage serveur et montant historique immuables ; acteur tiers ou falsification refusés. | T61, T70 |
| ENF-34 | D24, D29, D31, D35, D36, D37, D40, D42, D43, D45; RG13, RG35, RG46, RG64, RG69, RG72, RG76, RG77, RG78, RG81, RG83, RG84, RG87 | Annulation ne marque pas restitué ; correction post-clôture n'altère pas résultat technique ni restitution ; transitions concurrentes revalidées. Absence de situation distincte de zéro ; interruption distincte d'échec ; planification distincte du démarrage. Fin sans travaux distincte d'annulation après début ; intervention terminée non rouverte ; montant rectifiable uniquement avant historique paiement/remise. | T59, T65, T69, T80 |

## Traçabilité inverse : décisions

| Décision | EF | ENF |
| --- | --- | --- |
| D01 | EF-05, EF-06 | — |
| D02 | EF-01, EF-02, EF-03, EF-04, EF-08, EF-15, EF-26, EF-30 | — |
| D03 | EF-11, EF-12, EF-14 | — |
| D04 | EF-17, EF-18, EF-19, EF-20 | — |
| D05 | EF-01, EF-02, EF-12, EF-24, EF-29 | ENF-01, ENF-03 |
| D06 | EF-21, EF-22, EF-23, EF-34, EF-43 | — |
| D07 | EF-09, EF-10, EF-32, EF-34, EF-35 | — |
| D08 | EF-16, EF-25, EF-33, EF-34, EF-35 | — |
| D09 | EF-13, EF-14 | ENF-27 |
| D10 | EF-07 | — |
| D11 | EF-18, EF-19, EF-27 | — |
| D12 | EF-31 | ENF-01, ENF-25 |
| D13 | EF-21, EF-22, EF-28 | — |
| D14 | EF-02 | ENF-01, ENF-04, ENF-05, ENF-09, ENF-15, ENF-19 |
| D15 | EF-09, EF-10, EF-32, EF-34, EF-36, EF-37 | ENF-17 |
| D16 | EF-33, EF-34 | ENF-17 |
| D17 | EF-21, EF-23, EF-34, EF-35, EF-44 | — |
| D18 | EF-21, EF-22, EF-25, EF-43 | ENF-30 |
| D19 | EF-12, EF-13, EF-14, EF-18, EF-19, EF-20, EF-33, EF-38, EF-39, EF-40, EF-46 | ENF-16, ENF-17, ENF-29 |
| D20 | EF-04, EF-24, EF-31 | ENF-03, ENF-25, ENF-28, ENF-32 |
| D21 | EF-11, EF-12, EF-13, EF-14, EF-39, EF-41, EF-42 | ENF-27, ENF-31 |
| D22 | EF-10, EF-13, EF-28, EF-34, EF-42 | ENF-17 |
| D23 | EF-02, EF-03, EF-24, EF-31 | ENF-02, ENF-03, ENF-25 |
| D24 | EF-02, EF-14, EF-15, EF-34, EF-35, EF-39, EF-45 | ENF-02, ENF-16, ENF-18, ENF-26, ENF-34 |
| D25 | EF-04, EF-06 | ENF-28 |
| D26 | EF-02, EF-09, EF-32, EF-37 | ENF-02, ENF-18, ENF-33 |
| D27 | EF-33, EF-34, EF-45 | ENF-17 |
| D28 | EF-14, EF-38 | ENF-16, ENF-26, ENF-29 |
| D29 | EF-22, EF-25, EF-43 | ENF-16, ENF-17, ENF-18, ENF-26, ENF-30, ENF-34 |
| D30 | EF-18, EF-33, EF-46 | ENF-16, ENF-18, ENF-26, ENF-29 |
| D31 | EF-02, EF-35, EF-39, EF-44 | ENF-02, ENF-18, ENF-34 |
| D32 | EF-09, EF-32 | ENF-18 |
| D33 | EF-07, EF-08, EF-09, EF-14 | ENF-16, ENF-26 |
| D34 | EF-10, EF-12, EF-13 | — |
| D35 | EF-13, EF-14, EF-15, EF-18, EF-46 | ENF-18, ENF-34 |
| D36 | EF-21, EF-23, EF-25, EF-34, EF-35 | ENF-16, ENF-26, ENF-34 |
| D37 | EF-15, EF-16, EF-25, EF-34, EF-35, EF-45 | ENF-18, ENF-34 |
| D38 | EF-10, EF-33, EF-34, EF-40, EF-42 | ENF-17 |
| D39 | EF-02, EF-03, EF-31 | ENF-18 |
| D40 | EF-15, EF-34, EF-35, EF-39, EF-45 | ENF-18, ENF-34 |
| D41 | EF-11, EF-12, EF-13, EF-39, EF-41, EF-42 | ENF-16, ENF-26 |
| D42 | EF-14, EF-15, EF-16 | ENF-34 |
| D43 | EF-21, EF-23, EF-34, EF-35, EF-43 | ENF-16, ENF-18, ENF-26, ENF-34 |
| D44 | EF-14, EF-16, EF-18, EF-19, EF-23, EF-38, EF-39 | ENF-16, ENF-26 |
| D45 | EF-34, EF-40, EF-42 | ENF-34 |

## Traçabilité inverse : RG

| RG | EF |
| --- | --- |
| RG01 | EF-03, EF-31 |
| RG02 | EF-02, EF-07, EF-08, EF-30 |
| RG03 | EF-01, EF-03 |
| RG04 | EF-02, EF-24, EF-29 |
| RG05 | EF-04 |
| RG06 | EF-05 |
| RG07 | EF-06 |
| RG08 | EF-06 |
| RG09 | EF-07, EF-08, EF-14 |
| RG10 | EF-09, EF-11, EF-14, EF-37 |
| RG11 | EF-12, EF-13, EF-14 |
| RG12 | EF-16, EF-23 |
| RG13 | EF-23, EF-35, EF-45 |
| RG14 | EF-10, EF-11 |
| RG15 | EF-10, EF-28, EF-32, EF-34 |
| RG16 | EF-10 |
| RG17 | EF-12, EF-24 |
| RG18 | EF-13, EF-42 |
| RG19 | EF-11, EF-13, EF-41 |
| RG20 | EF-17 |
| RG21 | EF-18, EF-20, EF-38 |
| RG22 | EF-18, EF-38 |
| RG23 | EF-18, EF-46 |
| RG24 | EF-18, EF-27 |
| RG25 | EF-20 |
| RG26 | EF-17 |
| RG27 | EF-21 |
| RG28 | EF-21 |
| RG29 | EF-21 |
| RG30 | EF-21, EF-28, EF-34 |
| RG31 | EF-21, EF-43 |
| RG32 | EF-23 |
| RG33 | EF-22, EF-43 |
| RG34 | EF-15, EF-45 |
| RG35 | EF-15, EF-35, EF-44, EF-45 |
| RG36 | EF-15, EF-27, EF-45 |
| RG37 | EF-14, EF-19 |
| RG38 | EF-23, EF-35 |
| RG39 | EF-32, EF-34, EF-35, EF-36, EF-37 |
| RG40 | EF-33, EF-34, EF-35 |
| RG41 | EF-10, EF-32, EF-33, EF-34, EF-46 |
| RG42 | EF-12, EF-18, EF-19, EF-27, EF-38 |
| RG43 | EF-31 |
| RG44 | EF-04, EF-24, EF-31 |
| RG45 | EF-21 |
| RG46 | EF-15, EF-16, EF-25, EF-35 |
| RG47 | EF-33, EF-34 |
| RG48 | EF-35, EF-45 |
| RG49 | EF-09, EF-32, EF-36, EF-37 |
| RG50 | EF-12, EF-14, EF-19, EF-38 |
| RG51 | EF-13, EF-39, EF-45 |
| RG52 | EF-18, EF-40, EF-46 |
| RG53 | EF-18, EF-33, EF-40, EF-46 |
| RG54 | EF-11, EF-12, EF-13, EF-41 |
| RG55 | EF-10, EF-13, EF-34, EF-42 |
| RG56 | EF-10, EF-28, EF-34 |
| RG57 | EF-24, EF-31 |
| RG58 | EF-02, EF-03, EF-24, EF-31 |
| RG59 | EF-21, EF-23, EF-34, EF-35 |
| RG60 | EF-21, EF-22, EF-43 |
| RG61 | EF-22, EF-25, EF-43 |
| RG62 | EF-44 |
| RG63 | EF-02, EF-14, EF-15, EF-45 |
| RG64 | EF-15, EF-34, EF-35, EF-39, EF-45 |
| RG65 | EF-04, EF-06 |
| RG66 | EF-02, EF-09, EF-32, EF-37 |
| RG67 | EF-33, EF-34 |
| RG68 | EF-14, EF-38 |
| RG69 | EF-22, EF-25, EF-43 |
| RG70 | EF-18, EF-33, EF-46 |
| RG71 | EF-18, EF-33, EF-46 |
| RG72 | EF-02, EF-35, EF-39, EF-44 |
| RG73 | EF-09, EF-32 |
| RG74 | EF-07, EF-08, EF-09, EF-14 |
| RG75 | EF-10, EF-12, EF-13 |
| RG76 | EF-13, EF-14, EF-15, EF-18, EF-46 |
| RG77 | EF-21, EF-23, EF-25, EF-34, EF-35 |
| RG78 | EF-15, EF-16, EF-25, EF-34, EF-35, EF-45 |
| RG79 | EF-10, EF-33, EF-34, EF-40, EF-42 |
| RG80 | EF-02, EF-03, EF-31 |
| RG81 | EF-15, EF-34, EF-35, EF-39, EF-45 |
| RG82 | EF-11, EF-12, EF-13, EF-39, EF-41, EF-42 |
| RG83 | EF-14, EF-15, EF-16 |
| RG84 | EF-21, EF-23, EF-34, EF-35, EF-43 |
| RG85 | EF-14, EF-16, EF-18, EF-19, EF-23, EF-38, EF-39 |
| RG86 | EF-14, EF-16, EF-18, EF-19, EF-23, EF-38, EF-39 |
| RG87 | EF-34, EF-40, EF-42 |

## Traçabilité inverse : objectifs

| Objectif | EF |
| --- | --- |
| OBJ01 | EF-01, EF-02, EF-04, EF-05, EF-06, EF-31 |
| OBJ02 | EF-06, EF-09, EF-14, EF-15, EF-16, EF-23, EF-27, EF-35, EF-44, EF-45 |
| OBJ03 | EF-02, EF-03, EF-07, EF-08, EF-19, EF-45 |
| OBJ04 | EF-10, EF-11, EF-13, EF-32, EF-33, EF-34, EF-36, EF-37, EF-41, EF-42 |
| OBJ05 | EF-17, EF-18, EF-19, EF-20, EF-27, EF-38, EF-39, EF-40, EF-46 |
| OBJ06 | EF-02, EF-13, EF-21, EF-22, EF-23, EF-32, EF-33, EF-34, EF-35, EF-42, EF-43, EF-45, EF-46 |
| OBJ07 | EF-11, EF-12, EF-16, EF-24, EF-28, EF-29, EF-31, EF-35 |
| OBJ08 | EF-25, EF-30 |
| OBJ09 | EF-10, EF-26, EF-28, EF-30, EF-34 |

## Contraintes académiques

| CT | Vérification |
| --- | --- |
| CT-01 | D14 sélectionne Laravel parmi les deux options autorisées ; vérifier la communication front-end/API. |
| CT-02 | Au moins quatre entités reliées par des relations métier. |
| CT-03 | Au moins deux entités avec CRUD complet ; candidats clients et pièces. |
| CT-04 | Au moins trois opérations refusées avec message clair. |
| CT-05 | configureStore ; createSlice par domaine. |
| CT-06 | createAsyncThunk et pending, fulfilled, rejected. |
| CT-07 | Provider, useSelector, useDispatch. |
| CT-08 | Sélecteurs hors composants ; au moins un createSelector mémorisé. |
| CT-09 | Recherche et filtres via sélecteur ; aucune liste filtrée dans le store. |
| CT-10 | Au moins six routes avec Routes et Route element. |
| CT-11 | Paramétrée useParams, protégée, imbriquée Outlet et 404 path=*. |
| CT-12 | Bootstrap ou react-bootstrap. |
| CT-13 | Au moins une transition ou keyframes et assets importés de src/assets. |
| CT-14 | Au moins deux hooks, chacun utilisé au moins deux fois. |
| CT-15 | Au moins six tests réussis. |
| CT-16 | Chargement, erreur, vide et rempli sur chaque écran chargé. |
| CT-17 | Au moins quatre indicateurs chiffrés calculés. |
| CT-18 | Recherche + deux filtres combinables dans l'URL. |
| CT-19 | Au moins deux rôles distincts ; cinq retenus par D02/D05. |
| CT-20 | En ligne et F5 sur route interne. |
| CT-21 | Au moins vingt commits lisibles répartis sur toute la période. |
| CT-22 | Projet en trois lignes, trois captures, prérequis/installation/lancement serveur et app, comptes de test, réalisé/non réalisé, bugs, architecture et répartition. |
| CT-23 | 3–6 pages : problème/utilisateurs, trois règles, hors périmètre, données, état global JS commenté, tableau Redux/local/calculé, actions/sélecteurs, routes, maquettes/composants/props et répartition. |
| CT-24 | Binôme, trinôme sur dérogation ; travail individuel non autorisé à ce stade. Séance : document, app connectée, CRUD, Redux DevTools, commits des membres. |
| CT-25 | 15 minutes max : 2 problème, 6 démonstration, 2 bilan, 5 questions ; deux rôles, CRUD, refus, filtres URL copiée, KPI vérifié, serveur arrêté, F5 en ligne et time travel Redux ; chaque membre explique le code. |
| CT-26 | Comptes composants/slices/thunks/sélecteurs/tests, longueur max, commits par personne, temps estimé, tâches difficiles/faciles, réflexion de 15 lignes ; code et URL déployée. |

## Choix technologiques v0.12

[AT-01–AT-16 ↔ D/RG/EF/ENF/CT/tests et CT-01–26](../04-architecture/03-technology-traceability.md). Liaisons de contribution documentaire ; aucune exigence ni aucun scénario métier ajouté/modifié. Les 87 RG restent reliées aux EF ; les preuves de réalisation restent à produire.

## Architecture globale v0.13

[AG-01–AG-12 ↔ D/AT/ENF/CT/tests et modèles](../04-architecture/09-architecture-traceability.md). Apache + PHP validé (AG-08), topologie adaptée ; référentiel métier et technologique inchangé. Liaisons de conception, aucune preuve de tests exécutés.

## Conception relationnelle v0.14

[BD-01–BD-12 ↔ décisions, CI/RG et tests](../04-architecture/database-design/07-database-traceability.md) ; 64 AS référencées, 31 tables dont journal technique générique, 17 énumérations préservées. D38 tailles DECIMAL ouvertes ; DATETIME(6) UTC validé. Aucun changement des exigences ou modèles métier, aucune preuve d'exécution.

## Consolidation v0.15 — architecture backend et D38

[BK-01–10 et D38-A–F](../04-architecture/backend-design/07-traceabilite-et-validation.md) sont validés. Les mentions historiques de report de D38 sont désormais résolues pour les choix A–F : DECIMAL(15,2) MAD, DECIMAL(19,6) coûts, Brick Math HALF_UP, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge et base calcul versionnée. D27/D43 inchangés. Les modalités résiduelles restent ouvertes ; aucun nouveau modèle métier, aucun test exécuté.

## Contrat API REST v0.16

[API-01–12 et traçabilité des 92 opérations, 42 CU, EF, TX, permissions et tests](../04-architecture/api-design/04-traceabilite.md). Les 17 énumérations, identifiants, règles métier et priorités sont conservés. Aucun test contractuel HTTP exécuté.

## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../04-architecture/frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.



---

## Original file: `docs/02-requirements/06-test-plan.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/06-test-plan.md)

# Plan de validation — v0.11

100 scénarios proposés, aucun exécuté. T01–73 conservés/actualisés, T74–85 conservés ; T86–100 nouveaux. T84 inclut une revue documentaire et les vecteurs complémentaires D38-A–F v0.15 ; aucun test exécuté.

| Test | Exigences | Scénario | Résultat attendu |
| --- | --- | --- | --- |
| T01 | EF-14 | Devis non accepté, tentative de réparation. | Refus, état inchangé. |
| T02 | EF-18, EF-38 | Stock physique 3, demande de réserver ou sortir 5. | Refus, aucune variation ni mouvement. |
| T03 | EF-21 | 850 DH dus, paiement 500. | Refus du paiement partiel. |
| T04 | EF-21 | Dossier déjà payé, nouveau paiement. | Refus du doublon. |
| T05 | EF-23 | Appareil réparé, tests validés, non payé. | Refus de restitution. |
| T06 | EF-24, ENF-03 | Client A demande le dossier du client B via API. | Refus sans fuite de données. |
| T07 | EF-13 | Modifier directement un devis accepté. | Refus, version initiale inchangée. |
| T08 | EF-16 | Déclarer succès sans tests validés. | Refus. |
| T09 | EF-01 | Identifiants valides. | Connexion réussie. |
| T10 | EF-01 | Compte désactivé. | Connexion refusée. |
| T11 | EF-06 | Client propriétaire vérifié, deux dossiers actifs pour même appareil. | Deuxième création refusée. |
| T12 | EF-10 | Diagnostic 100, pièces 350, main-d'œuvre 150. | 600 MAD, diagnostic inclus une seule fois. |
| T13 | EF-18, EF-38 | Physique 10, réserve 3, sortie effective 3. | Physique 7, réservé 0, disponible 7 ; mouvement tracé. |
| T14 | EF-26 | Recherche + statut + technicien. | Intersection exacte des critères. |
| T15 | EF-26 | Copier l'URL filtrée et actualiser. | Filtres et résultat restaurés. |
| T16 | ENF-08, ENF-11 | Serveur coupé. | Erreur, nouvelle tentative ; pas de faux succès. |
| T17 | CT-20 | F5 sur route interne déployée. | Route accessible. |
| T18 | EF-25 | Jeu connu de dossiers/paiements. | KPI égaux au calcul manuel. |
| T19 | EF-21 | 850 MAD dus, paiement unique de 850 en espèces sur place. | Paiement enregistré. |
| T20 | EF-23 | Tests validés, paiement intégral confirmé. | Restitution et clôture tracées. |
| T21 | EF-31, ENF-25 | Inscription avec rôle interne injecté. | Refus ou compte client seul. |
| T22 | EF-31, ENF-28 | Nouveau compte vérifié avec coordonnées d'une ancienne fiche ; e-mail de compte déjà pris testé séparément. | Aucun rattachement ; e-mail de compte dupliqué refusé. |
| T23 | EF-32, EF-37 | Client propriétaire vérifié accepte numériquement 100, diagnostic réalisé, devis refusé. | 100 MAD dus ; accord horodaté conservé. |
| T24 | EF-33, EF-34 | Échec, diagnostic 100 + frais réels autorisés 150, devis 850. | 250 MAD ; aucun double comptage. |
| T25 | EF-33 | Ajouter des frais fictifs/non justifiés. | Refus. |
| T26 | EF-13, ENF-27 | Nouvelle version après acceptation, tentative de reprise avant réacceptation. | Refus, ancienne version conservée. |
| T27 | EF-18, EF-19, EF-38 | Acceptation puis demande sans sortie ; 3 pièces nécessaires sur stock 10. | Physique 10, réservé 3, disponible 7. |
| T28 | EF-07 | Gérant et réceptionniste affectent chacun sur un dossier différent non affecté ; client tente d'affecter. | Deux premiers autorisés, client refusé. |
| T29 | ENF-26, EF-38 | Deux réservations concurrentes pour dernière unité. | Une seule réussit ; physique 1, réservé 1, disponible 0. |
| T30 | ENF-26 | Deux paiements intégraux concurrents. | Un seul paiement valide. |
| T31 | EF-35, EF-25 | Échec restitué après règlement intégral. | Clôturé, résultat échec conservé, KPI succès inchangé. |
| T32 | ENF-16 | Échec simulé après écriture d'un mouvement mais avant mise à jour du stock. | Rollback complet. |
| T33 | EF-36, EF-32 | Tarif 100 accepté, gérant change à 120. | Dossier conserve 100. |
| T34 | EF-37, EF-09 | Diagnostic lancé sans accord numérique préalable. | Refus. |
| T35 | EF-33, EF-34 | Diagnostic et frais justifiés total 900, plafond accepté 850. | Finalisation bloquée jusqu'à montant conforme ; pas de facturation 900. |
| T36 | EF-35, EF-23 | Montant nul, conditions techniques applicables satisfaites. | Restitution sans paiement ; transaction 0 refusée. |
| T37 | EF-35 | Refus après diagnostic, 100 dus, non payé. | Restitution bloquée. |
| T38 | EF-21 | Paiement carte ou virement. | Refus même si montant exact. |
| T39 | EF-22, EF-43, ENF-30 | Réceptionniste tente annulation paiement ; gérant corrige encaissement fictif. | Premier refus ; dette maintenue, correction tracée. |
| T40 | EF-22, EF-43, ENF-30 | Gérant rembourse réellement 850 en espèces avec décision dette maintenue, puis seconde correction. | Remboursement unique, net 0, dette 850, second refus. |
| T41 | EF-39, ENF-29 | Annuler une réservation restante de 3 sur physique 10. | Physique 10, réservé 0, disponible 10. |
| T42 | EF-18, EF-46, ENF-29 | Retour 1 pièce inutilisée d'une sortie 3. | Physique +1, présumé consommé 2, retour lié ; excédent refusé. |
| T43 | EF-40, ENF-17 | Entrée 10 à 120 sur 10 à 100. | CUMP 110 ; coût historique de sortie conservé. |
| T44 | EF-41, EF-12, ENF-31 | Devis non accepté après échéance ; horloge navigateur modifiée. | Acceptation refusée côté serveur. |
| T45 | EF-42, EF-13 | Réceptionniste applique remise ; gérant change remise après accord. | Premier refus ; nouvelle version et accord requis. |
| T46 | EF-31, ENF-32 | Compte créé mais e-mail non confirmé ; lien expiré ou réutilisé. | Accès métier bloqué ; lien invalide refusé. |
| T47 | EF-02, EF-03, ENF-02 | Attribution de deux rôles ou accès technicien à dossier non affecté. | Refus. |
| T48 | EF-28 | Imprimer devis 600 MAD et reçu après paiement. | Montants exacts à deux décimales, pas de calcul TVA, accès autorisé seulement. |
| T49 | EF-39, EF-13 | Remplacer devis accepté avec 3 pièces réservées non sorties. | Ancienne réserve libérée, nouvelle seulement après acceptation. |
| T50 | EF-38, ENF-16 | Devis accepté requiert deux références, une insuffisante. | Aucune nouvelle réserve partielle, attente, accord conservé. |
| T51 | EF-18, ENF-26 | Deux sorties concurrentes sur une seule unité réservée au dossier. | Une seule réussit, invariants préservés. |
| T52 | EF-44 | Réceptionniste signale abandon, tente de décider ; aucune décision gérant. | Décision refusée ; reste ouvert, aucune disposition automatique. |
| T53 | EF-40 | Retour d'une pièce non consommée après variation du CUMP. | Retour au coût historique de sortie, recalcul CUMP cohérent. |
| T54 | EF-43, ENF-30 | Deux remboursements simultanés sur le même encaissement. | Un seul valide, dette et encaissement net cohérents. |
| T55 | EF-33, EF-34, EF-46 | Frais de pièce retournée proposés dans facture d'échec. | Ligne refusée ; diagnostic non doublé. |
| T56 | EF-41, ENF-27 | Devis accepté avant échéance, délai dépassé pendant travaux convenus. | Acceptation reste valide ; pas d'expiration rétroactive. |
| T57 | EF-45, EF-15, EF-39 | Réceptionniste annule avant travaux avec réserve non sortie. | Annulé, réserve libérée, physique inchangé, pas de restitution/clôture. |
| T58 | EF-45, ENF-02 | Réceptionniste tente annuler après démarrage puis gérant annule. | Réceptionniste refusé, gérant autorisé ; frais conservés. |
| T59 | EF-45, ENF-34 | Annulation après succès ou clôture ; tentative de reprise d'un annulé. | Refus des trois actions, états inchangés. |
| T60 | EF-06, ENF-28 | Créer dossier avec client non vérifié, ancienne fiche sans compte ou compte désactivé. | Refus dans chaque cas ; client actif vérifié autorisé sous autres conditions. |
| T61 | EF-37, ENF-33 | Personnel ou autre client tente valider accord ; propriétaire confirme. | Premiers refus ; accord propriétaire daté serveur et montant figé. |
| T62 | EF-33, EF-34 | Devis 600 accepté, 850 refusé ; frais réels autorisés 650 puis 450. | 650 bloqué ; 450 admissible ; plafond 600. |
| T63 | EF-33, EF-34 | Aucun devis accepté ; diagnostic réalisé accepté 100, autre frais proposé. | Seulement 100 facturable. |
| T64 | EF-22, EF-43, EF-25, ENF-30 | 850 reçu, remboursement intégral réel avec abandon de dette motivé. | Net 0, dette 0, original et motif conservés. |
| T65 | EF-22, EF-43, ENF-34 | Rembourser après restitution avec décision dette maintenue. | Dette rétablie, restitution et état technique inchangés. |
| T66 | EF-46, EF-18, ENF-29 | Sortie 4, retour 1, perte déjà sortie 1. | Consommé présumé 2, physique augmente seulement au retour, perte sans second décrément. |
| T67 | EF-46, ENF-29 | Sortie 4, retour 3 puis déclaration de perte 2. | Refus du dépassement cumulé. |
| T68 | EF-44, EF-35 | Gérant décide abandon ; réceptionniste restitue après conditions remplies. | Décision et restitution tracées séparément, clôture via restitution. |
| T69 | EF-45, EF-14, ENF-26, ENF-34 | Démarrage et annulation par réceptionniste concurrents. | Ordre cohérent : si démarrage validé, annulation réceptionniste refusée ; si annulation validée, démarrage refusé. |
| T70 | EF-37, ENF-33 | Modifier tarif ou horloge navigateur après accord. | Accord historique et horodatage serveur inchangés. |
| T71 | EF-46, EF-33 | Perte d'une pièce sortie proposée automatiquement à facturation. | Exclue de consommation présumée ; facturation automatique refusée. |
| T72 | EF-45, EF-34 | Annuler après diagnostic sans travaux, aucun devis accepté. | Diagnostic réalisé accepté seul dû ; dossier non restitué. |
| T73 | EF-45, EF-35 | Annulation avant diagnostic sans frais, restitution. | Montant nul, restitution sans paiement, historique conservé. |
| T74 | EF-09, EF-32, ENF-18 | Deux investigations du même diagnostic, tarif accepté 100. | Un seul diagnostic logique, historique conservé, tarif facturable une fois si réalisé. |
| T75 | EF-07, EF-08, EF-14 | Affecter A puis tenter B et répéter affectation A. | Affectation unique inchangée ; B refusé ; répétition sans doublon. |
| T76 | EF-07, EF-14, ENF-26 | Deux affectations concurrentes A et B sur dossier non affecté. | Une seule affectation créée ; autre refusée ou conflit sans changement. |
| T77 | EF-10, EF-13, EF-12 | Créer devis logique puis réviser, tenter deuxième devis et deuxième décision sur version. | Un devis, versions numérotées uniques, décision terminale unique ; doublons refusés. |
| T78 | EF-14, EF-18, EF-15 | Planifier intervention après accord, sortir pièces avant début effectif. | Sortie liée à intervention planifiée ; aucun début effectif créé par planification ou sortie. |
| T79 | EF-13, EF-14, EF-46 | Nouvelle version acceptée nécessite nouvelle intervention. | Même technicien, ancienne intervention conservée, seules quantités restantes réservées/sorties. |
| T80 | EF-34, EF-21, EF-35, ENF-34 | Ouvrir dossier, tenter paiement et restitution avant finalisation. | Situation absente, montant non déterminé ; paiement et restitution refusés. |
| T81 | EF-34, EF-35, ENF-16, ENF-26 | Finaliser zéro puis relancer/concurrence. | Une seule situation créée avec montant zéro ; aucune transaction nulle ; restitution possible sous autres conditions. |
| T82 | EF-45, EF-15, EF-25, EF-35 | Gérant annule après début sans résultat concluant. | INTERROMPU, ni succès ni échec établi ; montant à finaliser, non restitué. |
| T83 | EF-45, EF-15 | Annuler avant travaux sans résultat établi ; annuler après ECHEC établi. | NON_REALISE pour premier, ECHEC préservé pour second ; règles D24 respectées. |
| T84 | EF-40, EF-42, EF-33, ENF-17 | Vérifier spécification D38-A–F et vecteurs de calcul avant implémentation. | DECIMAL(15,2)/(19,6), HALF_UP, trois postes 0,335 → 1,02, CUMP zéro si physique nul, remise fixe hors diagnostic, frais nets sans marge, perte atelier exclue, 90 min à 120/h = 180 ; plafond D27 respecté. |
| T85 | EF-07, EF-14, EF-09 | Technicien unique désactivé ou indisponible après affectation. | Aucune substitution ; actions techniques bloquées, dossier suspendu/traitement autorisé sans réaffectation. |
| T86 | EF-03, EF-02, EF-31 | Gérant désactive client vérifié ; réceptionniste tente réactiver ; gérant réactive sans changement adresse. | Accès/vérification bloqués pendant inactivité, réceptionniste refusé, vérification historique conservée. |
| T87 | EF-15, EF-34, EF-35, EF-39 | Refus diagnostic ou devis expiré/refusé avant travaux ; personnel constate fin. | Fin explicite NON_REALISE si pas d'issue établie, réserves inutiles libérées, aucune nouvelle acceptation, montant selon historique. |
| T88 | EF-15, EF-45 | Réceptionniste tente fin sans réparation après début. | Refus ; arrêt définitif seulement CU-42 selon D24. |
| T89 | EF-11, EF-13, EF-42 | Modifier contenu d'un devis soumis non décidé. | Refus modification directe ; nouvelle version requise. |
| T90 | EF-13, EF-39, ENF-16, ENF-26 | Créer nouvelle version et simuler conflit/échec de remplacement. | Ancienne version remplacée dès nouvelle création réussie ; sinon rollback, aucun état partiel ni réserve incohérente. |
| T91 | EF-12, EF-41 | Décider exactement à échéance ; devis déjà accepté dépasse échéance. | Première décision refusée ; accord historique valide conservé. |
| T92 | EF-14, EF-16, EF-15 | Test échoué après intervention terminée ; reprise admissible. | Nouvelle intervention même technicien, précédente non réouverte ; reprise suspendue distincte. |
| T93 | EF-34, EF-43, ENF-18 | Montant finalisé 850, jamais payé ni restitué ; gérant rectifie à 750 avec preuves conformes. | Même situation, ancien/nouveau, motif, auteur/date et preuve conservés ; solde 750. |
| T94 | EF-34, EF-43 | Réceptionniste rectifie ; gérant rectifie après paiement corrigé ou restitution. | Tous refusés, historique inchangé. |
| T95 | EF-34, EF-21, EF-35, ENF-26 | Rectification concurrente avec paiement ou restitution. | Gardes recontrôlées atomiquement, aucune rectification après paiement/remise confirmée ni montant périmé encaissé. |
| T96 | EF-34, EF-43 | Rectifier montant nul vers positif, puis positif vers zéro, avant paiement/remise. | Transitions NON_FACTURABLE/A_REGLER conformes, historique complet, aucun paiement zéro. |
| T97 | EF-38, EF-39, EF-14, EF-18 | Réserve devenue non valide selon durée configurée ; tenter sortie/démarrage puis relance. | Refus si réserve requise non valide ; relance atomique besoins restants, accord conservé, aucun double décrément. Paramètres à définir en phase 4. |
| T98 | EF-38, ENF-16, ENF-26 | Deux relances automatiques concurrentes et une référence indisponible. | Aucune nouvelle réserve partielle/doublon ; attente, accord conservé ; déclencheur à définir. |
| T99 | EF-16, EF-23 | Un test requis manque ou échoue ; tenter succès. | Succès refusé jusqu'à validation de tous tests requis ; catalogue à confirmer. |
| T100 | EF-34, EF-40, EF-42 | Revue D38-A–F validés et arbitrages D45 résiduels. | Décisions validées appliquées ; limites, taux chiffrés, preuves, représentation du temps, frais avant début, pertes non atelier et mécanismes techniques non validés restent explicitement ouverts. |

## Stratégie

Unitaires : calculs MAD, CUMP, consommation présumée, plafond et dette/KPI. Intégration Laravel : accords numériques, compte vérifié, permissions selon phase, concurrence, rollback, réservations complètes, corrections et transitions. E2E : succès, refus, échec, annulation avant/après travaux, zéro dû, abandon et restitution. Minimum académique six tests réussis, non un plafond.

[Vecteurs D38 complémentaires (sans nouveau numéro T)](../04-architecture/backend-design/07-traceabilite-et-validation.md).



---

## Original file: `docs/02-requirements/07-mvp-scope.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/07-mvp-scope.md)

# MVP, KPI et arbitrages — v0.11

## Priorités

41 Must, 3 Should, 2 Could. Les priorités sont des propositions d'organisation ; MVP ambitieux, parcours complet avant enrichissements.

- Must : cinq rôles, inscription client vérifiée, réception avec compte vérifié, accord diagnostic numérique, devis avec durée et remises, approbation, réservation/sortie effective/CUMP, interventions, annulation contrôlée, consommation présumée, frais d'échec plafonnés, paiement intégral en espèces, corrections financières gérant, restitution, devis/reçus, KPI, recherche et filtres.
- Should : alertes stock, consultation des historiques, traitement du dossier abandonné (aucune disposition automatique même si interface différée).
- Could : notifications métier et export Excel ; vérification e-mail obligatoire indépendante des notifications facultatives.
- Won't : paiement partiel, acompte, carte/virement/paiement en ligne, rattachement d'anciens dossiers, multi-rôles, calcul automatique TVA, comptabilité générale, paie, multi-ateliers, app native, IA de diagnostic.

## KPI proposés

| ID | Indicateur | Définition de travail |
|---|---|---|
| KPI01 | Dossiers actifs | Dossiers ouverts non clôturés, attente règlement/restitution incluse. |
| KPI02 | Réparations réussies | Résultat technique succès, restitué ou non ; échecs, interruptions et non réalisés exclus. |
| KPI03 | Encaissements nets | Encaissements réels moins remboursements réels ; annulations d'erreurs exclues sans double déduction. |
| KPI04 | Montant à encaisser | Somme des dettes finales exigibles non soldées ; diagnostic seul et frais d'échec inclus. |
| KPI05 | Durée moyenne | Réception → validation technique réussie. |
| KPI06 | Taux d'acceptation | Versions acceptées / versions ayant reçu une réponse × 100 ; zéro réponse : non applicable. |
| KPI07 | Stock faible | Références au seuil minimal ou moins, sur disponible (convention proposée). |
| KPI08 | Charge techniciens | Dossiers affectés nécessitant du travail technique. |

KPI01–04 prioritaires. Périodes, fuseau et population exacte : O12.

## Arbitrages

O01–O09 validés sous D15–D23 ; UML-O01–O08 validés sous D24–D31 ; CL-O01–O07 arbitrés sous D32–D38 (D38 = report historique, résolu pour D38-A–F en v0.15). Voir [décisions](00-decisions-regles-metier.md) et [politiques](08-business-policies.md).

| ID | Reste à traiter | Phase |
|---|---|---|
| O10 | Partiellement résolu : branches, MySQL 8.4 LTS, Sanctum SPA, domaine commun et outils validés sous AT-01–AT-16 ; architecture globale AG-01–AG-12 validée en v0.13 ; modèle relationnel BD-01–BD-12 validé en v0.14 ; API-01–API-12 validées en v0.16 ; hébergeur, configurations Apache/PHP/Compose, FE-01–12 validées en v0.17 ; conformité CT-09, autres écarts frontend et mécanismes transactionnels ouverts. | Architecture |
| O11 | Taille MVP, répartition, planning et autorisation de travail individuel par formateur. | Planification |
| O12 | Seuils performance, conservation des données, périodes KPI et environnement de test. | Architecture/qualité |

### Précisions résiduelles (ne rouvrent pas D01–D45)

- Taux chiffrés, unités commerciales, preuves de temps, frais avant début et pertes non atelier ; D38-E/D fixent calcul net et remise hors diagnostic ; D27 fixe plafond.
- CUMP/arrondis validés D38-A–C ; durée configurable de réservation, expiration/renouvellement et relance automatique D44 (modalités ouvertes), modalités de retour réel et motif de perte ; D28 et D30 sont fixées.
- Motifs/justificatifs précis des corrections et abandon de dette, preuve remise espèces, audit ; D29 impose décision explicite sans réouverture technique.
- Instant serveur/fuseau, durée du lien e-mail, format/version de preuve numérique, accès documentaire détaillé, traitement d'un abandon sans restitution ; aucun acte de disposition automatique.
- Conformité fiscale et droit de rétention non établis : politique de simulation académique, pas validation juridique.

## Risques

Conserver R01–R08. Risques spécifiques : surréservation, coûts historiques erronés, contestation des frais, double remboursement et récupération d'anciennes données. Mitigations : transactions, invariants, coûts figés, accords et justificatifs, droits par ressource et tests concurrents.

## Statut

Référentiel métier v0.11 ; UML documenté et publié (séquences et états-transitions inclus) ; choix technologiques v0.12, architecture globale v0.13 et modèle relationnel v0.14 et architecture backend v0.15 et API REST v0.16 validés, architecture frontend v0.17 validée, phase 4.7 à concevoir. Aucun test exécuté, aucune fonctionnalité implémentée. Word/Markdown v0.2 historiques.


## Compléments D39–D45 (normatifs)

- **D39** : ET-O01 — Gérant seul pour activation/désactivation des comptes internes et clients ; conserver historique et vérification si adresse inchangée.
- **D40** : ET-O02 — Gérant ou réceptionniste constate explicitement la fin sans réparation avant début effectif ; après début, arrêt définitif via CU-42 et D24.
- **D41** : ET-O03 — Remplacement atomique dès création effective de nouvelle version en vigueur ; contenu commercial figé dès soumission.
- **D42** : ET-O04 — Intervention terminée ou arrêtée non réouvrable ; nouvelle intervention pour reprise admissible après terminaison ; même intervention après suspension admissible, même technicien.
- **D43** : ET-O05 — Gérant seul rectifie montant finalisé avec motif et preuves, avant tout paiement historique et avant restitution/clôture ; situation unique et historique des rectifications conservés.
- **D44** : ET-O06 — Durée de réservation configurable et relance automatique à détailler en phase 4 ; tests requis validés avant succès.
- **D45** : ET-O07 — Reporter les choix techniques en phase 4 et maintenir explicitement ouverts les détails métier/opérationnels non résolus.

D44 : durée configurable distincte de validité du devis. Une réservation non valide ne peut autoriser une sortie ; expiration, libération, renouvellement, traitement des travaux en cours, valeur par défaut et déclencheur de relance automatique à arbitrer en phase 4. Aucune perte d'accord ni double sortie, réservation complète seulement. D43 ne remplace pas CorrectionPaiement ; preuve historique distincte. D40 est une étape de fin explicite dans le parcours de CU-29, distincte de CU-42 et CU-33. D45 conserve D38, O10–O12, catalogue des tests par catégorie, délais d'abandon, droits de lecture détaillés, protection dernier gérant, changement d'adresse et rapprochement physique ouverts.

## Architecture v0.12

[Registre AT-01–AT-16](../04-architecture/01-technology-decisions.md) · [Arbitrages ouverts](../04-architecture/04-open-architecture-decisions.md). Aucun périmètre métier modifié.

[Architecture globale v0.13](../04-architecture/05-global-architecture.md) · [Arbitrages ouverts](../04-architecture/04-open-architecture-decisions.md). Périmètre métier inchangé.

[Conception MySQL v0.14](../04-architecture/database-design/README.md). Aucun périmètre métier modifié ; D38-A–F validés, modalités résiduelles et D44 ouvertes.

[Architecture backend v0.15](../04-architecture/backend-design/README.md).

[Conception API REST v0.17](../04-architecture/api-design/README.md). Périmètre et priorités métier inchangés.

[Conception frontend v0.17](../04-architecture/frontend-design/README.md). Périmètre et priorités inchangés ; seul complément API-E93.



---

## Original file: `docs/02-requirements/08-business-policies.md`

[GitHub source](https://github.com/MOuhhaje/RepairWorkshop/blob/d33fc6d9be4135cebc8e4e9c4604f85e2df85416/docs/02-requirements/08-business-policies.md)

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

