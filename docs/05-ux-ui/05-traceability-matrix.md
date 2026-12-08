# 5.5 — Matrice CU ↔ wireframes (revue v0.4)

Base : [traçabilité UML](../03-uml/04-traceability-matrix.md), [catalogue CU](../03-uml/03-use-case-catalog.md), [galerie](wireframes/README.md), [D38-A–F](../04-architecture/backend-design/06-arbitrages-D38.md). CA porte le même numéro que l'EF ; EF-02/CA-02 est transversal. Les liens prouvent une couverture de conception documentaire, pas une implémentation ni un test réussi. Une action décrite sans dessin est explicitement signalée.

| CU | EF associées | Gabarits | Couverture | À compléter |
|---|---|---|---|---|
| CU-01 | EF-01 | WF-01 | Connexion / déconnexion globale | Déconnexion à confirmer selon UX |
| CU-02 | EF-31 | WF-02 | Inscription | Aucun écart spécifique relevé dans la spécification |
| CU-03 | EF-31 | WF-03 | Vérification e-mail | Variantes lien invalide / expiré |
| CU-04 | EF-03 | WF-10 | Comptes | Dialogue activation/désactivation |
| CU-05 | EF-04 | WF-05, WF-06 | Fiche et liste | Formulaire complet et suppression conditionnelle |
| CU-06 | EF-05 | WF-06 | Appareils de la fiche | Liste globale et formulaire appareil |
| CU-07 | EF-06 | WF-08 | Création dossier | Variantes client non vérifié et doublon |
| CU-08 | EF-06, EF-08 | WF-07, WF-09, WF-12 | Liste/détail | Variante G/T du workspace |
| CU-09 | EF-07 | WF-08, WF-09 | Affectation initiale | Dialogue de sélection technicien actif |
| CU-10 | EF-36 | WF-11 | Tarifs | Aucun écart spécifique relevé dans la spécification |
| CU-11 | EF-32, EF-37 | WF-09, WF-25 | Communication et accord | Communication côté personnel à dessiner |
| CU-12 | EF-09, EF-15, EF-32 | WF-13 | Diagnostic | État sans accord / en lecture |
| CU-13 | EF-10, EF-32 | WF-14 | Brouillon | Aucun écart spécifique relevé dans la spécification |
| CU-14 | EF-11, EF-15, EF-41 | WF-14 | Soumission | Confirmation et état figé |
| CU-15 | EF-12, EF-15, EF-38, EF-41 | WF-26, WF-19 | Acceptation / réserve | Décision confirmée avec attente pièces |
| CU-16 | EF-12, EF-15 | WF-26 | Refus | Confirmation et lecture après décision |
| CU-17 | EF-13, EF-15, EF-39 | WF-14 | Versions | Dialogue révision et suspension |
| CU-18 | EF-41 | WF-11 | Validité | Aucun écart spécifique relevé dans la spécification |
| CU-19 | EF-42 | WF-14 | Remise fixe MAD | Variante réception sans remise |
| CU-20 | EF-19 | WF-15, WF-19 | Demande pièces | Formulaire détaillé |
| CU-21 | EF-19, EF-38 | WF-19 | Lot complet | État lot disponible et confirmation |
| CU-22 | EF-39 | WF-19 | Libération | Dialogue garde et quantité |
| CU-23 | EF-17 | WF-17 | Catalogue | CRUD dialogue complet |
| CU-24 | EF-18, EF-40, EF-46 | WF-18 | Mouvements | Variantes types et confirmation physique |
| CU-25 | EF-20 | WF-17, WF-18 | Seuil et alerte | Should : filtre et état alerte |
| CU-26 | EF-14, EF-15, EF-46 | WF-15 | Intervention | Variantes début, suspension, reprise, fin |
| CU-27 | EF-15, EF-16 | WF-16 | Tests | Succès et échec définitif distincts |
| CU-28 | EF-33 | WF-20 | Frais (spécification) | Formulaire frais réels justifiés à dessiner |
| CU-29 | EF-34 | WF-09, WF-20, WF-21 | Finalisation / rectification (spécification) | Fin sans travaux, base de calcul, avant paiement et rectification admissible |
| CU-30 | EF-21 | WF-20 | Encaissement | États précontrôle et écriture incertaine |
| CU-31 | EF-22, EF-43 | WF-21 | Correction / remboursement | Motif, preuve et confirmation, type conditionnel |
| CU-32 | EF-43 | WF-21 | Historique financier | Vue lecture R et historique rempli |
| CU-33 | EF-15, EF-23, EF-35, EF-39 | WF-22 | Restitution | Variante solde positif et zéro sans paiement |
| CU-34 | EF-24 | WF-23, WF-24 | Portail | Mobile et absence de dossiers |
| CU-35 | EF-28 | WF-14, WF-27 | Documents | Version corrigée et aperçu devis |
| CU-36 | EF-25 | WF-04 | Quatre KPI | Contrôle manuel et états réels |
| CU-37 | EF-26 | WF-07, WF-12 | Recherche et filtres | URL et sélecteur à implémenter |
| CU-38 | EF-27 | WF-09, WF-18, WF-21 | Historiques | Should : droits fins |
| CU-39 | EF-29 | WF-24 | Notification (spécification) | Could : hors dessin obligatoire |
| CU-40 | EF-30 | WF-04 | Export (inventaire seulement) | Could : hors dessin obligatoire |
| CU-41 | EF-39, EF-44 | WF-09 | Abandon (spécification) | Should : signalement et décision distincts |
| CU-42 | EF-15, EF-34, EF-35, EF-39, EF-45 | WF-09 | Annulation (spécification) | Dialogue selon phase et rôle |

42 CU référencés ; 46 EF par jointure avec EF-02 transversal ; CU-39/40 facultatifs, CU-25/38/41 Should. Le détail des RG/CA/T reste dans la [matrice métier](../02-requirements/05-traceability-matrix.md). Tous les cas ne sont pas dessinés dans leurs variantes. Aucun changement de périmètre.
## Architecture frontend v0.17

[FE-01–12, 27 MF, 42 CU, 93 opérations et CT](../04-architecture/frontend-design/06-traceabilite.md). FE-11 ajoute API-E93 ↔ CU-23/EF-17/CA-17/RG05/RG26/CT-03 ; suppression uniquement sans historique ni dépendance et compteurs nuls. Cas serveur à spécifier ; FET-11 candidat. CT-09 et FE-O02–12 ouverts, aucune preuve d’exécution. Les maquettes et autres décisions sont conservées.
