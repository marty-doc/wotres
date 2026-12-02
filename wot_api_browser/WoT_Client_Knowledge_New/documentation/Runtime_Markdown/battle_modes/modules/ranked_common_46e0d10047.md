# ranked_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/ranked_common
- **Objects:** 3
- **Updated:** 2026-12-02 11:22:32

## Objects

### ranked_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ranked_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "SwitchState", 
    "absolute_import", 
    "getShieldsConfig", 
    "season_common"
  ]
}

**Additional Topics:** Equipment and Consumables

### ranked_common.SwitchState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DISABLED", 
    "ENABLED", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ranked_common.getShieldsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rankedConfig, now)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

## Relationships

- ranked_common - **IMPORTS** -> season_common (Runtime module namespace reference)
- ranked_common.SwitchState - **INHERITS** -> __builtin__.object (Runtime class __bases__)