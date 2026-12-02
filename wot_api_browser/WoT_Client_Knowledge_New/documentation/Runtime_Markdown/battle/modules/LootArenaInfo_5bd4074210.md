# LootArenaInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/LootArenaInfo
- **Objects:** 7
- **Updated:** 2026-12-02 10:56:59

## Objects

### LootArenaInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/LootArenaInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AirDropEvent", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "LootArenaInfo", 
    "_getNewValue", 
    "absolute_import", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables

### LootArenaInfo.AirDropEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### LootArenaInfo.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### LootArenaInfo.LootArenaInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setSlice_lootPositions", 
    "set_lootPositions"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### LootArenaInfo.LootArenaInfo.setSlice_lootPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LootArenaInfo.LootArenaInfo"
}

**Additional Topics:** Equipment and Consumables

### LootArenaInfo.LootArenaInfo.set_lootPositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevLootPositions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LootArenaInfo.LootArenaInfo"
}

**Additional Topics:** Equipment and Consumables

### LootArenaInfo._getNewValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- LootArenaInfo.AirDropEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- LootArenaInfo.LootArenaInfo - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LootArenaInfo.LootArenaInfo - **DECLARES_METHOD** -> LootArenaInfo.LootArenaInfo.setSlice_lootPositions (Runtime class dictionary)
- LootArenaInfo.LootArenaInfo - **DECLARES_METHOD** -> LootArenaInfo.LootArenaInfo.set_lootPositions (Runtime class dictionary)
- LootArenaInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- LootArenaInfo.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)