# Loot

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Loot
- **Objects:** 8
- **Updated:** 2026-12-02 10:56:59

## Objects

### Loot

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/Loot.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EVENT_BUS_SCOPE", 
    "Loot", 
    "LootEvent", 
    "Math", 
    "absolute_import", 
    "g_eventBus", 
    "loadLootById"
  ]
}

### Loot.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### Loot.Loot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_pickedUpBy"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Loot.Loot.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Loot.Loot"
}

### Loot.Loot.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Loot.Loot"
}

### Loot.Loot.set_pickedUpBy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Loot.Loot"
}

### Loot.LootEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LOOT_PICKED_UP"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers

### Loot.loadLootById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Loot - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Loot - **IMPORTS** -> CGF (Runtime module namespace reference)
- Loot - **IMPORTS** -> Math (Runtime module namespace reference)
- Loot.LootEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- Loot.Loot - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- Loot.Loot - **DECLARES_METHOD** -> Loot.Loot.onLeaveWorld (Runtime class dictionary)
- Loot.Loot - **DECLARES_METHOD** -> Loot.Loot.set_pickedUpBy (Runtime class dictionary)
- Loot.Loot - **DECLARES_METHOD** -> Loot.Loot.onEnterWorld (Runtime class dictionary)
- Loot.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)