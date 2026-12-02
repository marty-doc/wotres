# advent_calendar_ho.gui.impl.lobby.feature.bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.bonus_packers
- **Objects:** 80
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseHOToyBonusUIPacker", 
    "BaseLootBoxPacker", 
    "BaseTokenBonusUIPacker", 
    "BonusUIPacker", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "HOToyBonusUIPacker", 
    "HoToyIconBonusModel", 
    "IconBonusModel", 
    "LOOTBOX_TOKEN_PREFIX", 
    "List", 
    "LootBoxPacker", 
    "R", 
    "TYPE_CHECKING", 
    "TokenBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "getRewardBonusMapping", 
    "getRewardBonusPacker", 
    "parseComplexToken"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_HOToyBonusUIPacker__hoController", 
    "_HOToyBonusUIPacker__mergeToys", 
    "_getBigImageSize", 
    "_getContentId", 
    "_getImageSize", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, toys)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getBigImageSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getImageSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, toyId, count, newCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsCache", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getSortPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getToyObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, toyId, count, newCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBigIcon", 
    "getIsNew", 
    "getToyID", 
    "setBigIcon", 
    "setIsNew", 
    "setToyID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getContentId"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_HO_COIN_TOKEN", 
    "_NY_GP_TOKEN", 
    "_TokenBonusUIPacker__getTooltipId", 
    "_TokenBonusUIPacker__packBattleBonusX5Token", 
    "_TokenBonusUIPacker__packHOCoinToken", 
    "_TokenBonusUIPacker__packNYGPToken", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packHOCoinToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packNYGPToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.getRewardBonusMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.getRewardBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.parseComplexToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getBigImageSize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getImageSize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List._gorg (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getTooltipId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packHOCoinToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packNYGPToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo - **INHERITS** -> holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getToyObject (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getBonusModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker - **INHERITS** -> holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getToyID (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setIsNew (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setToyID (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setBigIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getBigIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getIsNew (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)