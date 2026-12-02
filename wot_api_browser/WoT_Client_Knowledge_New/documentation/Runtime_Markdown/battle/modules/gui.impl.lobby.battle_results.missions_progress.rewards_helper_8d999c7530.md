# gui.impl.lobby.battle_results.missions_progress.rewards_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.rewards_helper
- **Objects:** 14
- **Updated:** 2026-12-02 11:10:52

## Objects

### gui.impl.lobby.battle_results.missions_progress.rewards_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/rewards_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "TokensBonus", 
    "_RANDOM_REWARD_PLACEHOLDER_SUFFIX", 
    "_isRandomRewardPlaceholder", 
    "convertTokensInBonusData", 
    "getBonusDataFromOneOfBonuses", 
    "packBonusesWithActualTokensConvertion", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "packQuestBonusModelAndTooltipData"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper._RANDOM_REWARD_PLACEHOLDER_SUFFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:random

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper._isRandomRewardPlaceholder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.convertTokensInBonusData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, bonusData, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.getBonusDataFromOneOfBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.packBonusesWithActualTokensConvertion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.packBonusesWithTokensConvertionIfCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.packQuestBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus._TOKEN_RECORD (Runtime class dictionary)