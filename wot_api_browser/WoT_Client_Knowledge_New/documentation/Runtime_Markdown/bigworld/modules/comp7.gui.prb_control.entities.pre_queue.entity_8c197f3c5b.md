# comp7.gui.prb_control.entities.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/comp7.gui.prb_control.entities.pre_queue.entity
- **Objects:** 169
- **Updated:** 2026-12-02 10:58:25

## Objects

### comp7.gui.prb_control.entities.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/prb_control/entities/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "Comp7ActionsValidator", 
    "Comp7Entity", 
    "Comp7EntryPoint", 
    "Comp7Permissions", 
    "Comp7QueueCtx", 
    "Comp7Scheduler", 
    "Comp7VehiclesWatcher", 
    "Comp7ViewPresenter", 
    "FUNCTIONAL_FLAG", 
    "IComp7Controller", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "PrimeTimeStatus", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "SoftException", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "prequeue_storage_getter", 
    "typing", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7Entity__comp7Controller", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7EntryPoint__comp7Controller", 
    "_getUnavailableStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint._getUnavailableStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7Permissions__comp7Controller", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7Scheduler__checkLeave", 
    "_Comp7Scheduler__doLeave", 
    "_Comp7Scheduler__update", 
    "comp7Controller", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7VehiclesWatcher__comp7Ctrl", 
    "_Comp7VehiclesWatcher__itemsCache", 
    "_Comp7VehiclesWatcher__lobbyContext", 
    "_Comp7VehiclesWatcher__onServerSettingsChanged", 
    "_getAllowedVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7ViewPresenter__app", 
    "_Comp7ViewPresenter__comp7Ctrl", 
    "_Comp7ViewPresenter__isHangarViewLoaded", 
    "_Comp7ViewPresenter__isViewShown", 
    "_Comp7ViewPresenter__onViewLoaded", 
    "_Comp7ViewPresenter__settingsCore", 
    "_Comp7ViewPresenter__showOnboarding", 
    "_Comp7ViewPresenter__showView", 
    "_Comp7ViewPresenter__showWhatsNew", 
    "_Comp7ViewPresenter__subscribe", 
    "_Comp7ViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7", 
    "COMP7_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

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

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

### comp7.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter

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

### comp7.gui.prb_control.entities.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- comp7.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint.select (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7EntryPoint._getUnavailableStates (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7QueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__subscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showView (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ViewPresenter._Comp7ViewPresenter__app (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher.start (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__checkLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__update (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler._Comp7Scheduler__doLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.prbDispatcher (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Scheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._goToQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createActionsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.getPermissions (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.doSelectAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._doDequeue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.queue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._exitFromQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.leave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._makeQueueCtxByAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Entity._createScheduler (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createStateValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7ActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.pre_queue.entity.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.Comp7Permissions.canCreateSquad (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- comp7.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)