# advent_calendar.gui.impl.lobby.feature.bonus_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.bonus_packers
- **Objects:** 200
- **Updated:** 2026-12-02 10:57:20

## Objects

### advent_calendar.gui.impl.lobby.feature.bonus_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BaseCrewSkinBonusUIPacker", 
    "BaseCustomizationBonusUIPacker", 
    "BaseTmanTemplateBonusPacker", 
    "BaseTokenBonusUIPacker", 
    "BonusUIPacker", 
    "C11nProgressTokenBonus", 
    "CrewSkinBonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "IconBonusModel", 
    "LootBoxPacker", 
    "LootboxTokensPacker", 
    "ProgressionCustomizationBonusUIPacker", 
    "R", 
    "RewardItemModel", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateBonusPacker", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "first", 
    "getDefaultBonusPackersMap", 
    "getRecruitInfo", 
    "getRewardBonusMapping", 
    "getRewardBonusPacker", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

61986

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_bonus_x5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collectionItemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, crewSkin, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemCustomization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, recruitInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "getTokenID", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getBranchID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getProgressLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus"
}

**Additional Topics:** Vehicle Customization, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, crewSkin, count, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker"
}

**Additional Topics:** Crew and Skills, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, item, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CustomizationTooltipContext object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CustomizationTooltipContext object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showInventoryBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.skipQuestValidation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.vehicleIntCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Localization and Text

### advent_calendar.gui.impl.lobby.feature.bonus_packers.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Graphics and Rendering

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_adventController", 
    "_getContentId", 
    "_pack", 
    "getCustomToolTip", 
    "packTooltipPayload"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.getCustomToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.packTooltipPayload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_c11nService", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.R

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

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getType", 
    "setIcon", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._packTmanTemplateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TokenBonusUIPacker__packBattleBonusX5Token", 
    "_getBonusModel", 
    "_getTokenBonusPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Logic, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData"
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getDefaultBonusPackersMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getRewardBonusMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.bonus_packers.getRewardBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCrewSkinBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.buyItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.createCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.destroyCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCamouflages (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.closeCustomization (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyles (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.showCustomization (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPaints (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.selectRegions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getHightlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.startHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.setDOFparams (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCtx (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.highlightRegions (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.getItemByCD (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ICustomizationService.sellItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTmanTemplateBonusPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseCustomizationBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setUserName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TokenBonusModel.getUserName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.ProgressionCustomizationBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.level (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.context (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.getType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.RewardItemModel.setType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.packTooltipPayload (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker._pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.LootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.items (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.update (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker - **INHERITS** -> gui.battle_pass.battle_pass_bonuses_packers.TmanTemplateBonusPacker (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.bonus_packers.TmanTemplateBonusPacker._getBonusModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)