# gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress
- **Objects:** 149
- **Updated:** 2026-12-02 11:10:53

## Objects

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/weekly_missions_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "R", 
    "TooltipData", 
    "ViewComponent", 
    "WeeklyMissionsProgressPresenter", 
    "WeeklyQuestProgressModel", 
    "WeeklyQuestsProgressModel", 
    "conditions", 
    "dependency", 
    "getBattleResults", 
    "getReceivedTokensInfo", 
    "getWeeklyMissionsBonusPacker", 
    "isWeeklyQuest", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "showMissions"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.BackportTooltipWindow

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.R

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_WeeklyMissionsProgressPresenter__eventsCache", 
    "_WeeklyMissionsProgressPresenter__getTooltipData", 
    "_WeeklyMissionsProgressPresenter__onNavigate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_onLoading", 
    "_packBonuses", 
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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, pCur, pPrev, reset, complete, questTokensConvertion, questTokensCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pCur, model, data, questTokensConvertion, questTokensCount, complete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCurrentProgress", 
    "getEarned", 
    "getId", 
    "getIsCompleted", 
    "getNavigationEnabled", 
    "getTotalProgress", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCurrentProgress", 
    "setEarned", 
    "setId", 
    "setIsCompleted", 
    "setNavigationEnabled", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCommonConditionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setTotalProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getWeeklyQuests", 
    "getWeeklyQuestsType", 
    "onNavigate", 
    "setWeeklyQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.setWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.getReceivedTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.getWeeklyMissionsBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.isWeeklyQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.packBonusesWithTokensConvertionIfCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.showMissions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.setWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._packBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setEarned (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setTotalProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getEarned (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getTotalProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress - **IMPORTS** -> gui.server_events.conditions (Runtime module namespace reference)