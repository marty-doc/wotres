# unit_helpers.ExtrasHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/unit_helpers.ExtrasHandler
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:17

## Objects

### unit_helpers.ExtrasHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/unit_helpers/ExtrasHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ClanBattleExtrasHandler", 
    "EmptyExtrasHandler", 
    "ExternalExtrasHandler", 
    "SimpleExtrasHandler", 
    "SquadExtrasHandler", 
    "absolute_import", 
    "pickle"
  ]
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.ClanBattleExtrasHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "new", 
    "updateUnitExtras"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

**Additional Topics:** Clans and Team Play, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.new

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.ClanBattleExtrasHandler"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.updateUnitExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras, updateStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.ClanBattleExtrasHandler"
}

**Additional Topics:** Clans and Team Play, Battle Logic, Battle Modes and Scenarios, Events and Handlers

### unit_helpers.ExtrasHandler.EmptyExtrasHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "new", 
    "pack", 
    "reset", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.new

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extrasStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.EmptyExtrasHandler.updateUnitExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras, updateStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
}

**Additional Topics:** Events and Handlers, Localization and Text

### unit_helpers.ExtrasHandler.ExternalExtrasHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "new"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.ExternalExtrasHandler.new

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.ExternalExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.SimpleExtrasHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "pack", 
    "reset", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.EmptyExtrasHandler"
  ]
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extrasStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
}

**Additional Topics:** Events and Handlers

### unit_helpers.ExtrasHandler.SimpleExtrasHandler.updateUnitExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras, updateStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
}

**Additional Topics:** Events and Handlers, Localization and Text

### unit_helpers.ExtrasHandler.SquadExtrasHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

**Additional Topics:** Events and Handlers

## Relationships

- unit_helpers.ExtrasHandler.EmptyExtrasHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.EmptyExtrasHandler.reset (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.EmptyExtrasHandler.updateUnitExtras (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.EmptyExtrasHandler.new (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.EmptyExtrasHandler.unpack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.EmptyExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.EmptyExtrasHandler.pack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.ClanBattleExtrasHandler - **INHERITS** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.ClanBattleExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.updateUnitExtras (Runtime class dictionary)
- unit_helpers.ExtrasHandler.ClanBattleExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.ClanBattleExtrasHandler.new (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SquadExtrasHandler - **INHERITS** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.ExternalExtrasHandler - **INHERITS** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.ExternalExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.ExternalExtrasHandler.new (Runtime class dictionary)
- unit_helpers.ExtrasHandler - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler - **INHERITS** -> unit_helpers.ExtrasHandler.EmptyExtrasHandler (Runtime class __bases__)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler.reset (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler.updateUnitExtras (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler.unpack (Runtime class dictionary)
- unit_helpers.ExtrasHandler.SimpleExtrasHandler - **DECLARES_METHOD** -> unit_helpers.ExtrasHandler.SimpleExtrasHandler.pack (Runtime class dictionary)