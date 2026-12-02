# gui.battle_control.controllers.consumables

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.battle_control.controllers.consumables
- **Objects:** 5
- **Updated:** 2026-12-02 11:04:01

## Objects

### gui.battle_control.controllers.consumables

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/consumables/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_EQUIPMENT_CONTROLLERS", 
    "_REPLAY_EQUIPMENT_CONTROLLERS", 
    "absolute_import", 
    "ammo_ctrl", 
    "createAmmoCtrl", 
    "createEquipmentCtrl", 
    "createOptDevicesCtrl", 
    "equipment_ctrl", 
    "extendEquipmentController", 
    "opt_device_in_battle", 
    "opt_device_sound_ctrl", 
    "opt_devices_ctrl"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.consumables.createAmmoCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.battle_control.controllers.consumables.createEquipmentCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.createOptDevicesCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (setup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.battle_control.controllers.consumables.extendEquipmentController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (equipmentItems, replayEquipmentItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.battle_control.controllers.consumables - **IMPORTS** -> gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.consumables - **IMPORTS** -> gui.battle_control.controllers.consumables.opt_devices_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.consumables - **IMPORTS** -> gui.battle_control.controllers.consumables.opt_device_in_battle (Runtime module namespace reference)
- gui.battle_control.controllers.consumables - **IMPORTS** -> gui.battle_control.controllers.consumables.opt_device_sound_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.consumables - **IMPORTS** -> gui.battle_control.controllers.consumables.ammo_ctrl (Runtime module namespace reference)