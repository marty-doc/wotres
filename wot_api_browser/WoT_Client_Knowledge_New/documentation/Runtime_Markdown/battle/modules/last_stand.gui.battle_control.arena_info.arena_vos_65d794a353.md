# last_stand.gui.battle_control.arena_info.arena_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.arena_info.arena_vos
- **Objects:** 8
- **Updated:** 2026-12-02 11:20:25

## Objects

### last_stand.gui.battle_control.arena_info.arena_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/arena_info/arena_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Enum", 
    "LSKeys", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.LSKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.LSKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.arena_info.arena_vos.LSKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.arena_vos.LSKeys._member_type_ (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getSortingKeys (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.LSKeys - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.arena_vos.LSKeys.getKeys (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.arena_vos.Enum - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.arena_vos.Enum._member_type_ (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.arena_vos.Enum - **DECLARES_METHOD** -> last_stand.gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)