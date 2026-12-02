# gui.impl.lobby.battle_results.missions_progress.personal_missions_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.missions_progress.personal_missions_progress
- **Objects:** 184
- **Updated:** 2026-12-02 11:10:51

## Objects

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/missions_progress/personal_missions_progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "IEventsCache", 
    "ILobbyContext", 
    "IProgressionCategoryPresenter", 
    "MISSIONS_ROLES_TO_CATEGORIES", 
    "MissionCategory", 
    "MissionProgressTooltip", 
    "MissionsCategoryTooltip", 
    "PM3Status", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMissionsProgressModel", 
    "PersonalMissionsProgressPresenter", 
    "R", 
    "ViewComponent", 
    "dependency", 
    "getBattleResults", 
    "getBonusPacker", 
    "getBranchByOperationId", 
    "getMissionConfigData", 
    "isPMOperationAndMissionEnabled", 
    "packMissionsBonusModelAndTooltipData", 
    "showPersonalMissionsChain", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip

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

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.BackportTooltipWindow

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

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache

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

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter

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

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionCategory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSAULT", 
    "SNIPER", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionCategory._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionCategory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MissionProgressTooltip__itemsCache", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MissionsCategoryTooltip__eventsCache", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM3Status

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CAMPAIGN_COMPLETED_WITH_HONOR", 
    "OPERATION_COMPLETED_WITH_HONOR", 
    "OPERATION_MISSION_COMPLETE", 
    "OPERATION_MISSION_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM3Status._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM3Status"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getAllQuestsRequired", 
    "getCurrentPM3Status", 
    "getCurrentProgress", 
    "getMaxProgress", 
    "getMissionCategory", 
    "getMissionName", 
    "getNavigationEnabled", 
    "getQuests", 
    "getQuestsType", 
    "getRewards", 
    "getRewardsType", 
    "onNavigate", 
    "setAllQuestsRequired", 
    "setCurrentPM3Status", 
    "setCurrentProgress", 
    "setMaxProgress", 
    "setMissionCategory", 
    "setMissionName", 
    "setNavigationEnabled", 
    "setQuests", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getAllQuestsRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getCurrentPM3Status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getMaxProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getMissionCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getMissionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getQuestsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setAllQuestsRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setCurrentPM3Status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setMaxProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setMissionCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setMissionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setNavigationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_PersonalMissionsProgressPresenter__eventsCache", 
    "_PersonalMissionsProgressPresenter__fillRewards", 
    "_PersonalMissionsProgressPresenter__getCampaignStatus", 
    "_PersonalMissionsProgressPresenter__getTooltipData", 
    "_PersonalMissionsProgressPresenter__lobbyContext", 
    "_PersonalMissionsProgressPresenter__onNavigate", 
    "_PersonalMissionsProgressPresenter__onServerSettingsChanged", 
    "_PersonalMissionsProgressPresenter__onSwitcherUpdated", 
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

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__fillRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventId, rewardsModel, bonuses, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getCampaignStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isQuestFullyCompleted, pmOperations, operationFromPBS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onSwitcherUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.getPathToResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.R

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

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent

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

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.getBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isRewardScreen=False, isOperationCompleted=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.getBranchByOperationId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.getMissionConfigData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mission)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.isPMOperationAndMissionEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.packMissionsBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.showPersonalMissionsChain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables

## Relationships

- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionsCategoryTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionProgressTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **INHERITS** -> gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onSwitcherUpdated (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__getCampaignStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__fillRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressPresenter._PersonalMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getCurrentPM3Status (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getMissionName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setMissionName (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setMissionCategory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getMaxProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setCurrentPM3Status (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getAllQuestsRequired (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.setAllQuestsRequired (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getMissionCategory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PersonalMissionsProgressModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM3Status - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM3Status - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.PM3Status._member_type_ (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionCategory - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionCategory - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.missions_progress.personal_missions_progress.MissionCategory._member_type_ (Runtime class dictionary)