# grinch_progression.gui.server_events.mission_progress_bonus_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/grinch_progression.gui.server_events.mission_progress_bonus_packer
- **Objects:** 62
- **Updated:** 2026-12-02 11:00:38

## Objects

### grinch_progression.gui.server_events.mission_progress_bonus_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/server_events/mission_progress_bonus_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "GRINCH_MISSION_UNLOCK_TOKEN", 
    "GrinchTokenBonusUIPacker", 
    "IGrinchProgressionController", 
    "TOKEN_SIZES", 
    "TokenBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "getGrinchTokenDescription", 
    "getGrinchTokenImage", 
    "getGrinchTokenName", 
    "makeTooltip", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GRINCH_MISSION_UNLOCK_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch:token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_GrinchTokenBonusUIPacker__getGrinchTooltip", 
    "_GrinchTokenBonusUIPacker__getStyleID", 
    "_GrinchTokenBonusUIPacker__gpController", 
    "_GrinchTokenBonusUIPacker__packGrinchToken", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getGrinchTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getStyleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__packGrinchToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TOKEN_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.getGrinchTokenDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.getGrinchTokenImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (size, iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.getGrinchTokenName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iconName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### grinch_progression.gui.server_events.mission_progress_bonus_packer.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TOKEN_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.server_events.mission_progress_bonus_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getGrinchTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__packGrinchToken (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._GrinchTokenBonusUIPacker__getStyleID (Runtime class dictionary)
- grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker - **DECLARES_METHOD** -> grinch_progression.gui.server_events.mission_progress_bonus_packer.GrinchTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)