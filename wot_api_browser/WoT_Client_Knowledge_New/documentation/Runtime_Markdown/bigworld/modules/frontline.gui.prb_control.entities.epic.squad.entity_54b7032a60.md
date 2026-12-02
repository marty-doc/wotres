# frontline.gui.prb_control.entities.epic.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/frontline.gui.prb_control.entities.epic.squad.entity
- **Objects:** 170
- **Updated:** 2026-12-02 10:59:17

## Objects

### frontline.gui.prb_control.entities.epic.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/prb_control/entities/epic/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BalancedSquadActionsHandler", 
    "EpicSquadActionsValidator", 
    "EpicSquadEntity", 
    "EpicSquadEntryPoint", 
    "EpicSquadRestrictionsProvider", 
    "EpicVehiclesWatcher", 
    "FUNCTIONAL_FLAG", 
    "IEventsCache", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "SquadSettingsCtx", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "prequeue_storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler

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

### frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createSlotsValidator", 
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createSquadRestrictionsProvider", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_showUnitActionNames", 
    "_vehicleStateCondition", 
    "eventsCache", 
    "fini", 
    "getQueueType", 
    "init", 
    "leave", 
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

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._createSquadRestrictionsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doCreate", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadRestrictionsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAllSelectedVehicles"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadRestrictionsProvider._getAllSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ignoreOwnVehiclesInUnit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadRestrictionsProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_EpicVehiclesWatcher__getWillBeUnlockedVehicles", 
    "_VEH_STATE_PRIORITIES", 
    "_getUnsuitableVehicles", 
    "_getVehiclesCustomStates", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher._EpicVehiclesWatcher__getWillBeUnlockedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.FUNCTIONAL_FLAG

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

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache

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

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext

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

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### frontline.gui.prb_control.entities.epic.squad.entity.PREBATTLE_ACTION_NAME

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

### frontline.gui.prb_control.entities.epic.squad.entity.PREBATTLE_TYPE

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

### frontline.gui.prb_control.entities.epic.squad.entity.QUEUE_TYPE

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

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity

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

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint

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

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin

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

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SquadSettingsCtx__accountsToInvite", 
    "getAccountsToInvite", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.prb_control.entities.epic.squad.entity.g_clientUpdateManager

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

### frontline.gui.prb_control.entities.epic.squad.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator._createStateValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint._doCreate (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.squadRestrictions (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._onServerSettingChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.getQueueType (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._createSquadRestrictionsProvider (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._createActionsHandler (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._createActionsValidator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._showUnitActionNames (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.leave (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity._vehicleStateCondition (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.fini (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.start (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.stop (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.init (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.prb_control.entities.epic.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher._EpicVehiclesWatcher__getWillBeUnlockedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadRestrictionsProvider - **INHERITS** -> gui.prb_control.entities.base.squad.components.SquadRestrictionsProvider (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadRestrictionsProvider - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.EpicSquadRestrictionsProvider._getAllSelectedVehicles (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.update (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext - **DECLARES_METHOD** -> frontline.gui.prb_control.entities.epic.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)