# gui.battle_control.controllers.spam_protection.cooldown_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.battle_control.controllers.spam_protection.cooldown_manager
- **Objects:** 6
- **Updated:** 2026-12-02 11:04:15

## Objects

### gui.battle_control.controllers.spam_protection.cooldown_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_COOLDOWN", 
    "SpamCooldownManager", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.cooldown_manager.DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "isInProcess", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.process

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.isInProcess (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.process (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager - **DECLARES_METHOD** -> gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.destroy (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.cooldown_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.spam_protection.cooldown_manager - **IMPORTS** -> typing (Runtime module namespace reference)