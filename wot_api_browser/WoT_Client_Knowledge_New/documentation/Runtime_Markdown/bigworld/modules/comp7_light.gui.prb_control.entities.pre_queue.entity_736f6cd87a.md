# comp7_light.gui.prb_control.entities.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.pre_queue.entity
- **Objects:** 128
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "Comp7LightActionsValidator", 
    "Comp7LightEntity", 
    "Comp7LightEntryPoint", 
    "Comp7LightPermissions", 
    "Comp7LightQueueCtx", 
    "Comp7LightScheduler", 
    "Comp7LightVehiclesWatcher", 
    "Comp7LightViewPresenter", 
    "FUNCTIONAL_FLAG", 
    "IComp7LightController", 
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

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7LightEntity__comp7LightController", 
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

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7LightEntryPoint__comp7LightController", 
    "_getUnavailableStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint._getUnavailableStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_Comp7LightPermissions__comp7LightController", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### comp7_light.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### comp7_light.gui.prb_control.entities.pre_queue.entity.SoftException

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter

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

### comp7_light.gui.prb_control.entities.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- comp7_light.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__onViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__showView (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isViewShown (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__isHangarViewLoaded (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__app (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightViewPresenter._Comp7LightViewPresenter__subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__doLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__checkLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightScheduler._Comp7LightScheduler__update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createStateValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightActionsValidator._createVehiclesValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightPermissions.canCreateSquad (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.stop (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher.start (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._getValidLevels (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightVehiclesWatcher._Comp7LightVehiclesWatcher__onServerSettingsChanged (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint._getUnavailableStates (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntryPoint.select (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._goToQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createActionsValidator (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.getPermissions (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.doSelectAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doQueue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._doDequeue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.queue (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._exitFromQueueUI (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.leave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._makeQueueCtxByAction (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.pre_queue.entity.Comp7LightEntity._createScheduler (Runtime class dictionary)