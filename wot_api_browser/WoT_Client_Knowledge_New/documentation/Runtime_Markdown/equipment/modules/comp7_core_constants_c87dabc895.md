# comp7_core_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core_constants
- **Objects:** 11
- **Updated:** 2026-12-02 10:58:35

## Objects

### comp7_core_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/common/comp7_core_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ArenaPrebattlePhase", 
    "ConstInjector", 
    "FINISH_REASON", 
    "ROLE_EQUIPMENT_TAG", 
    "SubMode", 
    "absolute_import", 
    "constants", 
    "enum", 
    "injectCommonConstants"
  ]
}

### comp7_core_constants.ArenaPrebattlePhase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NONE", 
    "PICK", 
    "PREPICK", 
    "VOTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### comp7_core_constants.ConstInjector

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

### comp7_core_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core_constants.ConstInjector"
}

### comp7_core_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### comp7_core_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core_constants.ConstInjector"
}

### comp7_core_constants.FINISH_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DAMAGE_DEALT", 
    "DRAW_RESOLVED_REASONS", 
    "FIRST_KILL", 
    "SURVIVORS_LEFT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.FINISH_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_core_constants.ROLE_EQUIPMENT_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

roleEquipment

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_core_constants.SubMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NIGHT_MAPS", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### comp7_core_constants.SubMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core_constants.SubMode"
}

**Additional Topics:** Battle Modes and Scenarios

### comp7_core_constants.injectCommonConstants

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_core_constants.FINISH_REASON - **INHERITS** -> constants.FINISH_REASON (Runtime class __bases__)
- comp7_core_constants.FINISH_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- comp7_core_constants.ArenaPrebattlePhase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core_constants.SubMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7_core_constants.SubMode - **DECLARES_METHOD** -> comp7_core_constants.SubMode._member_type_ (Runtime class dictionary)
- comp7_core_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core_constants.ConstInjector - **DECLARES_METHOD** -> comp7_core_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_core_constants.ConstInjector - **DECLARES_METHOD** -> comp7_core_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_core_constants.ConstInjector - **DECLARES_METHOD** -> comp7_core_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_core_constants - **IMPORTS** -> constants (Runtime module namespace reference)