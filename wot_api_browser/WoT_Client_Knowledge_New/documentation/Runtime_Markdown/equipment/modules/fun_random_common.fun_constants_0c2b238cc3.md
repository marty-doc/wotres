# fun_random_common.fun_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random_common.fun_constants
- **Objects:** 24
- **Updated:** 2026-12-02 10:59:57

## Objects

### fun_random_common.fun_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/common/fun_random_common/fun_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "CLIENT_UNIT_CMD", 
    "ConstInjector", 
    "DEFAULT_ASSETS_PACK", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SETTINGS_KEY", 
    "FUN_EVENT_ID_KEY", 
    "FUN_GAME_PARAMS_KEY", 
    "FunEfficiencyParameter", 
    "FunEfficiencyParameterCount", 
    "FunPerformanceParameter", 
    "FunProgressionCondition", 
    "FunSubModeImpl", 
    "INVITATION_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "UNKNOWN_EVENT_ID", 
    "UNKNOWN_EVENT_NAME", 
    "UNKNOWN_WWISE_REMAPPING", 
    "UnitBase", 
    "absolute_import", 
    "constants"
  ]
}

### fun_random_common.fun_constants.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### fun_random_common.fun_constants.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### fun_random_common.fun_constants.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CHANGE_FUN_EVENT_ID", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication

### fun_random_common.fun_constants.ConstInjector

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

### fun_random_common.fun_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_constants.ConstInjector"
}

### fun_random_common.fun_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### fun_random_common.fun_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random_common.fun_constants.ConstInjector"
}

### fun_random_common.fun_constants.DEFAULT_ASSETS_PACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### fun_random_common.fun_constants.DEFAULT_SETTINGS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### fun_random_common.fun_constants.FUN_EVENT_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funEventID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers

### fun_random_common.fun_constants.FUN_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fun_random_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.FunEfficiencyParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "CAPTURE_POINTS", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "DROPPED_CAPTURE_POINTS", 
    "KILLS", 
    "SPOTTED", 
    "STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.FunEfficiencyParameterCount

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "MAX", 
    "MIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.FunPerformanceParameter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "HIGH_RISK", 
    "MEDIUM_RISK", 
    "RECOMMENDED_GRAPHICS_PRESET", 
    "RENDER_PIPELINE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### fun_random_common.fun_constants.FunProgressionCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "BATTLES", 
    "DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy

### fun_random_common.fun_constants.FunSubModeImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### fun_random_common.fun_constants.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### fun_random_common.fun_constants.UNIT_MGR_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers

### fun_random_common.fun_constants.UNKNOWN_EVENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

unknown_event

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers

### fun_random_common.fun_constants.UNKNOWN_WWISE_REMAPPING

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

- fun_random_common.fun_constants.FunPerformanceParameter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunEfficiencyParameter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunEfficiencyParameterCount - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.UNIT_MGR_FLAGS - **INHERITS** -> UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- fun_random_common.fun_constants.UNIT_MGR_FLAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.ConstInjector - **DECLARES_METHOD** -> fun_random_common.fun_constants.ConstInjector._isEligible (Runtime class dictionary)
- fun_random_common.fun_constants.ConstInjector - **DECLARES_METHOD** -> fun_random_common.fun_constants.ConstInjector.inject (Runtime class dictionary)
- fun_random_common.fun_constants.ConstInjector - **DECLARES_METHOD** -> fun_random_common.fun_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- fun_random_common.fun_constants.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- fun_random_common.fun_constants.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.FunProgressionCondition - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- fun_random_common.fun_constants.ROSTER_TYPE - **INHERITS** -> UnitBase.ROSTER_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.ROSTER_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants - **IMPORTS** -> UnitBase (Runtime module namespace reference)
- fun_random_common.fun_constants.INVITATION_TYPE - **INHERITS** -> constants.INVITATION_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.INVITATION_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.FunSubModeImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)