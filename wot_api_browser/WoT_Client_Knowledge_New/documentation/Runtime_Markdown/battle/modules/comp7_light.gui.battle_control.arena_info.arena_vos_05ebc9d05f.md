# comp7_light.gui.battle_control.arena_info.arena_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.battle_control.arena_info.arena_vos
- **Objects:** 11
- **Updated:** 2026-12-02 10:58:37

## Objects

### comp7_light.gui.battle_control.arena_info.arena_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/battle_control/arena_info/arena_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Comp7CoreKeys", 
    "Comp7LightKeys", 
    "Enum", 
    "_DEFAULT_ROLE_SKILL_LEVEL", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ROLE_SKILL_LEVEL", 
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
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

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getSortingKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (static=True)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Enum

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

### comp7_light.gui.battle_control.arena_info.arena_vos.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_control.arena_info.arena_vos.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7_light.gui.battle_control.arena_info.arena_vos._DEFAULT_ROLE_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

## Relationships

- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_vos.Comp7CoreKeys._member_type_ (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys._member_type_ (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getSortingKeys (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_vos.Comp7LightKeys.getKeys (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.battle_control.arena_info.arena_vos.Enum - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_vos.Enum._member_type_ (Runtime class dictionary)
- comp7_light.gui.battle_control.arena_info.arena_vos.Enum - **DECLARES_METHOD** -> comp7_light.gui.battle_control.arena_info.arena_vos.Enum._convert (Runtime class dictionary)