# uilogging.prebattle_highlights.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/uilogging.prebattle_highlights.constants
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:15

## Objects

### uilogging.prebattle_highlights.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/prebattle_highlights/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Enum", 
    "FEATURE", 
    "PrebattleHighlightsLogAction", 
    "PrebattleHighlightsLogKeys", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.Enum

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.constants.Enum"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.constants.Enum"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prebattle_highlights

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COLLAPSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ESC", 
    "FULLY_VIEWED", 
    "NOT_ENOUGH_TIME", 
    "PBH", 
    "PBH_OUT_OF_FOCUS", 
    "SETTINGS_HISTORICAL", 
    "SETTINGS_PBH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys - **DECLARES_METHOD** -> uilogging.prebattle_highlights.constants.PrebattleHighlightsLogKeys._member_type_ (Runtime class dictionary)
- uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction - **DECLARES_METHOD** -> uilogging.prebattle_highlights.constants.PrebattleHighlightsLogAction._member_type_ (Runtime class dictionary)
- uilogging.prebattle_highlights.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.prebattle_highlights.constants.Enum - **DECLARES_METHOD** -> uilogging.prebattle_highlights.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.prebattle_highlights.constants.Enum - **DECLARES_METHOD** -> uilogging.prebattle_highlights.constants.Enum._convert (Runtime class dictionary)