# gui.marathon.marathon_event_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.marathon.marathon_event_controller
- **Objects:** 200
- **Updated:** 2026-12-02 11:14:38

## Objects

### gui.marathon.marathon_event_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/marathon_event_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "Event", 
    "IEventsCache", 
    "IItemsCache", 
    "IMarathonEventsController", 
    "MarathonEvent", 
    "MarathonEventsController", 
    "MarathonResourceManager", 
    "Notifiable", 
    "PeriodicNotifier", 
    "_events", 
    "dependency", 
    "getMarathons", 
    "isPlayerAccount", 
    "marathonCreator", 
    "sf_lobby"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache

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

### gui.marathon.marathon_event_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.IMarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "_MarathonEvent__getHangarFlagHeaderIcon", 
    "_MarathonEvent__getHangarFlagStateIcon", 
    "_MarathonEvent__getProgress", 
    "_MarathonEvent__getRewardShownMarkKey", 
    "_MarathonEvent__getTooltip", 
    "_MarathonEvent__marathonFilterFunc", 
    "_MarathonEvent__rewardQuestsFilterFunc", 
    "_MarathonEvent__setScreenWasShown", 
    "_MarathonEvent__styleQuestFilterFunc", 
    "_eventsCache", 
    "_getQuestsWithRewards", 
    "_getRemainingRewards", 
    "_getUrl", 
    "_itemsCache", 
    "_lobbyContext", 
    "_packRewards", 
    "backBtnLabel", 
    "checkForWarnings", 
    "getClosestStatusUpdateTime", 
    "getExtraTimeToBuy", 
    "getFinishSaleTime", 
    "getHangarFlag", 
    "getMarathonDiscount", 
    "getMarathonFlagState", 
    "getMarathonPostProgress", 
    "getMarathonPostProgressionDiscount", 
    "getMarathonProgress", 
    "getMarathonQuests", 
    "getMarathonStyleUrlIgb", 
    "getMarathonVehicleUrl", 
    "getMarathonVehicleUrlIgb", 
    "getPreviewBuyBtnData", 
    "getQuestsData", 
    "getRewardsForQuestNumber", 
    "getState", 
    "getStyleQuestReward", 
    "getTokensData", 
    "getTooltipHeader", 
    "getUrl", 
    "getVehicleCrewReward", 
    "getVehiclePreviewTitleTooltip", 
    "hasIgbLink", 
    "icons", 
    "isAvailable", 
    "isEnabled", 
    "isPostRewardObtained", 
    "isRewardObtained", 
    "label", 
    "prbEntity", 
    "prefix", 
    "remainingPackedRewards", 
    "remainingRewards", 
    "rewardPostfix", 
    "setState", 
    "showFlagTooltipBottom", 
    "showRewardScreen", 
    "showRewardVideo", 
    "styleID", 
    "tabTooltip", 
    "tooltips", 
    "updateQuestsData", 
    "vehicle", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagStateIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getRewardShownMarkKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__marathonFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__setScreenWasShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__styleQuestFilterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, q)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent._getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEvent._getRemainingRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent._getUrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent._packRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.backBtnLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.checkForWarnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.marathon.marathon_event_controller.MarathonEvent.getClosestStatusUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getExtraTimeToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event_controller.MarathonEvent.getFinishSaleTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonFlagState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgressionDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonStyleUrlIgb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrlIgb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_controller.MarathonEvent.getPreviewBuyBtnData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.marathon.marathon_event_controller.MarathonEvent.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEvent.getRewardsForQuestNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEvent.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getStyleQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getVehicleCrewReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.getVehiclePreviewTitleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonEvent.hasIgbLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.icons

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.isPostRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.isRewardObtained

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.prefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.remainingPackedRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.remainingRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.rewardPostfix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.showFlagTooltipBottom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.showRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.showRewardVideo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEvent.styleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.tabTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.tooltips

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEvent.updateQuestsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEvent.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_event_controller.MarathonEvent.vehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEvent"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_MarathonEventsController__checkEvents", 
    "_MarathonEventsController__findByPrefix", 
    "_MarathonEventsController__getClosestStatusUpdateTime", 
    "_MarathonEventsController__onSyncCompleted", 
    "_MarathonEventsController__onViewLoaded", 
    "_MarathonEventsController__reloadNotification", 
    "_MarathonEventsController__stop", 
    "_MarathonEventsController__tryShowRewardScreen", 
    "_MarathonEventsController__updateFlagState", 
    "_eventsCache", 
    "_itemsCache", 
    "addMarathon", 
    "app", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "fini", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IMarathonEventsController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__checkEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__findByPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__getClosestStatusUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__reloadNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__tryShowRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__updateFlagState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marathonEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEventsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.marathon.marathon_event_controller.MarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonEventsController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.MarathonResourceManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_getDateTimeText", 
    "_getIcons", 
    "_getIconsResource", 
    "_getLabelObject", 
    "_getResouce", 
    "_getTitleMakeTooltip", 
    "_getTooltipString", 
    "_getTooltips", 
    "_getVehiclePreviewBodyString", 
    "_initialize", 
    "getBuyBtnDisabledData", 
    "getBuyBtnDiscountData", 
    "getBuyBtnEnabledData", 
    "getEmptyTooltip", 
    "getExtraTimeToBuy", 
    "getHangarFlag", 
    "getHangarFlagTooltip", 
    "getTitleNotStartedTooltip", 
    "getTitleTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getDateTimeText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event_controller.MarathonResourceManager._getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getIconsResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getLabelObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getResouce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getTitleMakeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipBody, addInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltipString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager._getVehiclePreviewBodyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonResourceManager._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDisabledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDiscountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discount, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnEnabledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager.getExtraTimeToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleNotStartedTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, finishSaleTime, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.MarathonResourceManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_event_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.marathon.marathon_event_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.marathon.marathon_event_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.marathon.marathon_event_controller.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.marathon.marathon_event_controller.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_event_controller.PeriodicNotifier"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.marathon.marathon_event_controller.getMarathons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.marathonCreator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event=<class 'gui.marathon.marathon_event.MarathonEvent'>, resourceManager=<class 'gui.marathon.marathon_resource_manager.MarathonResourceManager'>)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.marathon.marathon_event_controller.sf_lobby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.marathon.marathon_event_controller.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IMarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.sf_lobby - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonStyleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.isRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.prefix (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.rewardPostfix (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getVehiclePreviewTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.backBtnLabel (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.showRewardVideo (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.isEnabled (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getRewardShownMarkKey (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.vehicle (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.updateQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.hasIgbLink (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._packRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._getQuestsWithRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getVehicleCrewReward (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.styleID (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getPreviewBuyBtnData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.showRewardScreen (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.isPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonProgress (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__setScreenWasShown (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getStyleQuestReward (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.remainingRewards (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.checkForWarnings (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._getRemainingRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getHangarFlagStateIcon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getTooltipHeader (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.showFlagTooltipBottom (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonDiscount (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.tooltips (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.vehicleID (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__marathonFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._getUrl (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgressionDiscount (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.prbEntity (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.setState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.remainingPackedRewards (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getProgress (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.label (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getUrl (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__getTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonFlagState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonPostProgress (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getRewardsForQuestNumber (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEvent.icons (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.isAvailable (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getMarathonVehicleUrl (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent._MarathonEvent__styleQuestFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEvent - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEvent.getFinishSaleTime (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.Notifiable - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.Notifiable - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IMarathonEventsController (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEventsController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getMarathons (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.addMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.MarathonEventsController.app (Runtime property descriptor)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.fini (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__tryShowRewardScreen (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.onDisconnected (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__updateFlagState (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onSyncCompleted (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.delMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__reloadNotification (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyStarted (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__findByPrefix (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.onLobbyInited (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__onViewLoaded (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getPrefix (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__stop (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonEventsController - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonEventsController._MarathonEventsController__checkEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.marathon.marathon_event_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IItemsCache.items (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IItemsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IItemsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IItemsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IItemsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.marathon.marathon_event_controller.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.marathon.marathon_event_controller.PeriodicNotifier - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.start (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.marathon.marathon_event_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.stop (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.clear (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.marathon.marathon_event_controller.IEventsCache - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltips (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getLabelObject (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getTitleMakeTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getIconsResource (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDiscountData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getVehiclePreviewBodyString (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getDateTimeText (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlagTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getIcons (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getEmptyTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._initialize (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnDisabledData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getTooltipString (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getBuyBtnEnabledData (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager.getTitleNotStartedTooltip (Runtime class dictionary)
- gui.marathon.marathon_event_controller.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_event_controller.MarathonResourceManager._getResouce (Runtime class dictionary)
- gui.marathon.marathon_event_controller - **IMPORTS** -> Event (Runtime module namespace reference)