# Traçabilité EF, UX et recette
| EF | Domaine | Priorité originale | US | Cible |
| --- | --- | --- | --- | --- |
| EF-01 | Authentification | M | US-06 | Pilote |
| EF-02 | Autorisation | M | US-06 | Pilote |
| EF-03 | Utilisateurs | M | US-05 | Pilote |
| EF-04 | Clients | M | US-09 | Pilote |
| EF-05 | Appareils | M | US-10 | Pilote |
| EF-06 | Dossiers | M | US-11 | Pilote |
| EF-07 | Affectation | M | US-12 | Pilote |
| EF-08 | Dossiers affectés | M | US-12 | Pilote |
| EF-09 | Diagnostic | M | US-14 | Pilote |
| EF-10 | Calcul du devis | M | US-15 | Pilote |
| EF-11 | Soumission | M | US-15 | Pilote |
| EF-12 | Décision client | M | US-16 | Pilote |
| EF-13 | Versionnement | M | US-16 | Pilote |
| EF-14 | Démarrage | M | US-21 | Pilote |
| EF-15 | Statuts | M | US-23 | Pilote |
| EF-16 | Tests techniques | M | US-22 | Pilote |
| EF-17 | Références stock | M | US-17 | Pilote |
| EF-18 | Mouvements | M | US-18, US-20 | Pilote |
| EF-19 | Demande de pièces | M | US-19 | Pilote |
| EF-20 | Alerte de stock | S | US-17 | Pilote |
| EF-21 | Paiement | M | US-27 | Pilote |
| EF-22 | Correction paiement | M | US-27 | Pilote |
| EF-23 | Restitution après succès | M | US-28 | Pilote |
| EF-24 | Espace client | M | US-29 | Pilote |
| EF-25 | Tableau de bord | M | US-32 | Pilote |
| EF-26 | Recherche et filtres | M | US-31 | Pilote |
| EF-27 | Historique | S | US-32 | Pilote |
| EF-28 | Documents | M | US-30 | Pilote |
| EF-29 | Notifications | C | US-37 | Extension reportée |
| EF-30 | Export | C | US-38 | Extension reportée |
| EF-31 | Inscription autonome | M | US-05 | Pilote |
| EF-32 | Diagnostic payant | M | US-13 | Pilote |
| EF-33 | Frais d'échec | M | US-25 | Pilote |
| EF-34 | Montant final dû | M | US-26 | Pilote |
| EF-35 | Restitution sans réparation | M | US-28 | Pilote |
| EF-36 | Tarifs du diagnostic | M | US-13 | Pilote |
| EF-37 | Accord diagnostic | M | US-13 | Pilote |
| EF-38 | Réservations | M | US-19 | Pilote |
| EF-39 | Libération des réservations | M | US-20 | Pilote |
| EF-40 | Valorisation CUMP | M | US-18 | Pilote |
| EF-41 | Validité du devis | M | US-15 | Pilote |
| EF-42 | Remises | M | US-15 | Pilote |
| EF-43 | Suivi des corrections financières | M | US-27 | Pilote |
| EF-44 | Abandon du dossier | S | US-24 | Pilote |
| EF-45 | Annulation dossier | M | US-23 | Pilote |
| EF-46 | Consommation présumée | M | US-18 | Pilote |
46 EF couvertes par affectation de planification, pas preuve d’implémentation. ENF transversales à appliquer à chaque lot ; C couvre SEC/ENF-01–05/25/28/32/33, D couvre ENF-08/10–14/21, I/J/M/N couvrent ENF-15–18/26–31/34, B/Q/R couvrent ENF-04/05/06–09/19/20/22–24. Les critères détaillés restent dans le référentiel. Q consolide les 191 scénarios applicatifs et 36 RUX.
## Limites UX transférées
| UX | Sujet | Lot | US | Travail restant | Statut |
| --- | --- | --- | --- | --- | --- |
| UX-A01 | D44 durée | J | US-20 | Paramètre E94, durée figée nouveaux lots | Ouvert |
| UX-A02 | Lots et suspension | J/K | US-19, US-20, US-21 | Besoins variables, partiels, expiration/reprise | Ouvert P0 |
| UX-A03 | Rectification | M | US-26 | Base détaillée et garde D43 | Ouvert P0 |
| UX-A04 | Corrections | N | US-27 | Rapprochement, dette, preuve réelle | Ouvert P0 |
| UX-A05 | Annulation/abandon | L | US-23, US-24 | Variantes et historique | À recetter |
| UX-A06 | Interventions | K | US-21, US-22 | Suspension et historique, tests requis | À recetter |
| UX-A07 | Décision unique | H | US-16 | Expiration et lecture seule | À recetter |
| UX-A08 | CRUD | E/I | US-09, US-10, US-17 | Champs complets et gardes | À recetter |
| UX-A09 | Recherche | P | US-31 | Pagination serveur et URL | Ouvert |
| UX-A10 | Confirmations | D/N/Q | US-08, US-27, US-34 | Dialogue détaillé, double clic, no replay | À recetter |
| UX-A11 | Exactitude | I/M | US-18, US-25 | CUMP et MAD exacts | À recetter |
| UX-A12 | États | D/Q | US-08, US-34 | Quatre états partout | Ouvert |
| UX-A13 | Impression | O | US-30 | Documents et impression claire | À recetter |
| UX-A14 | Drawer/focus | D/Q | US-07, US-34 | Tests clavier, inert, fermeture et retour focus | À recetter |
| UX-A15 | Dernier gérant | C | US-05, US-06 | Concurrence MySQL, révocation réelle | À recetter |
| UX-A16 | Drawer modal | D/Q | US-07, US-34 | Confinement et neutralisation arrière-plan | Candidat |
| UX-A17 | Focus navigation | D | US-07, US-08 | Focus sur nouvelle route/retour dialogue | Candidat |
| UX-A18 | Print dark | O | US-30 | Impression depuis sombre | Candidat |
| UX-A19 | Geist local | D | US-07 | Fontsource local à intégrer | Candidat — report prototype |
| UX-A20 | Menu compte | D | US-07 | Menu complet, thèmes, logout | Candidat |
| UX-A21 | Liens portail | O | US-29 | Parcours par dossier, route non ambiguë | Candidat |
| UX-A22 | Statuts couleur | D/Q | US-07, US-34 | Codes inchangés, contraste, texte | Candidat |
A16–22 restent candidats ; aucune priorité nouvelle validée. Aucun RUX complet/P0 clôturé sur seule recette prototype. Run GitHub [48594646972](https://github.com/MOuhhaje/RepairWorkshop/actions/runs/48594646972) sur 1f96c5c : 24 groupes moteur, 20 essais Playwright Chromium ciblés PASS, artefact repairflow-prototype-qa. 37 générations HTML vérifiées lors de stabilisation, pas DOM. Couverture ciblée, pas WCAG ni recette production. Aucun contrôle applicatif exécuté.
