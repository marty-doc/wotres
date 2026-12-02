# grinch_progression_common.grinch_progression_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression_common.grinch_progression_constants
- **Objects:** 14
- **Updated:** 2026-12-02 11:00:39

## Objects

### grinch_progression_common.grinch_progression_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/common/grinch_progression_common/grinch_progression_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_PROGRESS_CATEGORY", 
    "Configs", 
    "ConstInjector", 
    "Enum", 
    "ProgressionStates", 
    "REQUEST_COOLDOWN", 
    "absolute_import", 
    "constants"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.BATTLE_PROGRESS_CATEGORY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "WR_RANDOM_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Progression and Economy

### grinch_progression_common.grinch_progression_constants.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_PROGRESSION_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### grinch_progression_common.grinch_progression_constants.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.Configs"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### grinch_progression_common.grinch_progression_constants.ConstInjector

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

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ConstInjector"
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ConstInjector"
}

**Additional Topics:** Localization and Text, Progression and Economy

### grinch_progression_common.grinch_progression_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ConstInjector"
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.Enum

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

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.Enum"
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.Enum"
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.ProgressionStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "OFF_CHAPTER", 
    "RESUME", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.ProgressionStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression_common.grinch_progression_constants.ProgressionStates"
}

**Additional Topics:** Progression and Economy

### grinch_progression_common.grinch_progression_constants.REQUEST_COOLDOWN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CMD_GP_OPEN_STEP", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.REQUEST_COOLDOWN", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Progression and Economy

## Relationships

- grinch_progression_common.grinch_progression_constants.REQUEST_COOLDOWN - **INHERITS** -> constants.REQUEST_COOLDOWN (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.REQUEST_COOLDOWN - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.ProgressionStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.ProgressionStates - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.ProgressionStates._member_type_ (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.Enum - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.Enum._member_type_ (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.Enum - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.Enum._convert (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.ConstInjector - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.ConstInjector - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.ConstInjector.inject (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.ConstInjector - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.Configs - **DECLARES_METHOD** -> grinch_progression_common.grinch_progression_constants.Configs._member_type_ (Runtime class dictionary)
- grinch_progression_common.grinch_progression_constants.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants.BATTLE_PROGRESS_CATEGORY - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_progression_common.grinch_progression_constants - **IMPORTS** -> constants (Runtime module namespace reference)