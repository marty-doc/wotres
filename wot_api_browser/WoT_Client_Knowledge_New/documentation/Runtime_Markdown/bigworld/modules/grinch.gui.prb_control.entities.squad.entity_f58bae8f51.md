# grinch.gui.prb_control.entities.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.squad.entity
- **Objects:** 188
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "GrinchSquadActionsValidator", 
    "GrinchSquadEntity", 
    "GrinchSquadEntryPoint", 
    "GrinchSquadScheduler", 
    "GrinchVehiclesWatcher", 
    "IEventsCache", 
    "IGrinchController", 
    "ILobbyContext", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectResult", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadRestrictionsMixin", 
    "absolute_import", 
    "account_helpers", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_eventDispatcher", 
    "selectorUtils", 
    "showHangar", 
    "storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator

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

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createScheduler", 
    "_onInventoryVehiclesUpdated", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_vehicleStateCondition", 
    "canInvite", 
    "doAction", 
    "doBattleQueue", 
    "doSelectAction", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "grinchCtrl", 
    "init", 
    "loadHangar", 
    "lobbyContext", 
    "setReserve", 
    "squadRestrictions", 
    "storage", 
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

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onInventoryVehiclesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onUnitMemberVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accoundDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint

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

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchSquadScheduler__grinchCtrl", 
    "_doLeave"
  ], 
  "bases": [
    "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.IEventsCache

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

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.prb_control.entities.squad.entity.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext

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

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.squad.entity.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SelectResult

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

### grinch.gui.prb_control.entities.squad.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.prb_control.entities.squad.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity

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

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### grinch.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint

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

### grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin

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

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.squadRestrictions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.squad.entity.g_clientUpdateManager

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

### grinch.gui.prb_control.entities.squad.entity.g_eventDispatcher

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

### grinch.gui.prb_control.entities.squad.entity.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### grinch.gui.prb_control.entities.squad.entity.storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- grinch.gui.prb_control.entities.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isVehicleSuitableForSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.squadRestrictions (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.hasSlotForVehicle (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.finiRestrictedRoleDataProvider (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin._createSquadRestrictionsProvider (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.initRestrictedRoleDataProvider (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadRestrictionsMixin.isSquadRestrictionValid (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.mixins.SquadRestrictionsMixin (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.squadRestrictions (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onServerSettingChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doSelectAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.setReserve (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getQueueType (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._vehicleStateCondition (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.canInvite (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.loadHangar (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.doBattleQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity._createScheduler (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadEntryPoint._doCreate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler - **INHERITS** -> grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity - **IMPORTS** -> account_helpers (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.clear (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.ILobbyContext - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SelectResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SelectResult._make (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.SelectResult.isProcessed (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SelectResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SelectResult._replace (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SelectResult._asdict (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SelectResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.SelectResult.newEntry (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getGroups (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.prefetcher (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.questsProgress (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCompensation (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.isStarted (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.start (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.waitForSync (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.stop (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.clear (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getRentAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getActions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getItemAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IEventsCache - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.GrinchSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)