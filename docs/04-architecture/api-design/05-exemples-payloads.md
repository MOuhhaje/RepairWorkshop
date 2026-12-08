# Exemples de contrats

Données fictives, indépendantes (pas un seul dossier chronologique). Les preuves/taux sont des références illustratives, pas des formats validés.

## Authenticate

`POST /login`

**request**

```json
{
  "email": "client@example.test",
  "mot_de_passe": "exemple-non-reel"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "nom": "Exemple",
    "prenom": "Client",
    "email": "client@example.test",
    "role": "CLIENT",
    "actif": true,
    "email_verifie_le": null
  }
}
```

## OpenRepairCase

`POST /api/v1/repair-cases`

**request**

```json
{
  "appareil_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
  "motif_depot": "Ne démarre plus"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "reference": "DOS-2026-0042",
    "appareil_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "recu_le": "2026-12-08T16:30:00.000000Z",
    "avancement": "RECU",
    "resultat": "NON_DETERMINE",
    "technicien_id": null,
    "motif_depot": "Ne démarre plus"
  }
}
```

## AcceptDiagnosticTerms

`POST /api/v1/portal/repair-cases/{repair_case}/diagnostic-consent`

**request**

```json
{
  "version_conditions": "diagnostic-v1",
  "montant_presente": "100.00"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "montant_accepte": "100.00",
    "accepte_le": "2026-12-08T16:30:00.000000Z",
    "version_conditions": "diagnostic-v1"
  }
}
```

## DecideQuote

`POST /api/v1/portal/repair-cases/{repair_case}/quote-versions/{version}/decision`

**request**

```json
{
  "choix": "ACCEPTE"
}
```

**response**

```json
{
  "data": {
    "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "choix": "ACCEPTE",
    "decide_le": "2026-12-08T16:30:00.000000Z",
    "avancement": "ATTENTE_PIECES",
    "reservation": "INSUFFISANTE"
  }
}
```

## ApplyQuoteDiscount

`PUT /api/v1/quote-versions/{version}/discount`

**request**

```json
{
  "remise": "50.00"
}
```

## RecordStockMovement

`POST /api/v1/stock-movements`

**request**

```json
{
  "type": "SORTIE",
  "piece_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
  "quantite": 4,
  "reservation_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
  "intervention_id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
  "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "piece_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "type": "SORTIE",
    "quantite": 4,
    "cout_unitaire_historique": "110.000000",
    "date_mouvement": "2026-12-08T16:30:00.000000Z",
    "sortie_origine_id": null,
    "responsable_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "motif": null
  }
}
```

## RecordActualExpense

`POST /api/v1/repair-cases/{repair_case}/actual-expenses`

**request**

```json
{
  "nature": "MAIN_OEUVRE",
  "libelle": "Travail effectif",
  "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
  "justificatif": {
    "reference": "preuve-exemple"
  },
  "preuve_autorisation": {
    "reference": "accord-exemple"
  },
  "duree_minutes": 90,
  "reference_taux_autorise": "taux-historique-exemple"
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "nature": "MAIN_OEUVRE",
    "libelle": "Travail effectif",
    "montant": "180.00",
    "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "version_id": "01ARZ3NDEKTSV4RRFFQ69G5FAW"
  }
}
```

## FinalizeAmount

`POST /api/v1/repair-cases/{repair_case}/financial-situation`

**error**

```json
{
  "type": "/problems/accepted-cap-exceeded",
  "title": "Plafond dépassé",
  "status": 409,
  "code": "ACCEPTED_CAP_EXCEEDED",
  "detail": "Les frais admissibles dépassent le dernier devis accepté.",
  "request_id": "req-exemple-01"
}
```

## RecordCashPayment

`POST /api/v1/financial-situations/{financial_situation}/payments`

**request**

```json
{
  "montant_recu": "550.00",
  "confirmation_encaissement": true
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "montant": "550.00",
    "mode": "ESPECES",
    "encaisse_le": "2026-12-08T16:30:00.000000Z",
    "reference_recu": "REC-0042",
    "invalide_le": null
  }
}
```

## CorrectPayment

`POST /api/v1/payments/{payment}/correction`

**request**

```json
{
  "type": "REMBOURSEMENT",
  "motif": "Remboursement autorisé",
  "decision_dette": "MAINTIEN",
  "confirmation_remboursement": true,
  "preuve": {
    "reference": "preuve-exemple"
  }
}
```

**response**

```json
{
  "data": {
    "id": "01ARZ3NDEKTSV4RRFFQ69G5FAW",
    "paiement_id": "01ARZ3NDEKTSV4RRFFQ69G5FAX",
    "type": "REMBOURSEMENT",
    "montant": "550.00",
    "decision_dette": "MAINTIEN",
    "corrige_le": "2026-12-08T16:30:00.000000Z",
    "motif": "Remboursement autorisé"
  }
}
```

## RectifyAmount

`POST /api/v1/financial-situations/{financial_situation}/amount-rectifications`

**request**

```json
{
  "motif": "Rectification justifiée avant paiement",
  "justificatifs": [
    {
      "reference": "preuve-exemple"
    }
  ]
}
```

**error**

```json
{
  "type": "/problems/rectification-forbidden",
  "title": "Rectification interdite",
  "status": 409,
  "code": "RECTIFICATION_FORBIDDEN",
  "detail": "Un paiement historique existe.",
  "request_id": "req-exemple-02"
}
```

## ReturnDevice

`POST /api/v1/repair-cases/{repair_case}/return`

**request**

```json
{
  "confirmation_remise": true
}
```

**response**

```json
{
  "data": {
    "dossier_id": "01ARZ3NDEKTSV4RRFFQ69G5FAV",
    "restitue_le": "2026-12-08T16:30:00.000000Z",
    "resultat_conserve": "SUCCES",
    "avancement": "CLOTURE"
  }
}
```

## ListRepairCases

`GET /api/v1/repair-cases`

**response**

```json
{
  "data": [],
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 0,
    "last_page": 1
  }
}
```


## API-E93 — suppression conditionnelle d’une pièce (FE-11)

`DELETE /api/v1/parts/01ARZ3NDEKTSV4RRFFQ69G5FAV` — session G/S active et CSRF, aucun corps. 204 sans corps si admissible. Exemple de refus 409 :

```json
{"type":"/problems/part-delete-forbidden","title":"Suppression impossible","status":409,"code":"PART_DELETE_FORBIDDEN","detail":"La référence ne peut pas être supprimée : historique, dépendance ou stock non nul.","request_id":"req-exemple-93"}
```
