# comp7_light.gui.prb_control.entities.squad.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.squad.entity
- **Objects:** 160
- **Updated:** 2026-12-02 10:58:47

## Objects

### comp7_light.gui.prb_control.entities.squad.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/squad/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Comp7LightPrbAction", 
    "Comp7LightRosterSettings", 
    "Comp7LightScheduler", 
    "Comp7LightSquadActionsHandler", 
    "Comp7LightSquadActionsValidator", 
    "Comp7LightSquadEntity", 
    "Comp7LightSquadEntryPoint", 
    "Comp7LightVehiclesWatcher", 
    "Comp7LightViewPresenter", 
    "DynamicRosterSettings", 
    "FUNCTIONAL_FLAG", 
    "IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction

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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction.getSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings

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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7LightScheduler__checkLeave", 
    "_Comp7LightScheduler__comp7LightController", 
    "_Comp7LightScheduler__doLeave", 
    "_Comp7LightScheduler__update", 
    "fini", 
    "init", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsHandler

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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator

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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createPlayerValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createSlotsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7LightSquadEntity__comp7LightController", 
    "_Comp7LightSquadEntity__itemsCache", 
    "_Comp7LightSquadEntity__onPreviewVehicleSelected", 
    "_Comp7LightSquadEntity__onVehicleClientStateChanged", 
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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onPreviewVehicleSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onVehicleClientStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._buildStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgrID, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7LightSquadEntryPoint__comp7LightController", 
    "_doCreate", 
    "configure", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_Comp7LightVehiclesWatcher__comp7LightController", 
    "_Comp7LightVehiclesWatcher__itemsCache", 
    "_Comp7LightVehiclesWatcher__lobbyContext", 
    "_Comp7LightVehiclesWatcher__onServerSettingsChanged", 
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

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7LightViewPresenter__app", 
    "_Comp7LightViewPresenter__comp7LightCtrl", 
    "_Comp7LightViewPresenter__isHangarViewLoaded", 
    "_Comp7LightViewPresenter__isViewShown", 
    "_Comp7LightViewPresenter__onViewLoaded", 
    "_Comp7LightViewPresenter__settingsCore", 
    "_Comp7LightViewPresenter__showView", 
    "_Comp7LightViewPresenter__subscribe", 
    "_Comp7LightViewPresenter__unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings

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

### comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings._extractSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache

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

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.QUEUE_TYPE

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

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA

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

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity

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

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, v)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.showDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint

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

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx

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

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getAccountsToInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.squad.entity.g_currentPreviewVehicle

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

### comp7_light.gui.prb_control.entities.squad.entity.prequeue_storage_getter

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

### comp7_light.gui.prb_control.entities.squad.entity.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._updateVehicleState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.rejoin (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.doSelectAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.canKeepMode (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.setVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsHandler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.loadHangar (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._showUnitActionNames (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.showDialog (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity._buildPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntity.hasLockedState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.UnitRosterSettings (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.DynamicRosterSettings._extractSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.unit.entity.UnitEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.join (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint._doCreate (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntryPoint.configure (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.items (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IItemsCache - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IItemsCache.onDisconnected (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbAction (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightPrbAction.getSquadSize (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightScheduler._Comp7LightScheduler__update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getRequestType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.SquadSettingsCtx.getAccountsToInvite (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.squad.entity - **IMPORTS** -> json (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator - **INHERITS** -> gui.prb_control.entities.base.squad.actions_validator.SquadActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createSlotsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createPlayerValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NONE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SHELL (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.SECRET (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BADGE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ALL (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher.start (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onVehicleClientStateChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getQueueType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createRosterSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._buildStats (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsHandler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._Comp7LightSquadEntity__onPreviewVehicleSelected (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._showUnitActionNames (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.leave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightSquadEntity._createScheduler (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings - **INHERITS** -> gui.prb_control.items.unit_items.DynamicRosterSettings (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings._extractSettings (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.squad.entity.Comp7LightRosterSettings.updateSettings (Runtime class dictionary)