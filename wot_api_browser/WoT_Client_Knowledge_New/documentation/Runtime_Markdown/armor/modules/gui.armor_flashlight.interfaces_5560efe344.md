# gui.armor_flashlight.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.armor_flashlight.interfaces
- **Objects:** 5
- **Updated:** 2026-12-02 11:03:51

## Objects

### gui.armor_flashlight.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/armor_flashlight/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IArmorFlashlightBattleController"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addHideReason", 
    "removeHideReason", 
    "toggle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.addHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.removeHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.toggle (Runtime class dictionary)
- gui.armor_flashlight.interfaces.IArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.interfaces.IArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)