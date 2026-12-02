# gui.impl.lobby.battle_results.missions_progress.daily_missions_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.daily_missions_progress
- **Objects:** 143
- **Updated:** 2026-12-02 11:10:50

## Objects

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/daily_missions_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "DailyMissionsProgressPresenter", 
    "DailyQuestProgressModel", 
    "DailyQuestTypes", 
    "DailyQuestsProgressModel", 
    "DailyTabs", 
    "EVENT_TYPE", 
    "EventStatus", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "R", 
    "TooltipData", 
    "ViewComponent", 
    "conditions", 
    "dependency", 
    "getBattleResults", 
    "getDailyMissionsBonusPacker", 
    "getEventUIDataPacker", 
    "getReceivedTokensInfo", 
    "isDailyQuest", 
    "isPremium", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "showDailyQuests"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_DailyMissionsProgressPresenter__createModel", 
    "_DailyMissionsProgressPresenter__eventsCache", 
    "_DailyMissionsProgressPresenter__getTooltipData", 
    "_DailyMissionsProgressPresenter__onNavigate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__createModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, pCur, pPrev, reset, complete, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getLevel", 
    "getNavigationEnabled", 
    "setLevel", 
    "setNavigationEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.getNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.setNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BONUS", 
    "EASY", 
    "EPIC", 
    "HARD", 
    "MEDIUM", 
    "PREMIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestTypes"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getDailyQuests", 
    "getDailyQuestsType", 
    "onNavigate", 
    "setDailyQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel.getDailyQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel.setDailyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EventStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "DONE", 
    "LOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EventStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EventStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.getDailyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.getReceivedTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.isDailyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.isPremium

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Store and Purchases

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.packBonusesWithTokensConvertionIfCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EventStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EventStatus - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.EventStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestTypes - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel.setDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyQuestsProgressModel.getDailyQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__createModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.daily_missions_progress.DailyMissionsProgressPresenter._DailyMissionsProgressPresenter__onNavigate (Runtime class dictionary)