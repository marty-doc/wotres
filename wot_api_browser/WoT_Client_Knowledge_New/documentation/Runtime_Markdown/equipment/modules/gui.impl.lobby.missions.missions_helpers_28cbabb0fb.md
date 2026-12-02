# gui.impl.lobby.missions.missions_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.missions.missions_helpers
- **Objects:** 101
- **Updated:** 2026-12-02 11:12:37

## Objects

### gui.impl.lobby.missions.missions_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/missions/missions_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "DefaultMissionsGuiHelper", 
    "IEventsCache", 
    "IItemsCache", 
    "IMissionsGuiHelper", 
    "MapboxMissionsGuiHelper", 
    "NUM_OF_COMMON_DAILY_QUESTS", 
    "PREMIUM_TYPE", 
    "RandomMissionsGuiHelper", 
    "RandomNP2MissionsGuiHelper", 
    "RewardProgressTypes", 
    "WinbackMissionsGuiHelper", 
    "areCommonQuestsCompleted", 
    "dependency", 
    "first", 
    "formatCompleteCount", 
    "getDailyEpicQuestToken", 
    "getQuestsToMarkAsViewed", 
    "getRewardProgressType", 
    "isEpicQuestEnabled", 
    "isPremiumPlusAccount", 
    "markQuestProgressAsViewed", 
    "needToUpdateQuestsInModel", 
    "needToUpdateQuestsInModelByIds", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Store and Purchases

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.missions.missions_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.impl.lobby.missions.missions_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache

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

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Vehicles

### gui.impl.lobby.missions.missions_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.NUM_OF_COMMON_DAILY_QUESTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.activePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, premMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.initialData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE"
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.RewardProgressTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "EPICQUEST", 
    "WINBACK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.missions.missions_helpers.RewardProgressTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RewardProgressTypes"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.areCommonQuestsCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.missions.missions_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.formatCompleteCount

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.getDailyEpicQuestToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.missions.missions_helpers.getQuestsToMarkAsViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.getRewardProgressType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.missions.missions_helpers.isEpicQuestEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.impl.lobby.missions.missions_helpers.isPremiumPlusAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Store and Purchases

### gui.impl.lobby.missions.missions_helpers.markQuestProgressAsViewed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives

### gui.impl.lobby.missions.missions_helpers.needToUpdateQuestsInModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, questsInModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface

### gui.impl.lobby.missions.missions_helpers.needToUpdateQuestsInModelByIds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quests, questIdsInModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, User Interface

## Relationships

- gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RewardProgressTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.RewardProgressTypes - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.RewardProgressTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper - **DECLARES_METHOD** -> gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.lobby.missions.missions_helpers - **IMPORTS** -> typing (Runtime module namespace reference)