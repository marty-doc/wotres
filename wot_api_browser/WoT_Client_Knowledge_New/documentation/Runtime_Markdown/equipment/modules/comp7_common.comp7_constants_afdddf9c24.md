# comp7_common.comp7_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_common.comp7_constants
- **Objects:** 21
- **Updated:** 2026-12-02 10:58:29

## Objects

### comp7_common.comp7_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/common/comp7_common/comp7_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7", 
    "BATTLE_PROGRESS_CATEGORY", 
    "CLIENT_UNIT_CMD", 
    "COMP7_INBATTLE_CONFIGS", 
    "Configs", 
    "ConstInjector", 
    "DEFAULT_ASSETS_PACK", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SETTINGS_KEY", 
    "GameSeasonType", 
    "INVITATION_TYPE", 
    "PREBATTLE_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "UNKNOWN_EVENT_ID", 
    "UNKNOWN_EVENT_NAME", 
    "UNKNOWN_WWISE_REMAPPING", 
    "UnitBase", 
    "absolute_import", 
    "constants", 
    "enum"
  ]
}

### comp7_common.comp7_constants.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7_common.comp7_constants.BATTLE_PROGRESS_CATEGORY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_CUSTOMISATION_QUESTS", 
    "COMP7_WEEKLY_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7_common.comp7_constants.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication

### comp7_common.comp7_constants.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_CONFIG", 
    "COMP7_RANKS_CONFIG", 
    "COMP7_REWARDS_CONFIG", 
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

### comp7_common.comp7_constants.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_common.comp7_constants.Configs"
}

**Additional Topics:** Resources and Configuration

### comp7_common.comp7_constants.ConstInjector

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

### comp7_common.comp7_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_common.comp7_constants.ConstInjector"
}

### comp7_common.comp7_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_common.comp7_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### comp7_common.comp7_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_common.comp7_constants.ConstInjector"
}

### comp7_common.comp7_constants.DEFAULT_ASSETS_PACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_common.comp7_constants.DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### comp7_common.comp7_constants.DEFAULT_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### comp7_common.comp7_constants.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7_common.comp7_constants.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### comp7_common.comp7_constants.UNIT_MGR_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### comp7_common.comp7_constants.UNKNOWN_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

unknown_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers

### comp7_common.comp7_constants.UNKNOWN_WWISE_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

unknownRemapping

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio

## Relationships

- comp7_common.comp7_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- comp7_common.comp7_constants.UNIT_MGR_FLAGS - **INHERITS** -> UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- comp7_common.comp7_constants.UNIT_MGR_FLAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_common.comp7_constants.ConstInjector - **DECLARES_METHOD** -> comp7_common.comp7_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_common.comp7_constants.ConstInjector - **DECLARES_METHOD** -> comp7_common.comp7_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_common.comp7_constants.ConstInjector - **DECLARES_METHOD** -> comp7_common.comp7_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_common.comp7_constants.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7_common.comp7_constants.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.ROSTER_TYPE - **INHERITS** -> UnitBase.ROSTER_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.ROSTER_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- comp7_common.comp7_constants.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.INVITATION_TYPE - **INHERITS** -> constants.INVITATION_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.INVITATION_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- comp7_common.comp7_constants - **IMPORTS** -> UnitBase (Runtime module namespace reference)
- comp7_common.comp7_constants.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_common.comp7_constants.Configs - **DECLARES_METHOD** -> comp7_common.comp7_constants.Configs._member_type_ (Runtime class dictionary)
- comp7_common.comp7_constants.GameSeasonType - **INHERITS** -> constants.GameSeasonType (Runtime class __bases__)
- comp7_common.comp7_constants.GameSeasonType - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)