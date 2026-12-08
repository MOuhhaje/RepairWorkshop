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

## Consolidation opérationnelle v0.20
Le catalogue officiel T01–100 est conservé. [FET](../04-architecture/frontend-design/07-ecarts-tests.md) (16), [SEC-T](../04-architecture/security-design/08-security-tests.md) (20), [TRT](../04-architecture/transaction-design/12-concurrency-tests.md) (27) et [OPT](../04-architecture/operational-design/17-operational-test-plan.md) (28) sont des scénarios locaux candidats, soit 191 entrées avec recouvrements. [Stratégie OP-04/06](../04-architecture/operational-design/04-testing-strategy.md), [recette CT](../04-architecture/operational-design/16-academic-delivery.md). D44-A–F précise les paramètres T97/98 (48 h, UTC, relance minute) ; T99 catalogue requis reste ouvert. Aucun test applicatif exécuté ; huit groupes d'assertions prototype distincts.
