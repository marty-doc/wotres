# frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers
- **Objects:** 3
- **Updated:** 2026-12-02 10:59:04

## Objects

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/status_notifications/frontline_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "absolute_import", 
    "getEquipmentById", 
    "getSmokeDataByPredicate", 
    "vehicles"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers.getEquipmentById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers.getSmokeDataByPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (smokeInfo, teamPredicate, postEffectPredicate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.status_notifications.frontline_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)