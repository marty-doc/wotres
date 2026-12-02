# BattleXPArenaInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleXPArenaInfo
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:44

## Objects

### BattleXPArenaInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/BattleXPArenaInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleXPArenaInfo", 
    "BigWorld", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### BattleXPArenaInfo.BattleXPArenaInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattleXPArenaInfo__setAverageLevel", 
    "set_vehiclesAverageBattleLevel"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### BattleXPArenaInfo.BattleXPArenaInfo._BattleXPArenaInfo__setAverageLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleXPArenaInfo.BattleXPArenaInfo"
}

**Additional Topics:** Equipment and Consumables

### BattleXPArenaInfo.BattleXPArenaInfo.set_vehiclesAverageBattleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleXPArenaInfo.BattleXPArenaInfo"
}

**Additional Topics:** Equipment and Consumables, Matchmaker and Matchmaking, Vehicles

## Relationships

- BattleXPArenaInfo.BattleXPArenaInfo - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleXPArenaInfo.BattleXPArenaInfo - **DECLARES_METHOD** -> BattleXPArenaInfo.BattleXPArenaInfo.set_vehiclesAverageBattleLevel (Runtime class dictionary)
- BattleXPArenaInfo.BattleXPArenaInfo - **DECLARES_METHOD** -> BattleXPArenaInfo.BattleXPArenaInfo._BattleXPArenaInfo__setAverageLevel (Runtime class dictionary)
- BattleXPArenaInfo - **IMPORTS** -> BigWorld (Runtime module namespace reference)