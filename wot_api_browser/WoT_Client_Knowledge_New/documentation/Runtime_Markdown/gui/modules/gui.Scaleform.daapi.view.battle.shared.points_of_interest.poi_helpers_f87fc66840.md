# gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers
- **Objects:** 4
- **Updated:** 2026-12-02 11:00:51

## Objects

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/poi_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "PoiEquipmentNamesByPoiType", 
    "PoiTypesByPoiEquipmentName", 
    "absolute_import", 
    "division", 
    "getPoiCooldownProgress", 
    "getPoiEquipmentByType", 
    "getPoiTypeByEquipment", 
    "typing", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers.getPoiCooldownProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (poiState)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers.getPoiEquipmentByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (poiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers.getPoiTypeByEquipment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipment)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.poi_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)