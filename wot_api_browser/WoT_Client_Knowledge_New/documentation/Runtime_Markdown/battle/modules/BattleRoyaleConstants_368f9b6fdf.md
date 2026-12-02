# BattleRoyaleConstants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleRoyaleConstants
- **Objects:** 6
- **Updated:** 2026-12-02 10:56:44

## Objects

### BattleRoyaleConstants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/common/BattleRoyaleConstants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE_REPAIR_COST", 
    "CMD_BATTLE_ROYALE_OPERATE_BRCOIN", 
    "CMD_BATTLE_ROYALE_OPERATE_STPCOIN", 
    "CMD_BATTLE_ROYALE_SET_RATING", 
    "Currency", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### BattleRoyaleConstants.BATTLE_ROYALE_REPAIR_COST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### BattleRoyaleConstants.CMD_BATTLE_ROYALE_OPERATE_BRCOIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21003

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### BattleRoyaleConstants.CMD_BATTLE_ROYALE_OPERATE_STPCOIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21004

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### BattleRoyaleConstants.CMD_BATTLE_ROYALE_SET_RATING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21005

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### BattleRoyaleConstants.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BRCOIN", 
    "STPCOIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- BattleRoyaleConstants.Currency - **INHERITS** -> __builtin__.object (Runtime class __bases__)