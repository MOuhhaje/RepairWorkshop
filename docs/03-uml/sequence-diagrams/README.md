# RepairWorkshop — Phase 3.6 : diagrammes de séquence (v0.10)

Base : [GitHub v0.9](https://github.com/MOuhhaje/RepairWorkshop/tree/5623d2439eb0504f060cb9ff98e111eea84375bd/docs). D01–D38 ; RG01–79 ; 42 CU ; 10 DA ; 29 classes. Modèles publiés en version documentaire v0.10 ; référentiel métier v0.9 inchangé. Les 30 fichiers PlantUML et SVG correspondent exactement aux originaux de la phase 3.6, vérifiés par empreinte Git.

## Conventions

Flèches pleines = appels synchrones ; pointillés = réponses. `alt` = branches exclusives ; `opt` = condition ; `loop` = répétition déclenchée par une action ; `ref` = renvoi. `group TX` représente une frontière logique d’atomicité, et non du code SQL. Un appel à un service interne dans TX participe à la même unité de travail ; aucun commit indépendant implicite. Les refus sans mutation et erreurs techniques ne sont pas des succès. Toute opération protégée applique PC/EX, contrôle session/rôle unique/ressource/état, recontrôle concurrent à l’écriture et rollback des écritures liées. Les réponses indiquées comme commit ou rollback sont des résultats de la transaction, pas des appels à une méthode de domaine.

Les acteurs réalisent les actes physiques hors transaction ; un précontrôle n’empêche pas toutes les courses entre autorisation et remise. Si fait réel et état informatique divergent, vérifier les écritures, rapprocher les faits et ne jamais répéter automatiquement la remise d’argent/de pièce/d’appareil. Mécanisme de prévention, idempotence et rapprochement à définir en O10. Les services, API et persistance sont des participants conceptuels proposés, parfois regroupés dans une ligne de vie pour lisibilité. Les opérations non présentes dans le diagramme de classes sont des commandes conceptuelles, pas des signatures définitives.

[Matrice de traçabilité](01-traceability-matrix.md)

## Catalogue

| DS | Scénario | Vues |
|---|---|---|
| DS-01 | Inscription, vérification et session | [SVG](DS-01.svg) · [PlantUML](DS-01.puml) |
| DS-02 | Réception et affectation unique | [SVG](DS-02.svg) · [PlantUML](DS-02.puml) |
| DS-03 | Accord numérique et diagnostic unique | [SVG](DS-03.svg) · [PlantUML](DS-03.puml) |
| DS-04 | Création et soumission du devis | [SVG](DS-04.svg) · [PlantUML](DS-04.puml) |
| DS-05 | Décision client et réservation complète | [SVG](DS-05.svg) · [PlantUML](DS-05.puml) |
| DS-06 | Révision et nouvelle autorisation | [SVG](DS-06.svg) · [PlantUML](DS-06.puml) |
| DS-07 | Réservation, sortie, retour et perte | [SVG](DS-07.svg) · [PlantUML](DS-07.puml) |
| DS-08 | Planification, démarrage et tests | [SVG](DS-08.svg) · [PlantUML](DS-08.puml) |
| DS-09 | Frais réels et finalisation du montant | [SVG](DS-09.svg) · [PlantUML](DS-09.puml) |
| DS-10 | Encaissement intégral et reçu | [SVG](DS-10.svg) · [PlantUML](DS-10.puml) |
| DS-11 | Correction financière et remboursement | [SVG](DS-11.svg) · [PlantUML](DS-11.puml) |
| DS-12 | Annulation selon phase et résultat | [SVG](DS-12.svg) · [PlantUML](DS-12.puml) |
| DS-13 | Signalement et décision d’abandon | [SVG](DS-13.svg) · [PlantUML](DS-13.puml) |
| DS-14 | Restitution et clôture | [SVG](DS-14.svg) · [PlantUML](DS-14.puml) |
| DS-15 | Consultation sécurisée, filtres et KPI | [SVG](DS-15.svg) · [PlantUML](DS-15.puml) |

## DS-01 — Inscription, vérification et session

**CU principaux :** CU-01, CU-02, CU-03 · **DA :** DA-01.

La création compte/fiche est atomique ; l’envoi du lien intervient après succès. Le mécanisme de session et de lien reste O10. Les rejets incluent les conflits d’unicité.

[SVG](DS-01.svg) · [Source](DS-01.puml)

## DS-02 — Réception et affectation unique

**CU principaux :** CU-07, CU-09 · **DA :** DA-02.

Les deux écritures sont indépendantes : un dossier ouvert peut rester sans technicien si l’affectation échoue. CU-05/06 sont des prérequis de sélection/création autorisée, pas des CRUD détaillés. Une répétition n’autorise jamais le remplacement.

[SVG](DS-02.svg) · [Source](DS-02.puml)

## DS-03 — Accord numérique et diagnostic unique

**CU principaux :** CU-11, CU-12 · **DA :** DA-03.

L’accord et la prestation sont séparés. Le diagramme ne fixe ni la structure cryptographique de preuve ni le mécanisme de conservation des investigations après finalisation ; une observation ne doit pas écraser l’historique.

[SVG](DS-03.svg) · [Source](DS-03.puml)

## DS-04 — Création et soumission du devis

**CU principaux :** CU-13, CU-14, CU-19 · **DA :** DA-04.

Une version est créée dans un devis logique unique. La soumission ne réserve pas les pièces. CU-18 intervient par lecture du paramètre ; sa modification administrative n’est pas détaillée. D38 ne tranche pas le format de remise.

[SVG](DS-04.svg) · [Source](DS-04.puml)

## DS-05 — Décision client et réservation complète

**CU principaux :** CU-15, CU-16, CU-21 · **DA :** DA-04, DA-06.

Choix proposé de coordination : une transaction pour décision et première tentative, avec branche métier insuffisance sans écritures de réservation. Une alternative architecturale pourra séparer les transactions si accord durable et reprise cohérente garantis. Aucun stock physique ne diminue.

[SVG](DS-05.svg) · [Source](DS-05.puml)

## DS-06 — Révision et nouvelle autorisation

**CU principaux :** CU-17, CU-22 · **DA :** DA-05, DA-06.

La révision ne confond pas version en vigueur et dernier accord historique. Moment exact du remplacement et gestion d’un brouillon invalide restent des conventions à préciser ; les travaux concernés ne reprennent jamais sans accord.

[SVG](DS-06.svg) · [Source](DS-06.puml)

## DS-07 — Réservation, sortie, retour et perte

**CU principaux :** CU-20, CU-21, CU-22, CU-24 · **DA :** DA-06.

La réservation complète et les mouvements sont deux transactions distinctes. Le modèle n’implique pas un verrou pendant une action physique. Toute divergence entre fait réel et base nécessite rapprochement ; protocole technique à définir. Précision CUMP ouverte.

[SVG](DS-07.svg) · [Source](DS-07.puml)

## DS-08 — Planification, démarrage et tests

**CU principaux :** CU-26, CU-27 · **DA :** DA-07, DA-05, DA-06.

La planification ne donne pas le droit de commencer automatiquement. La concurrence avec DS-12 est recontrôlée dans TX14. Une reprise est une nouvelle commande ; un test échoué n’est pas nécessairement ECHEC définitif.

[SVG](DS-08.svg) · [Source](DS-08.puml)

## DS-09 — Frais réels et finalisation du montant

**CU principaux :** CU-28, CU-29 · **DA :** DA-08.

D36 impose une instance seulement après succès de la première finalisation. INTERROMPU relève des issues non réussies selon les frais autorisés. Les modalités tarifaires exactes restent D38 ; aucun arrondi technique ou barème n’est décidé.

[SVG](DS-09.svg) · [Source](DS-09.puml)

## DS-10 — Encaissement intégral et reçu

**CU principaux :** CU-30, CU-35 · **DA :** DA-08.

Aucune transaction n’est ouverte pendant la remise d’argent. Le contrôle préalable ne garantit pas à lui seul l’absence de course : recontrôle à l’écriture, puis rapprochement si incertitude. La preuve et le protocole de rapprochement sont ouverts.

[SVG](DS-10.svg) · [Source](DS-10.puml)

## DS-11 — Correction financière et remboursement

**CU principaux :** CU-31, CU-32 · **DA :** DA-09.

La correction ne remplace pas l’original et ne rouvre pas le dossier. Réceptionniste autorisé seulement en lecture et à l’encaissement distinct. Les remises d’espèces exigent un rapprochement en cas de conflit, pas un second remboursement automatique.

[SVG](DS-11.svg) · [Source](DS-11.puml)

## DS-12 — Annulation selon phase et résultat

**CU principaux :** CU-42, CU-22 · **DA :** DA-10.

Les gardes de démarrage et d’annulation utilisent le même état revalidé, sans imposer le mécanisme SQL. Un début effectif historique n’est pas effacé par une pause. Un résultat déjà établi est préservé.

[SVG](DS-12.svg) · [Source](DS-12.puml)

## DS-13 — Signalement et décision d’abandon

**CU principaux :** CU-41 · **DA :** DA-10.

Le signalement n’est pas une décision ; la durée et la procédure exceptionnelle sans récupération restent ouvertes. Aucune disposition automatique du bien.

[SVG](DS-13.svg) · [Source](DS-13.puml)

## DS-14 — Restitution et clôture

**CU principaux :** CU-33, CU-22 · **DA :** DA-10.

La remise réelle est extérieure à la transaction. Une validation préalable et un recontrôle ne résolvent pas toute concurrence pendant la remise ; le protocole opérationnel de rapprochement et prévention des doublons reste O10.

[SVG](DS-14.svg) · [Source](DS-14.puml)

## DS-15 — Consultation sécurisée, filtres et KPI

**CU principaux :** CU-08, CU-25, CU-32, CU-34, CU-35, CU-36, CU-37, CU-38 · **DA :** —.

Vue de lecture sans transaction d’écriture. Source de vérité serveur, sélection du périmètre avant filtrage, absence de liste dérivée persistée. Les détails de pagination, lecture et périodes restent ouverts. CU-25/32/34–38 sont des projections représentatives, non des écrans exhaustifs.

[SVG](DS-15.svg) · [Source](DS-15.puml)

## Arbitrages ouverts

- D38 : précision CUMP, arrondis, barèmes et catégories de frais, format/portée des remises. MAD à deux décimales, coût historique et plafond restent impératifs.
- O10 : SGBD, auth, API, transactions, contraintes d’unicité, mécanismes de concurrence/idempotence, pagination, relance après erreur, rapprochement des faits physiques.
- O11/O12 : planification, autorisation formateur si nécessaire, KPI/périodes, qualité, délais et environnement de validation.
- Preuve d’accord, durée des liens de vérification, durée de réservation, gestion exceptionnelle de technicien indisponible sans réaffectation, délais et procédure d’abandon, champs d’accès documentaire et motifs de dette restent à préciser.
- Les chemins de lecture et de configuration sont représentatifs ; CU-04/05/06/10/18/23/39/40 restent détaillés dans les spécifications. Aucun nouveau droit, tarif ou politique de remplacement.
- Limites : sources PlantUML non compilées ; SVG générés par un rendu indépendant de la même description. Contrôle structurel uniquement, aucun test applicatif exécuté.

## Consolidation v0.11 — D39–D45

| Décision | DS | RG | Tests |
|---|---|---|---|
| D39 | DS-01 | RG80 | T86 |
| D40 | DS-03, DS-05, DS-09 | RG81 | T87–88 |
| D41 | DS-04–06 | RG82 | T89–91 |
| D42 | DS-08 | RG83 | T92 |
| D43 | DS-09, DS-10, DS-14 | RG84 | T93–96 |
| D44 | DS-05, DS-07, DS-08 | RG85, RG86 | T97–99 |
| D45 | Toutes ; paramètres ouverts | RG87 | T100 |

Les 15 DS sont conservés ; TX02-A, TX16-F et TX16-R sont trois frontières supplémentaires proposées (activation, fin explicite, rectification). Les 22 frontières initiales restent référencées. Les sources concernées ont été modifiées ; les SVG historiques sont complétés par annotations, pas recompilés. Les nouveaux chemins complets sont dans les sources et les fiches DET. D44 durée configurable et relance automatique à spécifier. Aucun test exécuté. [DET v0.11](../state-diagrams/README.md).
