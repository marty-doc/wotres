# gui.prb_control.entities.random.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.random.squad.entity
- **Objects:** 177
- **Updated:** 2026-12-02 11:15:30

## Objects

### gui.prb_control.entities.random.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/random/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BalancedSquadActionsHandler", 
    "BalancedSquadDynamicRosterSettings", 
    "DynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "ILobbyContext", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "RandomSquadActionsHandler", 
    "RandomSquadEntity", 
    "RandomSquadEntryPoint", 
    "RegularVehiclesWatcher", 
    "SelectResult", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "VehTypeForbiddenBalancedSquadActionsValidator", 
    "VehTypeForbiddenSquadActionsValidator", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isSquadHavePlayersInBattle", 
    "_validateUnitState"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings", 
    "_getVehicleLevels"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.DynamicRosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_extractSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.UnitRosterSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.DynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.random.squad.entity.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### gui.prb_control.entities.random.squad.entity.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.RandomSquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_vehicleStateCondition", 
    "doAction", 
    "doBattleQueue", 
    "doSelectAction", 
    "eventsCache", 
    "fini", 
    "getQueueType", 
    "getSquadLevelBounds", 
    "init", 
    "isBalancedSquadEnabled", 
    "lobbyContext", 
    "squadRestrictions", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity", 
    "gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.RandomSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doCreate"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RandomSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.RandomSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.RegularVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.random.squad.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### gui.prb_control.entities.random.squad.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.random.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.random.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.prb_control.entities.random.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.prb_control.entities.random.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.random.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.random.squad.entity.SquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createSquadRestrictionsProvider", 
    "finiRestrictedRoleDataProvider", 
    "hasSlotForVehicle", 
    "initRestrictedRoleDataProvider", 
    "isSquadRestrictionValid", 
    "isVehicleSuitableForSquad", 
    "squadRestrictions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.VehTypeForbiddenBalancedSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_validator.BalancedSquadActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.VehTypeForbiddenBalancedSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.VehTypeForbiddenBalancedSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.VehTypeForbiddenSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_validator.RandomSquadActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.VehTypeForbiddenSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.random.squad.entity.VehTypeForbiddenSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### gui.prb_control.entities.random.squad.entity.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.random.squad.entity.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.random.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.DynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntryPoint._doCreate (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.VehTypeForbiddenSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.random.squad.actions_validator.RandomSquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.VehTypeForbiddenSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.VehTypeForbiddenSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RegularVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.SquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings._extractSettings (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.BalancedSquadDynamicRosterSettings._getVehicleLevels (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.squadRestrictions (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._onServerSettingChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._createRosterSettings (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.init (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.doBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.RandomSquadEntity - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.RandomSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.VehTypeForbiddenBalancedSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.random.squad.actions_validator.BalancedSquadActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.VehTypeForbiddenBalancedSquadActionsValidator - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.VehTypeForbiddenBalancedSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.start (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> gui.prb_control.entities.random.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.stop (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.init (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.clear (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.update (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.IEventsCache - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.random.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.random.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.prb_control.entities.random.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.random.squad.entity.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)