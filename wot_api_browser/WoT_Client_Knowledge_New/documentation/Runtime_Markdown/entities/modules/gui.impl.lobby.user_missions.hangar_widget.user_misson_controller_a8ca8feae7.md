# gui.impl.lobby.user_missions.hangar_widget.user_misson_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.user_misson_controller
- **Objects:** 117
- **Updated:** 2026-12-02 11:13:50

## Objects

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/user_misson_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DailyQuestProvider", 
    "Event", 
    "IEventsCache", 
    "IGameSessionController", 
    "MissionController", 
    "MissionInitializer", 
    "MissionLoader", 
    "PremiumQuestProvider", 
    "WeeklyQuestProvider", 
    "WeightsModel", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "typing", 
    "umgConfigSchema", 
    "umgMissionsConfigSchema"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ITEM", 
    "_KEY", 
    "_checkEnabled", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Logic, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Statistics and Analytics, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Statistics and Analytics, Battle Logic, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_MissionController__onConfigModelUpdated", 
    "_onPremiumTypeChanged", 
    "_onSyncCompleted", 
    "destroy", 
    "eventsCache", 
    "gameSession", 
    "getSortedQuests", 
    "initData", 
    "refresh", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController._MissionController__onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController._onPremiumTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController._onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.getSortedQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.initData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "config", 
    "destroy", 
    "eventsCache", 
    "initialize", 
    "loader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addProviders", 
    "destroy", 
    "loadQuests", 
    "providers", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.addProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, providers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.loadQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader"
}

**Additional Topics:** User Interface, Missions and Objectives, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_checkEnabled", 
    "_itemsCache", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ITEM", 
    "_KEY", 
    "_checkEnabled", 
    "_setConditions", 
    "destroy", 
    "getQuests", 
    "updateConfig"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider._checkEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider._setConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, raw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider.updateConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_reprArgs", 
    "_weightByName", 
    "getWeightByName", 
    "weights"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel.getWeightByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.getSortedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.refresh (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.subscribe (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.unsubscribe (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.initData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionController._MissionController__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer.initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionInitializer.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.PremiumQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider._setConditions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeeklyQuestProvider._ITEM (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers.QuestProviderBase (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider._checkEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider.updateConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.DailyQuestProvider._ITEM (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.WeightsModel.getWeightByName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.loadQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.addProviders (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller.MissionLoader.updateConfig (Runtime class dictionary)