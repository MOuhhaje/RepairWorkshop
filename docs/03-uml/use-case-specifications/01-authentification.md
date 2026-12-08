# DCU-01 — Authentification et administration — v0.7

[Conditions et exceptions communes](00-common-conditions.md) · [Diagramme PlantUML](../use-case-diagrams/01-authentification.puml) · [SVG](../use-case-diagrams/01-authentification.svg)

## CU-01 — Ouvrir et fermer une session

| Champ | Description |
| --- | --- |
| Objectif | Ouvrir ou terminer une session sans élargir les droits. |
| Acteurs | Tous les utilisateurs inscrits |
| Priorité | M |
| Déclencheur | Soumission des identifiants ou demande de déconnexion. |
| Préconditions | Compte existant pour connexion ; session pour déconnexion. Client non vérifié limité au parcours de vérification. Conditions communes applicables. |
| EF | EF-01 |
| CA | CA-01 |

**Scénario nominal**

1. Utilisateur saisit e-mail et mot de passe.
2. Système valide identifiants et activité.
3. Système établit session et rôle unique.
4. Système dirige vers espace autorisé selon vérification.

**Scénarios alternatifs :** Déconnexion : invalider session, revenir à écran public. Client non vérifié : accès vérification uniquement.

**Exceptions :** Identifiants invalides, compte désactivé, session expirée ou serveur indisponible : aucun accès protégé. Exceptions communes applicables.

**Postconditions :** Session créée ou invalidée ; droits inchangés.

**Règles métier / contraintes :** RG01, RG02, RG03, RG57.

**Critères vérifiables :** Identifiants valides ouvrent session ; compte désactivé refusé ; après déconnexion accès protégé refusé.

**Tests proposés :** T09, T10.

**Précisions résiduelles :** Mécanisme session à définir en architecture.

---

**Complément normatif v0.11 :** D39/RG80 : compte inactif interdit d'accès protégé ; révocation technique des sessions à définir.

## CU-02 — S'inscrire

| Champ | Description |
| --- | --- |
| Objectif | Créer un compte client autonome sans récupérer l'historique. |
| Acteurs | Visiteur |
| Priorité | M |
| Déclencheur | Soumission du formulaire public. |
| Préconditions | Visiteur ; données valides ; e-mail de compte unique. Conditions communes applicables. |
| EF | EF-31 |
| CA | CA-31 |

**Scénario nominal**

1. Visiteur renseigne informations.
2. Système vérifie unicité et valide.
3. Système crée compte CLIENT non vérifié avec secret protégé.
4. Système crée nouvelle fiche selon convention MVP.
5. Système déclenche AUX-01 envoi lien.
6. Système informe de la vérification nécessaire.

**Scénarios alternatifs :** Coordonnées identiques à ancienne fiche : aucun rattachement. Échec messagerie après création : compte reste non vérifié, renvoi à prévoir.

**Exceptions :** Doublon e-mail, données invalides, tentative rôle interne, échec technique : aucune élévation de privilège. Exceptions communes applicables.

**Postconditions :** Compte CLIENT non vérifié ; accès métier bloqué ; aucun dossier historique lié.

**Règles métier / contraintes :** RG01, RG02, RG43, RG44, RG57, RG65.

**Critères vérifiables :** Inscription ne crée jamais de rôle interne ; doublon refusé ; nouvelle fiche distincte.

**Tests proposés :** T21, T22, T46.

**Précisions résiduelles :** Durée de lien et politique de renvoi à fixer.

---

## CU-03 — Vérifier son adresse e-mail

| Champ | Description |
| --- | --- |
| Objectif | Confirmer l'adresse e-mail du compte client. |
| Acteurs | Client inscrit |
| Priorité | M |
| Déclencheur | Ouverture du lien de confirmation. |
| Préconditions | Compte existant actif ; lien authentique, lié au compte, temporaire et non utilisé. Conditions communes applicables. |
| EF | EF-31 |
| CA | CA-31 |

**Scénario nominal**

1. Client ouvre le lien.
2. Système contrôle identité du lien, échéance, association et activité du compte.
3. Système enregistre la vérification.
4. Système invalide l'usage du lien et confirme.

**Scénarios alternatifs :** Compte déjà vérifié : message informatif sans nouvel effet.

**Exceptions :** Lien expiré, falsifié, destiné à autre compte ou réutilisé : aucune nouvelle validation. Exceptions communes applicables.

**Postconditions :** Compte vérifié, accès après authentification ; aucun ancien dossier rattaché.

**Règles métier / contraintes :** RG04, RG43, RG44, RG57, RG65.

**Critères vérifiables :** Lien valide vérifie uniquement compte cible ; lien expiré/réutilisé refusé ; ouverture de dossier possible sous autres conditions.

**Tests proposés :** T22, T46, T60.

**Précisions résiduelles :** Durée et mécanisme technique à définir.

---

**Complément normatif v0.11 :** D39/RG80 : compte actif requis même pour vérification ; lien valide sur compte inactif refusé ; réactivation sans changement d'adresse conserve la vérification.

## CU-04 — Gérer les comptes internes et l'activation des comptes clients

| Champ | Description |
| --- | --- |
| Objectif | Administrer les comptes internes. |
| Acteurs | Gérant |
| Priorité | M |
| Déclencheur | Demande de gestion de compte. |
| Préconditions | Gérant actif ; rôle unique autorisé. Conditions communes applicables. |
| EF | EF-03 |
| CA | CA-03 |

**Scénario nominal**

1. Gérant consulte liste.
2. Saisit données et rôle interne unique.
3. Système valide unicité et droits.
4. Enregistre compte.
5. Confirme.

**Scénarios alternatifs :** Lecture, modification autorisée, activation ou désactivation sans effacement historique.

**Exceptions :** Doublon, cumul de rôles, rôle invalide, accès non gérant. Exceptions communes applicables.

**Postconditions :** Compte créé/actualisé ; désactivé ne peut accéder aux opérations protégées.

**Règles métier / contraintes :** RG01, RG02, RG03, RG58.

**Critères vérifiables :** E-mail dupliqué et rôles multiples refusés ; compte désactivé bloqué.

**Tests proposés :** T10, T47.

**Précisions résiduelles :** Protection du dernier gérant actif à préciser.

**Complément normatif v0.11 :** D39/RG80 : gérant seul active/désactive comptes internes et clients. Sélectionne compte, contrôle acteur actif et rôle, enregistre changement et trace ; aucune suppression. Client existant conserve historique/dette, technicien affectation inchangée. Autres rôles refusés. Création interne et rôle unique inchangés. Protection dernier gérant, changement d'e-mail et sessions restent ouverts.

