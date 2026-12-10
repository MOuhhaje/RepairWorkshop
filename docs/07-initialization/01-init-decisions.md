# Registre INIT-01–12
Validation explicite du porteur du projet, 10 décembre 2026. 
| ID | Décision | Traçabilité | Portée / limite | Statut |
| --- | --- | --- | --- | --- |
| INIT-01 | Conserver toutes les branches technologiques AT et CG validées. | AT-01–16, CG-01–08, GP-14 | Aucune migration de branche implicite. | Validé |
| INIT-02 | Retenir les versions correctives proposées sous réserve du contrôle final de sécurité et compatibilité. | OP-01, OP-O01 | Versions de référence conditionnelles, pas encore verrouillées. | Validé |
| INIT-03 | Utiliser Docker Compose comme environnement de référence. | AT-15, OP-07 | Pas de dépendance obligatoire aux runtimes natifs de l’hôte. | Validé |
| INIT-04 | Conserver les sept services et les deux réseaux privés prévus par AG/OP. | AG-07–12, OP-07 | Ports, SAPI, images et digests effectifs à vérifier. | Validé |
| INIT-05 | Initialiser Laravel et React séparément dans le même monorepo. | AG-05/06 | Cible backend/ et frontend/ ; aucune création ici. | Validé |
| INIT-06 | Configurer TypeScript strict et les alias sans dépendre de baseUrl. | AT-04, FE-09 | Résolution cohérente TS/Vite/Vitest ; build à vérifier. | Validé |
| INIT-07 | Intégrer Tailwind v4, shadcn/ui avec registry Base UI et la charte v2.0. | AT-07, CG-05/06 | Composants générés versionnés ; pas de Radix redondant. | Validé |
| INIT-08 | Verrouiller les versions, les lockfiles et les images Docker. | OP-01 | Résolution initiale puis installations reproductibles ; digests non fixés. | Validé |
| INIT-09 | Mettre en place les contrôles qualité et GitHub Actions, sans déploiement prématuré. | OP-02–06/11/12 | CI réelle avant fusion ; aucun déploiement autorisé. | Validé |
| INIT-10 | Préserver OpenAPI, le MPD et tous les arbitrages métier ouverts. | GP-04–11, D45 | Pas de migration, d’extension de contrat ni de nouveau droit. | Validé |
| INIT-11 | Conserver le workflow de recette du prototype séparément de la future CI. | GP-13, OP-11 | prototype-ux.yml inchangé. | Validé |
| INIT-12 | Exécuter les 16 contrôles FT avant de déclarer le socle opérationnel. | OP-03/04/07, GP-08 | 0/16 exécuté à ce stade ; preuves requises. | Validé |
La validation de la conception du socle ne prouve pas sa disponibilité ni sa compatibilité exécutée. Phase 7.2 à lancer séparément. Aucun accord implicite sur les modalités D38/D43/D44/D45, SEC-O/TR-O/FE-O/OP-O ou O12. INIT-02 ne vaut pas gel définitif des versions correctives, INIT-04 n’impose pas un paramètre réseau Docker internal:true sans analyse, INIT-09 n’autorise ni déploiement ni changement de réglage GitHub.


## INIT-R02 — révision professionnelle validée
[Décision et architecture Next.js](../04-architecture/frontend-design/10-init-r02-nextjs.md) : Next 16.5.1 App Router remplace Vite et React Router applicatifs. Mentions antérieures correspondantes historiques ; URL métier et règles intactes. Cahier OFPPT distinct, non bloquant pour le produit. Validation réelle à établir.
