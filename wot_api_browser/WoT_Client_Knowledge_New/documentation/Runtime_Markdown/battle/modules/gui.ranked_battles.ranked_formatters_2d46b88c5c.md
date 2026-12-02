# gui.ranked_battles.ranked_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_formatters
- **Objects:** 29
- **Updated:** 2026-12-02 11:15:56

## Objects

### gui.ranked_battles.ranked_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AWARDS_ORDER", 
    "AWARDS_SIZES", 
    "CurtailingAwardsComposer", 
    "DEFAULT_REWARDS_COUNT", 
    "YEAR_AWARDS_BONUS_ORDER", 
    "_BonusNameRankedAwardsComposer", 
    "_PERCENT_SYMBOL", 
    "_RankedAwardsComposer", 
    "_UNAVAILABLE_SYMBOL", 
    "_UNAVAILABLE_VALUE", 
    "_getOrderByBonusType", 
    "_getValueOrUnavailable", 
    "_sortBonusesFunc", 
    "backport", 
    "getFloatPercentStrStat", 
    "getFormattedBonusesForYearAwardsWindow", 
    "getIntegerStrStat", 
    "getNonQuestBonuses", 
    "getRankedAwardsFormatter", 
    "getRankedAwardsPacker", 
    "getTimeLongStr", 
    "rankedYearAwardsSortFunction", 
    "text_styles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._isMergeAllow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packMergedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer.getShortBonusesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.DEFAULT_REWARDS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonus"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_formatters._RankedAwardsComposer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._PERCENT_SYMBOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

%

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormattedBonuses", 
    "setMaxRewardsCount"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer.getFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters._RankedAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer.setMaxRewardsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxRewardsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_formatters._RankedAwardsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.ranked_battles.ranked_formatters._UNAVAILABLE_SYMBOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

--

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._UNAVAILABLE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._getOrderByBonusType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._getValueOrUnavailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters._sortBonusesFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (b1, b2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.getFloatPercentStrStat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.getFormattedBonusesForYearAwardsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.ranked_battles.ranked_formatters.getIntegerStrStat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_formatters.getRankedAwardsFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxRewardsCount=7)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.getRankedAwardsPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (context=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.getTimeLongStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_formatters.rankedYearAwardsSortFunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (b1, b2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_formatters.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **INHERITS** -> gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters._RankedAwardsComposer - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters._RankedAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters._RankedAwardsComposer.getFormattedBonuses (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters._RankedAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters._RankedAwardsComposer.setMaxRewardsCount (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer - **INHERITS** -> gui.ranked_battles.ranked_formatters._RankedAwardsComposer (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer._packBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)