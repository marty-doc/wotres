# frontline_common.frontline_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline_common.frontline_constants
- **Objects:** 4
- **Updated:** 2026-12-02 10:59:18

## Objects

### frontline_common.frontline_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/common/frontline_common/frontline_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EMPTY_SETUP_RESERVES_MODIFIER", 
    "FLBattleReservesModifier", 
    "RESERVES_MODIFIER_IDS", 
    "RESERVES_MODIFIER_NAMES", 
    "absolute_import", 
    "viewitems"
  ]
}

### frontline_common.frontline_constants.EMPTY_SETUP_RESERVES_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### frontline_common.frontline_constants.FLBattleReservesModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FAST", 
    "RANDOM", 
    "STANDARD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### frontline_common.frontline_constants.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- frontline_common.frontline_constants.FLBattleReservesModifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)