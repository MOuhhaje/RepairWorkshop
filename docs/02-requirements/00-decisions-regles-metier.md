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

## Complément D44-A–F validé en v0.19
D44 et RG85–86 sont précisés par la [politique de réservation](../04-architecture/transaction-design/05-reservation-policy-D44.md) : 48 h par défaut configurable G en secondes, début à création effective du lot, échéance stricte UTC, libération restant sans perte de l'accord ni des sorties, nouveau lot, relance chaque minute et après disponibilité, priorité attente, suspension si nécessaire et reprise T explicite. E94 autorisé. Catalogue tests requis, bornes métier et autres arbitrages restent ouverts. Aucun nouvel identifiant D/RG.
