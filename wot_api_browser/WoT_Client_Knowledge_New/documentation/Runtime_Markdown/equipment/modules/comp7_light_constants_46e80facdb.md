# comp7_light_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light_constants
- **Objects:** 14
- **Updated:** 2026-12-02 10:58:48

## Objects

### comp7_light_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/common/comp7_light_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7_LIGHT", 
    "CLIENT_UNIT_CMD", 
    "COMP7_LIGHT_INBATTLE_CONFIGS", 
    "Configs", 
    "ConstInjector", 
    "GameSeasonType", 
    "INVITATION_TYPE", 
    "PREBATTLE_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "UnitBase", 
    "absolute_import", 
    "constants", 
    "enum"
  ]
}

### comp7_light_constants.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7_light_constants.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication

### comp7_light_constants.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_LIGHT_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration

### comp7_light_constants.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light_constants.Configs"
}

**Additional Topics:** Resources and Configuration

### comp7_light_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light_constants.ConstInjector"
}

### comp7_light_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### comp7_light_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light_constants.ConstInjector"
}

### comp7_light_constants.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7_light_constants.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### comp7_light_constants.UNIT_MGR_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

## Relationships

- comp7_light_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- comp7_light_constants.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_light_constants.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light_constants.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.ROSTER_TYPE - **INHERITS** -> UnitBase.ROSTER_TYPE (Runtime class __bases__)
- comp7_light_constants.ROSTER_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light_constants.ConstInjector - **DECLARES_METHOD** -> comp7_light_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_light_constants.ConstInjector - **DECLARES_METHOD** -> comp7_light_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_light_constants.ConstInjector - **DECLARES_METHOD** -> comp7_light_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_light_constants.GameSeasonType - **INHERITS** -> constants.GameSeasonType (Runtime class __bases__)
- comp7_light_constants.GameSeasonType - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants - **IMPORTS** -> UnitBase (Runtime module namespace reference)
- comp7_light_constants.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_light_constants.Configs - **DECLARES_METHOD** -> comp7_light_constants.Configs._member_type_ (Runtime class dictionary)
- comp7_light_constants.UNIT_MGR_FLAGS - **INHERITS** -> UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- comp7_light_constants.UNIT_MGR_FLAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7_light_constants.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- comp7_light_constants.INVITATION_TYPE - **INHERITS** -> constants.INVITATION_TYPE (Runtime class __bases__)
- comp7_light_constants.INVITATION_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)