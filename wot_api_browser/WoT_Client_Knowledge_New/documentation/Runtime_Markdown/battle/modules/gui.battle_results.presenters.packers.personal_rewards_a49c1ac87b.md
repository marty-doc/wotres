# gui.battle_results.presenters.packers.personal_rewards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.presenters.packers.personal_rewards
- **Objects:** 17
- **Updated:** 2026-12-02 11:04:35

## Objects

### gui.battle_results.presenters.packers.personal_rewards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/presenters/packers/personal_rewards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "PersonalRewards", 
    "RewardItemModel", 
    "hasAogasFine"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AVAILABLE_REWARDS", 
    "_ITEM_MODEL_CLS", 
    "_REWARDS_TO_CONDITION_MAP", 
    "_REWARD_GETTERS", 
    "_getAllRewardValues", 
    "_getShownRewards", 
    "_hasFines", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._ITEM_MODEL_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getAllRewardValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getShownRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._hasFines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.PersonalRewards.packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.PersonalRewards"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.presenters.packers.personal_rewards.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.battle_results.presenters.packers.personal_rewards.hasAogasFine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

## Relationships

- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.RewardItemModel._initialize (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.getValue (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.RewardItemModel - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.RewardItemModel.setType (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards - **INHERITS** -> gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.PersonalRewards.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._ITEM_MODEL_CLS (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getShownRewards (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._hasFines (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.PersonalRewards - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.PersonalRewards._getAllRewardValues (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker - **DECLARES_METHOD** -> gui.battle_results.presenters.packers.personal_rewards.IBattleResultsPacker.packModel (Runtime class dictionary)