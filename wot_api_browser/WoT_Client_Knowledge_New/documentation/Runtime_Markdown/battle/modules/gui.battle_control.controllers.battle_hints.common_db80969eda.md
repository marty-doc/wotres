# gui.battle_control.controllers.battle_hints.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.battle_hints.common
- **Objects:** 5
- **Updated:** 2026-12-02 11:04:00

## Objects

### gui.battle_control.controllers.battle_hints.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/battle_hints/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_LOGGER_NAME", 
    "HIDE_ANIMATION_TIMEOUT", 
    "HIGHEST_PRIORITY", 
    "MAX_PRIORITY", 
    "QUEUE_HINTS_MAX_SIZE", 
    "absolute_import", 
    "getLogger", 
    "logging"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.common.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BattleHints

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.battle_hints.common.HIDE_ANIMATION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.battle_hints.common.QUEUE_HINTS_MAX_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.battle_control.controllers.battle_hints.common.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- gui.battle_control.controllers.battle_hints.common - **IMPORTS** -> logging (Runtime module namespace reference)