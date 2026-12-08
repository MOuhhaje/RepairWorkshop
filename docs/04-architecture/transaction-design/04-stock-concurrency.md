# Stock et CUMP — TR-07/08
TX09/11 verrou dossier/version et pièces triées ; relire besoins restants, sorties et réserves valides. Toutes références ou zéro nouvelle réserve, accord conservé ; zéro besoin admissible sans lignes. Panne/config absente ≠ insuffisance normale. TX12 partage mêmes verrous. 
| Fait | Physique | Réservé | Coût |
| --- | --- | --- | --- |
| Entrée | +q | inchangé | recalcul CUMP |
| Réservation | inchangé | +q | inchangé |
| Sortie réservée | -q | -q | coût historique courant |
| Libération | inchangé | -q | inchangé |
| Retour | +q | inchangé | coût historique sortie, recomposer CUMP |
| Perte stock/ajustement moins | -q | inchangé | coût courant, disponible suffisant |
| Perte après sortie | inchangé | inchangé | origine liée |
| Ajustement plus | +q | inchangé | coût justifié |
0 <= réservé <= physique ; disponible = physique - réservé ; restant = initial - sorties - libérations ; retours + pertes liées <= sortie. Verrou origine/pièce, aucune deuxième décrémentation perte après sortie. D38-A–F exact DECIMAL, HALF_UP 6 CUMP, 2 MAD par poste, CUMP zéro si physique nul. Mouvements + compteurs + historique atomiques. E93 verrou pièce et vérifie zéro stock et aucune dépendance/historique ; création de toute dépendance (devis/demande/etc.) prend même verrou. Écart journal/compteur signalé au G, jamais correction silencieuse. DTR-03.
