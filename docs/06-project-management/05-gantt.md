# Gantt capacitaire — baseline individuelle
24 h productives/semaine / 6 h par JH = 4 JH/semaine ; sprint 2 semaines = 8 JH. Ordre topologique séquentiel, capacité d’une seule personne. 188 JH =1128 h ; réserve plafond(188×0,15)=29 JH (174 h). Total 217 JH=1302 h. 47 semaines hors réserve, 54,25 avec ; horizon discret 28 sprints (56 semaines, 224 JH, 7 JH libres). Réserve débute au milieu de S24 : 4 JH base, 4 réserve ; S25–27 8 réserve chacune, S28 1 réserve + 7 libres. Pas de date calendaire imposée ni congés externes intégrés. Date de départ et disponibilité réelle à confirmer avant phase 7.
| Lot | Livrable | JH | Début JH (inclus) | Fin JH (exclue) | Sprint début | Sprint fin |
| --- | --- | --- | --- | --- | --- | --- |
| A | Cadrage professionnel et arbitrages | 5 | 0 | 5 | 1 | 1 |
| B | Socle monorepo, MySQL, contrats, CI | 10 | 5 | 15 | 1 | 2 |
| C | Identity : comptes, sessions, RBAC | 13 | 15 | 28 | 2 | 4 |
| D | Design system, shells et composants UI | 8 | 28 | 36 | 4 | 5 |
| E | Reception : clients, catégories, appareils | 9 | 36 | 45 | 5 | 6 |
| F | Dossiers : réception, affectation, état | 10 | 45 | 55 | 6 | 7 |
| G | Diagnostic et tarifs historiques | 9 | 55 | 64 | 7 | 8 |
| H | Quotes : lignes, versions, accords | 14 | 64 | 78 | 9 | 10 |
| I | Stock : catalogue, mouvements, CUMP | 11 | 78 | 89 | 10 | 12 |
| J | D44 : lots, demandes et relance | 13 | 89 | 102 | 12 | 13 |
| K | Interventions, tests, reprise | 12 | 102 | 114 | 13 | 15 |
| L | Exceptions, annulation et abandon | 7 | 114 | 121 | 15 | 16 |
| M | Finance : coûts, finalisation, D43 | 16 | 121 | 137 | 16 | 18 |
| N | Paiements, corrections, restitution | 13 | 137 | 150 | 18 | 19 |
| O | Portail et documents autorisés | 9 | 150 | 159 | 19 | 20 |
| P | Recherche, KPI et historiques | 8 | 159 | 167 | 20 | 21 |
| Q | Recette intégrée, sécurité, charge, UX | 13 | 167 | 180 | 21 | 23 |
| R | Staging, restauration, livraison pilote | 8 | 180 | 188 | 23 | 24 |
| Réserve | Marge de projet | 29 | 188 | 217 | 24 | 28 |
## Vue Gantt par sprint
Chaque chiffre indique le JH de travail alloué au sprint, point = aucun. La réserve est hors lots.
```text
Lot      01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28
A         5  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
B         3  7  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
C         ·  1  8  4  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
D         ·  ·  ·  4  4  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
E         ·  ·  ·  ·  4  5  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
F         ·  ·  ·  ·  ·  3  7  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
G         ·  ·  ·  ·  ·  ·  1  8  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
H         ·  ·  ·  ·  ·  ·  ·  ·  8  6  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
I         ·  ·  ·  ·  ·  ·  ·  ·  ·  2  8  1  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
J         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  7  6  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
K         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  2  8  2  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
L         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  6  1  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
M         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  7  8  1  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
N         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  7  6  ·  ·  ·  ·  ·  ·  ·  ·  ·
O         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  2  7  ·  ·  ·  ·  ·  ·  ·  ·
P         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  1  7  ·  ·  ·  ·  ·  ·  ·
Q         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  1  8  4  ·  ·  ·  ·  ·
R         ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  4  4  ·  ·  ·  ·
Réserve   ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  4  8  8  8  1
```
[CSV détaillé](gantt.csv). Reprévision à chaque sprint avec capacité observée ; les objectifs narratifs ne sont pas automatiquement recalculés.
