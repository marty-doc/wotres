# gui.battle_results.progress.progress_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.progress.progress_helpers
- **Objects:** 156
- **Updated:** 2026-12-02 11:04:38

## Objects

### gui.battle_results.progress.progress_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/progress/progress_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "DogTagProgress", 
    "IBattleResultsService", 
    "IEventsCache", 
    "ILobbyContext", 
    "MAX_GRADE_ID", 
    "PM_BRANCH", 
    "PrestigeProgress", 
    "componentConfigAdapter", 
    "createDogTagInfo", 
    "createPrestigeInfo", 
    "deepcopy", 
    "dependency", 
    "first", 
    "getCurrentGrade", 
    "getCurrentProgress", 
    "getDogTagsProgress", 
    "getPrestigeProgress", 
    "getReceivedTokensInfo", 
    "hasVehiclePrestige", 
    "isPMOperationAndMissionEnabled", 
    "isQuestCompleted", 
    "mapGradeIDToUI", 
    "namedtuple", 
    "packQuestProgressData", 
    "prestigePointsToXP", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.DogTagProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DogTagProgress(componentId, compGrade, dogTagType, unlockType)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compGrade", 
    "componentId", 
    "dogTagType", 
    "unlockType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.progress.progress_helpers.DogTagProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.DogTagProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DogTagProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.DogTagProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DogTagProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.DogTagProgress.compGrade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.DogTagProgress.componentId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.progress.progress_helpers.DogTagProgress.dogTagType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.DogTagProgress.unlockType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_helpers.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_results.progress.progress_helpers.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.progress.progress_helpers.MAX_GRADE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PM_BRANCH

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrestigeProgress(vehCD, oldGradeType, currentGradeType, oldGrade, currentGrade, oldLvl, newLvl, currentXP, currentNextLvlXP, oldXP, oldNextLvlXP, gainedXP)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentGrade", 
    "currentGradeType", 
    "currentNextLvlXP", 
    "currentXP", 
    "gainedXP", 
    "newLvl", 
    "oldGrade", 
    "oldGradeType", 
    "oldLvl", 
    "oldNextLvlXP", 
    "oldXP", 
    "vehCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrestigeProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrestigeProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGrade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGradeType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentNextLvlXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.gainedXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.newLvl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGrade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGradeType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldLvl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldNextLvlXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.PrestigeProgress.vehCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.componentConfigAdapter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_results.progress.progress_helpers.createDogTagInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentId, dogTagType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.createPrestigeInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, prestigeData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.getCurrentGrade

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentLvl, vehCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.getCurrentProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.getDogTagsProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.getPrestigeProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.getReceivedTokensInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.hasVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.battle_results.progress.progress_helpers.isPMOperationAndMissionEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.isQuestCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, pPrev, pCur)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.mapGradeIDToUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gradeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.progress.progress_helpers.packQuestProgressData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID, allCommonQuests, qProgress, isCompleted)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_results.progress.progress_helpers.prestigePointsToXP

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.progress.progress_helpers.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.DogTagProgress._make (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.DogTagProgress.compGrade (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.DogTagProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.DogTagProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.DogTagProgress.dogTagType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.DogTagProgress.componentId (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.DogTagProgress.unlockType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.progress.progress_helpers.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers - **EXPOSES_RUNTIME_INSTANCE** -> dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGradeType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.oldNextLvlXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.PrestigeProgress._make (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.PrestigeProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.PrestigeProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGrade (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.newLvl (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.oldLvl (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.gainedXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.currentNextLvlXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.oldXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.currentXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.vehCD (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGrade (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGradeType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.start (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.progress.progress_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.init (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.update (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.progress.progress_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.progress.progress_helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)