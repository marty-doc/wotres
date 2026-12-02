# comp7.gui.prb_control.entities.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/comp7.gui.prb_control.entities.squad.entity
- **Objects:** 201
- **Updated:** 2026-12-02 10:58:26

## Objects

### comp7.gui.prb_control.entities.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/prb_control/entities/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Comp7PrbAction", 
    "Comp7RosterSettings", 
    "Comp7Scheduler", 
    "Comp7SquadActionsHandler", 
    "Comp7SquadActionsValidator", 
    "Comp7SquadEntity", 
    "Comp7SquadEntryPoint", 
    "Comp7VehiclesWatcher", 
    "Comp7ViewPresenter", 
    "DynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IComp7Controller", 
    "IItemsCache", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "REQ_CRITERIA", 
    "SquadEntity", 
    "SquadEntryPoint", 
    "SquadSettingsCtx", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_prbCtrlEvents", 
    "json", 
    "prequeue_storage_getter", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSquadSize"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbAction"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7PrbAction.getSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7PrbAction"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractSettings", 
    "updateSettings"
  ], 
  "bases": [
    "gui.prb_control.items.unit_items.DynamicRosterSettings"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler._Comp7Scheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler._Comp7Scheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler._Comp7Scheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsHandler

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

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createPlayerValidator", 
    "_createSlotsValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7SquadEntity__comp7Controller", 
    "_Comp7SquadEntity__itemsCache", 
    "_Comp7SquadEntity__onPreviewVehicleSelected", 
    "_Comp7SquadEntity__onVehicleClientStateChanged", 
    "_buildStats", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createRosterSettings", 
    "_createScheduler", 
    "_showUnitActionNames", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._Comp7SquadEntity__onPreviewVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._Comp7SquadEntity__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._buildStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7SquadEntryPoint__comp7Ctrl", 
    "_doCreate", 
    "configure", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.DynamicRosterSettings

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

### comp7.gui.prb_control.entities.squad.entity.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.DynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Logic, Crew and Skills, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Crew and Skills, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IComp7Controller"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7.gui.prb_control.entities.squad.entity.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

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

### comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.QUEUE_TYPE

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

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.SquadEntity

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

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint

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

### comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx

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

### comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.prb_control.entities.squad.entity.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7.gui.prb_control.entities.squad.entity.prequeue_storage_getter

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

### comp7.gui.prb_control.entities.squad.entity.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint._doCreate (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntryPoint.configure (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.DynamicRosterSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__unsubscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__subscribe (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__isViewShown (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__showView (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__showWhatsNew (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__showOnboarding (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.Comp7ViewPresenter._Comp7ViewPresenter__app (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.waitForSync (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.items (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.update (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler._Comp7Scheduler__checkLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler._Comp7Scheduler__update (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler._Comp7Scheduler__doLeave (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler.prbDispatcher (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7Scheduler.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._Comp7SquadEntity__onPreviewVehicleSelected (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.fini (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.getQueueType (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createRosterSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._buildStats (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createActionsHandler (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createActionsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._showUnitActionNames (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.leave (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity.init (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._createScheduler (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadEntity._Comp7SquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.prb_control.entities.squad.entity - **IMPORTS** -> json (Runtime module namespace reference)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.prb_control.entities.squad.entity.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.prb_control.entities.squad.entity.Comp7PrbAction - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7PrbAction - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7PrbAction.getSquadSize (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NONE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SHELL (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SECRET (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BADGE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ALL (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings._extractSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7RosterSettings.updateSettings (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator._createPlayerValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7SquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher.stop (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._Comp7VehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher.start (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher - **DECLARES_METHOD** -> comp7.gui.prb_control.entities.squad.entity.Comp7VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)