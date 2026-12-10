# Estimation PERT et chemin critique
t=(O+4M+P)/6, charge de lot = plafond(t). JH=6h productives. PERT réseau en jours de travail théoriques avec ressources disponibles pour branches parallèles, sans réserve, sans contraintes calendaires ni attente externe. Forward pass ES=max(EF prédécesseurs), EF=ES+t ; backward pass LF=min(LS successeurs) ou fin R, LS=LF−t ; marge LS−ES, tolérance numérique.
| Lot | Prédécesseurs | O | M | P | t | JH | ES | EF | LS | LF | Marge | Critique |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | — | 2 | 4 | 8 | 4,33 | 5 | 0,00 | 4,33 | -0,00 | 4,33 | 0,00 | Oui |
| B | A | 6 | 9 | 15 | 9,50 | 10 | 4,33 | 13,83 | 4,33 | 13,83 | 0,00 | Oui |
| C | B | 8 | 12 | 22 | 13,00 | 13 | 13,83 | 26,83 | 13,83 | 26,83 | 0,00 | Oui |
| D | B | 4 | 7 | 13 | 7,50 | 8 | 13,83 | 21,33 | 19,33 | 26,83 | 5,50 | Non |
| E | C, D | 5 | 8 | 14 | 8,50 | 9 | 26,83 | 35,33 | 26,83 | 35,33 | 0,00 | Oui |
| F | E | 6 | 9 | 15 | 9,50 | 10 | 35,33 | 44,83 | 35,33 | 44,83 | 0,00 | Oui |
| G | F | 5 | 8 | 14 | 8,50 | 9 | 44,83 | 53,33 | 44,83 | 53,33 | 0,00 | Oui |
| H | G | 8 | 13 | 23 | 13,83 | 14 | 53,33 | 67,17 | 53,33 | 67,17 | 0,00 | Oui |
| I | B, C, D | 6 | 10 | 18 | 10,67 | 11 | 26,83 | 37,50 | 56,50 | 67,17 | 29,67 | Non |
| J | H, I | 8 | 12 | 22 | 13,00 | 13 | 67,17 | 80,17 | 67,17 | 80,17 | 0,00 | Oui |
| K | J | 7 | 11 | 21 | 12,00 | 12 | 80,17 | 92,17 | 80,17 | 92,17 | 0,00 | Oui |
| L | K | 4 | 6 | 14 | 7,00 | 7 | 92,17 | 99,17 | 92,17 | 99,17 | 0,00 | Oui |
| M | L, H, I | 10 | 15 | 26 | 16,00 | 16 | 99,17 | 115,17 | 99,17 | 115,17 | 0,00 | Oui |
| N | M | 8 | 12 | 22 | 13,00 | 13 | 115,17 | 128,17 | 115,17 | 128,17 | 0,00 | Oui |
| O | N | 5 | 8 | 14 | 8,50 | 9 | 128,17 | 136,67 | 128,17 | 136,67 | 0,00 | Oui |
| P | F, N | 4 | 7 | 13 | 7,50 | 8 | 128,17 | 135,67 | 129,17 | 136,67 | 1,00 | Non |
| Q | O, P | 8 | 12 | 22 | 13,00 | 13 | 136,67 | 149,67 | 136,67 | 149,67 | 0,00 | Oui |
| R | Q | 4 | 7 | 13 | 7,50 | 8 | 149,67 | 157,17 | 149,67 | 157,17 | 0,00 | Oui |
Totaux O=108, M=170, P=309, t=182,83, charge=188. Correction de transcription du tableau initial : P=309, non 299 ; calcul PERT inchangé.
**Chemin critique : A → B → C → E → F → G → H → J → K → L → M → N → O → Q → R — 157,17 jours théoriques.** D : 5,50 ; I : 29,67 ; P : 1,00 jours de marge. Ce n’est pas une durée solo.
```mermaid
flowchart TD
  A["A · Cadrage professionnel et arbitrages · 4,33"]
  B["B · Socle monorepo, MySQL, contrats, CI · 9,50"]
  C["C · Identity : comptes, sessions, RBAC · 13,00"]
  D["D · Design system, shells et composants UI · 7,50"]
  E["E · Reception : clients, catégories, appareils · 8,50"]
  F["F · Dossiers : réception, affectation, état · 9,50"]
  G["G · Diagnostic et tarifs historiques · 8,50"]
  H["H · Quotes : lignes, versions, accords · 13,83"]
  I["I · Stock : catalogue, mouvements, CUMP · 10,67"]
  J["J · D44 : lots, demandes et relance · 13,00"]
  K["K · Interventions, tests, reprise · 12,00"]
  L["L · Exceptions, annulation et abandon · 7,00"]
  M["M · Finance : coûts, finalisation, D43 · 16,00"]
  N["N · Paiements, corrections, restitution · 13,00"]
  O["O · Portail et documents autorisés · 8,50"]
  P["P · Recherche, KPI et historiques · 7,50"]
  Q["Q · Recette intégrée, sécurité, charge, UX · 13,00"]
  R["R · Staging, restauration, livraison pilote · 7,50"]
  A --> B
  B --> C
  B --> D
  C --> E
  D --> E
  E --> F
  F --> G
  G --> H
  B --> I
  C --> I
  D --> I
  H --> J
  I --> J
  J --> K
  K --> L
  L --> M
  H --> M
  I --> M
  M --> N
  N --> O
  F --> P
  N --> P
  O --> Q
  P --> Q
  Q --> R
  classDef critical fill:#DBEAFE,stroke:#1D4ED8,color:#14243A
  class A,B,C,E,F,G,H,J,K,L,M,N,O,Q,R critical
```
