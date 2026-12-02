# InBattleUpgradeReadiness

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/InBattleUpgradeReadiness
- **Objects:** 4
- **Updated:** 2026-12-02 10:56:54

## Objects

### InBattleUpgradeReadiness

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/InBattleUpgradeReadiness.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "InBattleUpgradeReadiness", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgradeReadiness.InBattleUpgradeReadiness

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgradeReadiness.InBattleUpgradeReadiness.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradeReadiness.InBattleUpgradeReadiness"
}

**Additional Topics:** Equipment and Consumables

### InBattleUpgradeReadiness.InBattleUpgradeReadiness.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "InBattleUpgradeReadiness.InBattleUpgradeReadiness"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- InBattleUpgradeReadiness.InBattleUpgradeReadiness - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- InBattleUpgradeReadiness.InBattleUpgradeReadiness - **DECLARES_METHOD** -> InBattleUpgradeReadiness.InBattleUpgradeReadiness.onEnterWorld (Runtime class dictionary)
- InBattleUpgradeReadiness.InBattleUpgradeReadiness - **DECLARES_METHOD** -> InBattleUpgradeReadiness.InBattleUpgradeReadiness.onLeaveWorld (Runtime class dictionary)
- InBattleUpgradeReadiness - **IMPORTS** -> BigWorld (Runtime module namespace reference)