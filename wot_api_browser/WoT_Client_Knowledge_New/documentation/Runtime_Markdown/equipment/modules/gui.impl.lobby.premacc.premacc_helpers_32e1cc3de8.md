# gui.impl.lobby.premacc.premacc_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.premacc.premacc_helpers
- **Objects:** 4
- **Updated:** 2026-12-02 11:13:10

## Objects

### gui.impl.lobby.premacc.premacc_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/premacc/premacc_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleResultsBonusConstants", 
    "_logger", 
    "logging", 
    "validateAdditionalBonusMultiplier"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.premacc.premacc_helpers.BattleResultsBonusConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "LOST_BATTLE_BACKGROUND_MULTIPLIER", 
    "MAX_MULTIPLIER", 
    "MIN_MULTIPLIER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.impl.lobby.premacc.premacc_helpers._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.premacc.premacc_helpers.validateAdditionalBonusMultiplier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (multiplier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Security and Validation

## Relationships

- gui.impl.lobby.premacc.premacc_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.premacc.premacc_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.premacc.premacc_helpers.BattleResultsBonusConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)