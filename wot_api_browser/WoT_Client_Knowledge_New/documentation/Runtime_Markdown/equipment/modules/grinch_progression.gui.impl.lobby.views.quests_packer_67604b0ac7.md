# grinch_progression.gui.impl.lobby.views.quests_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.impl.lobby.views.quests_packer
- **Objects:** 86
- **Updated:** 2026-12-02 11:00:38

## Objects

### grinch_progression.gui.impl.lobby.views.quests_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BattleTokensBonus", 
    "GrinchDailyQuestUIDataPacker", 
    "GrinchPostBattleQuestUIDataPacker", 
    "GrinchRandomDailyQuestUIDataPacker", 
    "IGrinchProgressionController", 
    "MissionModel", 
    "PostBattleMissionModel", 
    "R", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "calculatePrize", 
    "constants", 
    "dependency", 
    "findFirstConditionModel", 
    "getEventUIDataPacker", 
    "getGrinchPostBattleUIDataPacker", 
    "getGrinchUIDataPacker", 
    "getRoleStr", 
    "isGrinchWeekendQuestID", 
    "isSpecialQuest", 
    "logging", 
    "typing", 
    "vehicleRoleStrToModel"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_feedModel", 
    "_getFirstConditionModelFromQuestModel", 
    "_packModel", 
    "_packPrize", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._feedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postbattleConditionModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._getFirstConditionModelFromQuestModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cardModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_feedModel", 
    "pack"
  ], 
  "bases": [
    "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker._feedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postbattleConditionModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker"
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_feedModel"
  ], 
  "bases": [
    "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker._feedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, postbattleConditionModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController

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

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Progression and Economy, Entities and Components, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Progression and Economy, Entities and Components, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Progression and Economy, Entities and Components, Missions and Objectives

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController"
}

**Additional Topics:** User Interface, Entities and Components, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescription", 
    "getIsEventMission", 
    "getPrecondition", 
    "getPrize", 
    "getQuestId", 
    "getRole", 
    "getTarget", 
    "setCurrent", 
    "setDescription", 
    "setIsEventMission", 
    "setPrecondition", 
    "setPrize", 
    "setQuestId", 
    "setRole", 
    "setTarget"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getIsEventMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Events and Handlers

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrecondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getQuestId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setIsEventMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Events and Handlers

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrecondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setQuestId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDescription", 
    "getPrize", 
    "getTitle", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setDescription", 
    "setPrize", 
    "setTitle", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setPrize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Battle Modes and Scenarios

### grinch_progression.gui.impl.lobby.views.quests_packer.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.calculatePrize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.getGrinchPostBattleUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.getGrinchUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.getRoleStr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.isGrinchWeekendQuestID

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.isSpecialQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### grinch_progression.gui.impl.lobby.views.quests_packer.vehicleRoleStrToModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roleStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

## Relationships

- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker - **INHERITS** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker._feedModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchPostBattleQuestUIDataPacker.pack (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getCurrent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setTarget (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getTarget (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getQuestId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setQuestId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setCurrent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setPrecondition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.setIsEventMission (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrecondition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getIsEventMission (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.MissionModel.getRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.quests_packer - **IMPORTS** -> constants (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker - **INHERITS** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchRandomDailyQuestUIDataPacker._feedModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker.pack (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._feedModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._packModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.GrinchDailyQuestUIDataPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.formatValue (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.BattleTokensBonus._getUserName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setCurrentProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getPrize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTitle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getCurrentProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTitle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.setTotalProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel.getTotalProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel - **DECLARES_METHOD** -> grinch_progression.gui.impl.lobby.views.quests_packer.PostBattleMissionModel._initialize (Runtime class dictionary)