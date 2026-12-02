# BattleXP

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleXP
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:44

## Objects

### BattleXP

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/BattleXP.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleXP", 
    "BigWorld", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### BattleXP.BattleXP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_battleXP", 
    "set_battleXpLvlData"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### BattleXP.BattleXP.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleXP.BattleXP"
}

**Additional Topics:** Equipment and Consumables

### BattleXP.BattleXP.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleXP.BattleXP"
}

**Additional Topics:** Equipment and Consumables

### BattleXP.BattleXP.set_battleXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleXP.BattleXP"
}

**Additional Topics:** Equipment and Consumables

### BattleXP.BattleXP.set_battleXpLvlData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleXP.BattleXP"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- BattleXP.BattleXP - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleXP.BattleXP - **DECLARES_METHOD** -> BattleXP.BattleXP.onLeaveWorld (Runtime class dictionary)
- BattleXP.BattleXP - **DECLARES_METHOD** -> BattleXP.BattleXP.set_battleXP (Runtime class dictionary)
- BattleXP.BattleXP - **DECLARES_METHOD** -> BattleXP.BattleXP.onEnterWorld (Runtime class dictionary)
- BattleXP.BattleXP - **DECLARES_METHOD** -> BattleXP.BattleXP.set_battleXpLvlData (Runtime class dictionary)
- BattleXP - **IMPORTS** -> BigWorld (Runtime module namespace reference)