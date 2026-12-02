# battle_royale.input_profiles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.input_profiles
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:48

## Objects

### battle_royale.input_profiles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/input_profiles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "HAS_DEV_RESOURCES", 
    "Input", 
    "TriggerEvent", 
    "_devPredicate", 
    "_pausedAirdropLoot", 
    "_pausedDeathZones", 
    "_profile0", 
    "_spawnBot", 
    "absolute_import", 
    "finiBRInput", 
    "initBRInput", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Controls and Input

### battle_royale.input_profiles.TriggerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Platform and System Integration

### battle_royale.input_profiles.TriggerEvent.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.input_profiles.TriggerEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### battle_royale.input_profiles._devPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles._pausedAirdropLoot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles._pausedDeathZones

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Maps and Environment

### battle_royale.input_profiles._profile0

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BATTLE_ROYALE_DEV_INPUT_PROFILE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles._spawnBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (botName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles.finiBRInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles.initBRInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### battle_royale.input_profiles.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input

## Relationships

- battle_royale.input_profiles.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.input_profiles.TriggerEvent - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_royale.input_profiles.TriggerEvent - **DECLARES_PROPERTY** -> battle_royale.input_profiles.TriggerEvent.name (Runtime property descriptor)
- battle_royale.input_profiles - **IMPORTS** -> Input (Runtime module namespace reference)
- battle_royale.input_profiles - **IMPORTS** -> BigWorld (Runtime module namespace reference)