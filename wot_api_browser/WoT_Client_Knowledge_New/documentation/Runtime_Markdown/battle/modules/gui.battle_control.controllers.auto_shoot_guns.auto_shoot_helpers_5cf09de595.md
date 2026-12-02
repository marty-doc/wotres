# gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers
- **Objects:** 8
- **Updated:** 2026-12-02 11:03:59

## Objects

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AUTO_SHOOT_DEV_BURST_CLAMP", 
    "AUTO_SHOOT_DEV_KEYS", 
    "AutoShootDevCommand", 
    "Enum", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AUTO_SHOOT_DEV_BURST_CLAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AUTO_SHOOT_DEV_KEYS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLAMP_BURST", 
    "RATE_DOWN", 
    "RATE_SPEED_DOWN", 
    "RATE_SPEED_UP", 
    "RATE_UP", 
    "RESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.AutoShootDevCommand._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.auto_shoot_guns.auto_shoot_helpers.Enum._convert (Runtime class dictionary)