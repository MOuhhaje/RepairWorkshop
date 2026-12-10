# Recette RUX-01–36 (non exécutée navigateur)
| ID | Scénario | Compte | PX/UF | Actions | Attendu | Statut navigateur |
| --- | --- | --- | --- | --- | --- | --- |
| RUX-01 | Navigation par compte | V/G/R/T/S/C | 01 | Choisir chaque compte, vérifier accueil et liens | Menu adapté, aucun droit élargi | NON EXÉCUTÉ |
| RUX-02 | Accès direct confidentiel | C/T/S | 01/09 | Ouvrir REP-002 avec C1 puis dossier non affecté T et dashboard S | Refus générique/403 ; pas de donnée privée | NON EXÉCUTÉ |
| RUX-03 | Inscription et doublon | V | 01 | Inscrire adresse @example.test, déconnecter, tenter même adresse | Nouveau compte non vérifié puis refus doublon | NON EXÉCUTÉ |
| RUX-04 | Vérification et renvoi | C_NV | 01 | Avancer horloge 48 h, reconnecter même compte, tenter lien, renvoyer et confirmer deux fois | Expiré refusé, renvoi puis usage unique | NON EXÉCUTÉ |
| RUX-05 | Session et désactivation | G/C | 01 | Avancer 30 min, tenter lecture/commande ; désactiver C et tenter connexion | Session invalidée, compte inactif refusé | NON EXÉCUTÉ |
| RUX-06 | Dernier gérant | G | 10 | Désactiver G unique, créer autre G fictif, retenter selon compte | Dernier G refusé, pas de réactivation ancienne session | NON EXÉCUTÉ |
| RUX-07 | CRUD client | R/G | 02 | Créer fiche sans compte, modifier puis supprimer | Succès sans dépendance | NON EXÉCUTÉ |
| RUX-08 | Suppression historique | R | 02 | Tenter suppression C1 | Refus, historique préservé | NON EXÉCUTÉ |
| RUX-09 | Appareils | R | 02 | Ajouter appareil à fiche, modifier, consulter liste globale | Propriété inchangée | NON EXÉCUTÉ |
| RUX-10 | Dossier actif / propriétaire | R | 02 | Ouvrir D1 puis D3 ; ouvrir D2 | Deux refus puis succès | NON EXÉCUTÉ |
| RUX-11 | Affectation unique | R/T | 02 | Affecter REP-001 deux fois ; consulter T | Une seule affectation | NON EXÉCUTÉ |
| RUX-12 | Accord diagnostic | C/T | 03 | T avant accord, C1 consent, répétition | Refus préalable, accord une fois | NON EXÉCUTÉ |
| RUX-13 | Investigation | T | 03 | Finaliser diagnostic, ajouter constat | Historique distinct, pas second diagnostic | NON EXÉCUTÉ |
| RUX-14 | Devis remise | R/G | 04 | Brouillon, remise G, soumettre | Version figée, remise hors diagnostic | NON EXÉCUTÉ |
| RUX-15 | Décision invalide | C | 04 | Accepter/refuser puis répétition ; expirer autre version | Lecture seule et refus à échéance | NON EXÉCUTÉ |
| RUX-16 | Version historique | G/R/C | 04 | Réviser avant début, lire version remplacée | Original conservé, décision ancienne interdite | NON EXÉCUTÉ |
| RUX-17 | CRUD pièce | G/S | 05 | Créer/modifier/supprimer nouvelle pièce, tenter P1 | Suppression conditionnelle | NON EXÉCUTÉ |
| RUX-18 | Lot complet | C/S | 05 | Accepter avec P2 manquante, entrée P2, réserver | Aucun lot partiel, accord conservé | NON EXÉCUTÉ |
| RUX-19 | Expiration D44 | S | 05 | Planifier puis avancer 48h ; tenter sortie avant libération, libérer | Sortie refusée, réservé décrémenté, physique identique | NON EXÉCUTÉ |
| RUX-20 | Relance et durée | G/S | 05 | Changer durée avant expiration, libérer, relancer | Ancienne échéance intacte, nouveau lot | NON EXÉCUTÉ |
| RUX-21 | Mouvements CUMP | S | 05 | Entrée coût différent, sortie, retour/perte, ajustement | Compteurs et historique cohérents, pas double perte | NON EXÉCUTÉ |
| RUX-22 | Intervention | T | 06 | Démarrer sous gardes, suspendre, reprendre | Reprise explicite, pas de succès implicite | NON EXÉCUTÉ |
| RUX-23 | Tests et échec | T | 06 | Tenter succès sans tests, test échoué, issue ou nouvelle intervention | Pas de succès avant tous tests ; ancienne intervention préservée | NON EXÉCUTÉ |
| RUX-24 | Fin et annulation | R/G | UF-14 | Fin avant début, annuler ; tenter R après début | Issues distinctes, G seul après début | NON EXÉCUTÉ |
| RUX-25 | Abandon | R/G | UF-14 | R signale puis tente décider, G décide | Dossier conservé, pas de clôture automatique | NON EXÉCUTÉ |
| RUX-26 | Frais/plafond | G/R | 07 | Échec après début, frais fictifs, dépasser plafond | Refus finalisation au dépassement | NON EXÉCUTÉ |
| RUX-27 | Zéro et paiement exact | R | 07 | Avant finalisation, zéro puis positif, montant inexact | Absence ≠ zéro ; pas de paiement zéro/partiel | NON EXÉCUTÉ |
| RUX-28 | Rectification D43 | G/R | 07 | Recalcul avant paiement, puis après paiement/correction | G seul, historique bloque | NON EXÉCUTÉ |
| RUX-29 | Corrections | G/R | 07 | Annulation fictive et remboursement réel simulé, dette | Pas de double correction, original conservé | NON EXÉCUTÉ |
| RUX-30 | Restitution | R | 08 | Dette et issue inconnue puis solde nul ; répéter | Refus puis clôture unique | NON EXÉCUTÉ |
| RUX-31 | Documents | C/G/R | 09 | Lire devis historique, reçu corrigé, imprimer ; autre client | Propriétaire, impression sans navigation | NON EXÉCUTÉ |
| RUX-32 | KPI et durée | G | 10 | Calcul manuel des 4 KPI ; modifier durée | Valeurs cohérentes fixture, nouveaux lots seuls | NON EXÉCUTÉ |
| RUX-33 | États lecture | Tous | 11 | Changer état des listes puis filtrer zéro résultat | Loading/error/empty/filled distincts | NON EXÉCUTÉ |
| RUX-34 | Filtres URL | G/R/T | 12 | Combiner q/avancement/technicien_id, attendre 300ms, retour/avance | Critères stables ; aucun droit élargi | NON EXÉCUTÉ |
| RUX-35 | Responsive et clavier | Tous | 11 | 360/768/1440, Tab/Shift+Tab/Escape, zoom et contrastes | Pas de débordement global, focus et labels ; AA à mesurer | NON EXÉCUTÉ |
| RUX-36 | Incertitude | G/R/S/C | 11/07/08 | Annuler dialogue, double clic, activer réponse incertaine et relire | Pas de second effet ni replay ; rapprochement avant commande | NON EXÉCUTÉ |
Réinitialiser état fictif entre scénarios indépendants, conserver le scénario nominal quand nécessaire. Enregistrer SHA/version, OS, navigateur et version, viewport, données, attendu, observé, captures, résultat OK/KO/BLOQUÉ/NON EXÉCUTÉ. Pour un cas non simulé : BLOQUÉ seulement après constat ; ne pas forcer succès. Aucun test Laravel/React/HTTP/MySQL, aucune conformité CT/AA par déduction. [Rapport](15-acceptance-report.md).


## Complément CG — recette v0.8
Conserver les 36 identifiants et tous les attendus fonctionnels. Pour RUX-01/35 : tester Light/Dark/System (changer préférence OS), vérifier persistance facultative de la préférence, sidebar 256/72, noms accessibles en mode compact, drawer à 360/768, fermeture Escape/clic hors, retour du focus et absence de navigation clavier vers arrière-plan ; vérifier contrastes de chaque état, impression en clair et mode reduced-motion. RUX-36 et autres scénarios critiques dans les deux thèmes. Consigner SHA, navigateur, thème et viewport, observations et preuves. Les limites v0.7 subsistent ; aucun RUX navigateur exécuté.
