# Écarts, préconditions et tests — v0.17
FE-01–12 validées ; seul API-E93 modifie OpenAPI. MPD, rôles et maquettes inchangés.
| ID | Constat sourcé | Traitement proposé / statut |
| --- | --- | --- |
| FE-O01 | CT-03 : deux CRUD complets ; CU-23 permet suppression sans historique. | Résolu contractuellement FE-11 : API-E93 DELETE /api/v1/parts/{part}, G/S actifs ; 204 sans dépendance/historique et compteurs nuls, 409 sinon ; RESTRICT et contrôle atomique. Preuve CRUD réelle reste à produire. |
| FE-O02 | CT-09 filtre via selector vs API-07 pagination serveur. | Approche selector queryArgs + projection ; faire valider conformité pédagogique. Option jeu de référence borné complet autorisé et filtrage local réel sans liste dérivée ; aucune nouvelle route sans validation. |
| FE-O03 | MF-09/13/15/16 : état financier/restitution, accord préalable T, conditions et tests requis visibles ; Dossier et Diagnostic/Intervention ne contiennent pas toutes ces projections. Aucun GET tests dédié. | Ne pas appeler finance ou devis G/R avec T. Ajouter/adapter projections minimales autorisées ou masquer inconnu ; catalogue de tests par catégorie et lecture historique à décider 4.7/4.8. Pas de fausse checklist ni permissions ajoutées. |
| FE-O04 | MF-07 affiche appareil/client/technicien libellés ; Dossier ne fournit que ids ; T ne peut lire clients/devices/accounts. | G/R jointures via reads autorisées lorsque possible ; T projection minimale à préciser. Éviter N+1 et fuite identité ; afficher références disponibles seulement. |
| FE-O05 | MF-11 durée réserve visible ; Settings contient durée mais aucun PATCH réserve ; ListCategories G/R. | Résolu au contrat v0.19 : API-E94, G seul, durée 48h par défaut et nouveaux lots ; aucun job public. UI/validation réelle et bornes métier ouvertes. |
| FE-O06 | MF-17 filtre disponibilité non présent dans ListParts ; MF-19 lot besoin/disponible/validité à calculer serveur, pas de projection lot complète. | Utiliser ListLowStock (Should) séparé, q pour catalogue ; disponibilité jointe sur références autorisées, ne pas déclarer réservable depuis page partielle ; précontrôle transactionnel serveur seul. |
| FE-O07 | MF-20/21/22 base de calcul et checklist, Finance ne retourne pas base_calcul ni preuve/temps détaillés ; précontrôle dédié absent. | Afficher montants et flags reçus, relecture autorisée avant geste ; projections de preuve, précontrôle/rapprochement D38/D43/4.7–4.8 ouverts. Ne pas créer d’endpoint preview fictif. |
| FE-O08 | MF-23/24/27 lien appareil-dossier, chronologie, documents globaux et navigation Mes devis/Documents ; DossierClient sans appareil_id, PortailDetail sans chronologie complète, pas de GET global docs. | Parcours par dossier ; pas de jointure par désignation ; liens/chronologie seulement si projection supportée ; nouvelles projections/variantes à valider. |
| FE-O09 | MF-26 ListOwnSubmittedVersions paginée ; GET version générique G/R uniquement. | Trouver version parmi pages own autorisées ou devis_soumis courant ; si inaccessible, afficher choix version depuis liste, pas de GET staff. Endpoint own detail éventuel à valider ; ne pas déclarer 404 définitif sur seule page. |
| FE-O10 | MF-04 Dashboard contient 4 KPI calculés, périodes O12 et données récentes distinctes ; export CSV facultatif. | ListRepairCases pour récents avec page bornée et tri ; KPI serveur, période non figée ; export uniquement G et si réalisé. |
| FE-O11 | Maquettes statiques ; variantes mobiles, dialogs, permissions et états non exhaustifs. | Conception UI phase 5 à poursuivre, composants et props candidats, aucun pixel-perfect/validation UX implicite. |
| FE-O12 | Appareils liste globale présente navigation mais pas gabarit autonome ; droits de lecture historique/compte lié et changement email ouverts. | Réutiliser MF06 et documenter variantes ; ne pas élargir rôle ni permettre rattachement historique. Sécurité 4.7. |

## Tests candidats (Vitest + RTL ; Playwright ensuite AT-14)
Les identifiants FET sont locaux à cette conception, pas de nouveaux T officiels. Les tests API/transactions restent côté backend.
| ID | Scénario | Attendu |
| --- | --- | --- |
| FET-01 | Thunk lecture pending → fulfilled → rejected / réseau | Skeleton, données, message retry GET ; aucun tableau vide mensonger |
| FET-02 | URL q + avancement + technicien_id, back/F5 | Selector args canonique, page reset, per_page 20, requête stable |
| FET-03 | Réponses lectures A puis B dans ordre inverse | A ne remplace pas B ; abort distingué, requestId et epoch |
| FET-04 | Session unknown → G/R/T/S/C/non vérifié | Attente puis garde de rôle, no flash privé ; C non vérifié hors portail |
| FET-05 | 401/logout pendant GET | Purge, réponse tardive ignorée ; pas de fuite sur nouvel utilisateur |
| FET-06 | 404 confidentiel/403/422/419 | Message adapté et aucune navigation vers ressource protégée ; erreurs champs |
| FET-07 | Double clic paiement / réseau incertain | Un seul appel ; unknown et relecture, aucun replay |
| FET-08 | Devis soumis, remise R, décision client expirée | Pas d’édition, pas de bouton remise R, 409 explicite |
| FET-09 | Accord accepté mais réserve insuffisante 201 | Succès décision + ATTENTE_PIECES, pas d’erreur fictive |
| FET-10 | Money null vs 0.00 et précision | NON_FINALISE distinct, chaînes exactes, pas d’arrondi JS |
| FET-11 | Client et pièce DELETE : 204 admissible, 409 historique/dépendance/stock non nul ; 403/404 | Pas de suppression optimiste ; relecture après 204 ; référence conservée et message clair en 409 |
| FET-12 | Empty initial vs filtré ; 404 détail | CTA permis vs reset filtre, 404 distinct |
| FET-13 | useUrlFilters/useDebouncedValue sur ≥2 écrans | Réutilisation réelle, timer cleanup, back/forward |
| FET-14 | KPI et pagination | 4 KPI backend affichés, total serveur, aucun agrégat page |
| FET-15 | Route imbriquée/404/F5 en déploiement | Outlet et useParams ; fallback SPA uniquement, API JSON préservée |
| FET-16 | Modal clavier/erreur/confirmation | Focus, aria-live, disabled pending, confirmation non persistée |

6 tests minimum doivent réellement passer (CT-15) ; aucun exécuté. Soutenance : deux rôles, CRUD complet, refus, filtres URL copiée, KPI vérifié, serveur arrêté, F5, Redux DevTools time travel sans rejouer mutations réseau ; données fictives. Ne pas confondre tests mockés UI avec preuve d’intégrité serveur. Les 100 T du référentiel sont inchangés.

Complément FET-05/FET-06 : vérifier l'absence de mots de passe et jetons dans Redux, DevTools, meta.arg et journaux, y compris création de compte interne (API-E09) ; aucune session gérant remplacée. Aucun nouveau numéro FET.

## Consolidation sécurité v0.18
[SEC-01–12](../security-design/10-security-decisions.md) valident les principes session, confidentialité et preuve ; FE-O02–12, CT-09, variantes et droits fins restent ouverts. FET-05/06 à articuler avec [SEC-T](../security-design/08-security-tests.md) ; aucun nouveau FET ni extension API.

TR-10/D44-F : FE-O05 résolu au contrat seulement ; FE-O02–04 et FE-O06–12 ouverts. FET-07 complété par clé stable, relecture et absence de replay, pas de nouveau FET.
