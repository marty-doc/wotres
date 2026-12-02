# comp7_light.gui.prb_control.entities.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.prb_control.entities.scheduler
- **Objects:** 38
- **Updated:** 2026-12-02 10:58:46

## Objects

### comp7_light.gui.prb_control.entities.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/prb_control/entities/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseScheduler", 
    "BigWorld", 
    "Comp7LightScheduler", 
    "IComp7LightController", 
    "LeavePrbAction", 
    "PrimeTimeStatus", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_eventDispatcher", 
    "prbDispatcherProperty"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.BaseScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler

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

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__checkLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController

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

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.prb_control.entities.scheduler.IComp7LightController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.PrimeTimeStatus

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

**Additional Topics:** User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### comp7_light.gui.prb_control.entities.scheduler.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

## Relationships

- comp7_light.gui.prb_control.entities.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- comp7_light.gui.prb_control.entities.scheduler.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.BaseScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.BaseScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.BaseScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__doLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.fini (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__checkLeave (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler.init (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.Comp7LightScheduler._Comp7LightScheduler__update (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.prb_control.entities.scheduler.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.prb_control.entities.scheduler - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_light.gui.prb_control.entities.scheduler.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)