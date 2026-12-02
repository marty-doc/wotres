# helpers.game_mode_emulator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/helpers.game_mode_emulator
- **Objects:** 10
- **Updated:** 2026-12-02 11:18:15

## Objects

### helpers.game_mode_emulator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/game_mode_emulator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_GAMEPLAY_IDS", 
    "BigWorld", 
    "DEFAULT_ENVIRONMENT", 
    "DEFAULT_VISIBILITY_MASK", 
    "ENVIRONMENT_ARG", 
    "GAME_MODE_ARG", 
    "SpaceVisibilityFlagsFactory", 
    "absolute_import", 
    "createFakeAvatar", 
    "environment", 
    "gameModeVisibilityMask", 
    "sys"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.game_mode_emulator.DEFAULT_ENVIRONMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### helpers.game_mode_emulator.DEFAULT_VISIBILITY_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### helpers.game_mode_emulator.ENVIRONMENT_ARG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

environment

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### helpers.game_mode_emulator.GAME_MODE_ARG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gameMode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### helpers.game_mode_emulator.SpaceVisibilityFlagsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### helpers.game_mode_emulator.SpaceVisibilityFlagsFactory.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.game_mode_emulator.SpaceVisibilityFlagsFactory"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### helpers.game_mode_emulator.createFakeAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.game_mode_emulator.environment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### helpers.game_mode_emulator.gameModeVisibilityMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

## Relationships

- helpers.game_mode_emulator.SpaceVisibilityFlagsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.game_mode_emulator.SpaceVisibilityFlagsFactory - **DECLARES_METHOD** -> helpers.game_mode_emulator.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- helpers.game_mode_emulator - **IMPORTS** -> sys (Runtime module namespace reference)
- helpers.game_mode_emulator - **IMPORTS** -> BigWorld (Runtime module namespace reference)