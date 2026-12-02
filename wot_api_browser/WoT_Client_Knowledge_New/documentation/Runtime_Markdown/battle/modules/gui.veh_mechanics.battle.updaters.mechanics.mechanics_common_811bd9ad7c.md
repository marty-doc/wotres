# gui.veh_mechanics.battle.updaters.mechanics.mechanics_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.mechanics.mechanics_common
- **Objects:** 20
- **Updated:** 2026-12-02 11:17:42

## Objects

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanics_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ContainersListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "VehicleMechanicUpdater", 
    "VehiclesTrackingWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.initialize (Runtime class dictionary)