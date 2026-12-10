# Design tokens — RepairFlow v2.0
CG-01/02/04/05. Tokens Tailwind 4 / shadcn à centraliser dans CSS à l'initialisation ; aucun fichier de configuration production créé. Le prototype utilise CSS natif.

| Token CSS | Light | Dark |
| --- | --- | --- |
| background | #F6F8FB | #101827 |
| foreground | #14243A | #F1F5F9 |
| card / popover | #FFFFFF | #182437 |
| card-foreground / popover-foreground | #14243A | #F1F5F9 |
| primary | #1D4ED8 | #93C5FD |
| primary-foreground | #FFFFFF | #14243A |
| secondary / muted | #EDF2F7 | #24344A |
| secondary-foreground | #14243A | #F1F5F9 |
| muted-foreground | #526175 | #A5B4C7 |
| accent | #F4A261 | #F4A261 |
| accent-foreground | #422006 | #422006 |
| border | #E2E8F0 | #35465D |
| input | #8492A6 | #64748B |
| destructive | #B91C1C | #F87171 |
| destructive-foreground | #FFFFFF | #14243A |
| ring | #2563EB | #93C5FD |
| sidebar | #14243A | #0B1220 |
| sidebar-foreground | #E2E8F0 | #E2E8F0 |
| sidebar-active | #294364 | #294364 |
| sidebar-indicator | #F4A261 | #F4A261 |

| Statut | Texte clair | Fond clair | Texte sombre | Fond sombre |
| --- | --- | --- | --- | --- |
| Succès | #047857 | #D1FAE5 | #86EFAC | #143D2D |
| Attente / avertissement | #92400E | #FEF3C7 | #FCD34D | #422A12 |
| Information / en cours | #1D4ED8 | #DBEAFE | #BFDBFE | #1E3A5F |
| Danger | #B91C1C | #FEE2E2 | #FCA5A5 | #491F29 |
| Neutre | #475569 | #F1F5F9 | #CBD5E1 | #24344A |
| Diagnostic | #6D28D9 | #F3E8FF | #D8B4FE | #38245B |

Mode system résout prefers-color-scheme et réagit aux changements ; préférence locale thème uniquement, jamais session ou secret. Classe dark ou attribut data-theme à choisir lors de l'intégration Tailwind. La nomenclature --muted-surface du prototype correspond au token --muted cible. Police Geist, Arial fallback ; références et identifiants Geist Mono, monospace fallback. Fontsource local envisagé, pas de téléchargement ni police intégrée. Rayons sm 8/md 10/lg 12/xl 16 px ; espacement 4/8/12/16/24/32/48 ; header 64, sidebar 256/72, champs 40–44 px. 
## Contrastes arithmétiques
| Paire | Texte / fond | Ratio |
| --- | --- | --- |
| Blanc / Electric Blue | #FFFFFF / #1D4ED8 | 6.70:1 |
| Navy / blanc | #14243A / #FFFFFF | 15.63:1 |
| Steel Gray / blanc | #526175 / #FFFFFF | 6.31:1 |
| Texte sombre / Copper Orange | #422006 / #F4A261 | 7.07:1 |
| Texte clair / fond sombre | #F1F5F9 / #101827 | 16.22:1 |
| Primary sombre | #14243A / #93C5FD | 8.67:1 |
| Destructive sombre | #14243A / #F87171 | 5.65:1 |
| Bordure champ clair | #8492A6 / #FFFFFF | 3.16:1 |
| Bordure champ sombre | #64748B / #182437 | 3.28:1 |
| Succès clair | #047857 / #D1FAE5 | 4.84:1 |
| Succès sombre | #86EFAC / #143D2D | 8.62:1 |
| Attente / avertissement clair | #92400E / #FEF3C7 | 6.37:1 |
| Attente / avertissement sombre | #FCD34D / #422A12 | 9.27:1 |
| Information / en cours clair | #1D4ED8 / #DBEAFE | 5.49:1 |
| Information / en cours sombre | #BFDBFE / #1E3A5F | 8.10:1 |
| Danger clair | #B91C1C / #FEE2E2 | 5.30:1 |
| Danger sombre | #FCA5A5 / #491F29 | 7.32:1 |
| Neutre clair | #475569 / #F1F5F9 | 6.92:1 |
| Neutre sombre | #CBD5E1 / #24344A | 8.49:1 |
| Diagnostic clair | #6D28D9 / #F3E8FF | 6.02:1 |
| Diagnostic sombre | #D8B4FE / #38245B | 7.56:1 |
Texte courant cible AA 4,5:1 ; bordures de contrôle 3:1 lorsqu'elles sont nécessaires. Les ratios sont calculés sur les couleurs unies, sans transparence ; aucune conformité globale WCAG ou preuve navigateur. Les séparateurs décoratifs ne sont pas des bordures de champs. Contrôler focus, disabled, hover et toutes les compositions.
