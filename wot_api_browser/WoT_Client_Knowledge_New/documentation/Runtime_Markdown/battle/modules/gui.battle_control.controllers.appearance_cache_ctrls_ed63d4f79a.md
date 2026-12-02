# gui.battle_control.controllers.appearance_cache_ctrls

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.appearance_cache_ctrls
- **Objects:** 3
- **Updated:** 2026-12-02 11:03:58

## Objects

### gui.battle_control.controllers.appearance_cache_ctrls

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "absolute_import", 
    "default_appearance_cache_ctrl", 
    "event_appearance_cache_ctrl", 
    "getWholeVehModels", 
    "itervalues", 
    "maps_training_appearance_cache_ctrl", 
    "vehicles"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.appearance_cache_ctrls.getWholeVehModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.appearance_cache_ctrls.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.appearance_cache_ctrls - **IMPORTS** -> gui.battle_control.controllers.appearance_cache_ctrls.event_appearance_cache_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls - **IMPORTS** -> gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls - **IMPORTS** -> gui.battle_control.controllers.appearance_cache_ctrls.maps_training_appearance_cache_ctrl (Runtime module namespace reference)