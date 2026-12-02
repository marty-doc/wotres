# gui.battle_pass.battle_pass_award

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_pass.battle_pass_award
- **Objects:** 24
- **Updated:** 2026-12-02 11:04:22

## Objects

### gui.battle_pass.battle_pass_award

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_pass/battle_pass_award.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BattlePassAwardsManager", 
    "BonusesLayoutController", 
    "absolute_import", 
    "awardsFactory", 
    "extractCompensationMoney", 
    "findFirst", 
    "getNonQuestBonuses", 
    "mergeBonuses", 
    "splitBonuses", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BATTLE_PASS_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePassSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassAwardsManager__bonusesLayoutController", 
    "composeBonuses", 
    "getBigIcon", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "uniteTokenBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.composeBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.hideInvisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.sortBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BattlePassAwardsManager.uniteTokenBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BattlePassAwardsManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BonusesLayoutController__loadLayout", 
    "_BonusesLayoutController__parseOverride", 
    "_BonusesLayoutController__parseSection", 
    "getBigIcon", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__loadLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, storage, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, storage, name, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_pass.battle_pass_award.BonusesLayoutController.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController.getIsVisible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController.getPriority

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.BonusesLayoutController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_pass.battle_pass_award.BonusesLayoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.awardsFactory

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.extractCompensationMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_pass.battle_pass_award.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_pass.battle_pass_award.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.battle_pass.battle_pass_award - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseSection (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController.getPriority (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__parseOverride (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController._BonusesLayoutController__loadLayout (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BonusesLayoutController - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BonusesLayoutController.getIsVisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BattlePassAwardsManager.uniteTokenBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BattlePassAwardsManager.init (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BattlePassAwardsManager.getBigIcon (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BattlePassAwardsManager.sortBonuses (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BattlePassAwardsManager.hideInvisible (Runtime class dictionary)
- gui.battle_pass.battle_pass_award.BattlePassAwardsManager - **DECLARES_METHOD** -> gui.battle_pass.battle_pass_award.BattlePassAwardsManager.composeBonuses (Runtime class dictionary)