# items.battle_royale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/items.battle_royale
- **Objects:** 10
- **Updated:** 2026-12-02 11:20:05

## Objects

### items.battle_royale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/battle_royale.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_ROYALE_TAG_NAME", 
    "HUNTER_BOT_TAG_NAME", 
    "ModulesInstaller", 
    "SPAWNED_TAG_NAME", 
    "absolute_import", 
    "isBattleRoyale", 
    "isHunterBot", 
    "isSpawnedBot", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.BATTLE_ROYALE_TAG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.HUNTER_BOT_TAG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

bot_hunter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.ModulesInstaller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_UNLOCKS_START_INDEX", 
    "checkModuleValidity", 
    "getItemsThisModuleUnlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.ModulesInstaller.checkModuleValidity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, intCD, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.battle_royale.ModulesInstaller"
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.ModulesInstaller.getItemsThisModuleUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetIntCD, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.battle_royale.ModulesInstaller"
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.SPAWNED_TAG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

spawned

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.isBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.isHunterBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.battle_royale.isSpawnedBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- items.battle_royale - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- items.battle_royale.ModulesInstaller - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.battle_royale.ModulesInstaller - **DECLARES_METHOD** -> items.battle_royale.ModulesInstaller.getItemsThisModuleUnlocks (Runtime class dictionary)
- items.battle_royale.ModulesInstaller - **DECLARES_METHOD** -> items.battle_royale.ModulesInstaller.checkModuleValidity (Runtime class dictionary)