# gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater
- **Objects:** 24
- **Updated:** 2026-12-02 11:17:43

## Objects

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ContainersListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "IVehicleTrackedMechanicsView", 
    "VehicleTrackedMechanicsUpdater", 
    "VehiclesTrackingWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic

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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onTrackedMechanicsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanics)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "finalize", 
    "initialize", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher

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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater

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

**Additional Topics:** User Interface, Equipment and Consumables, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.view

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicle Physics and Movement

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Vehicle Physics and Movement

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater - **DECLARES_PROPERTY** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater - **IMPORTS** -> typing (Runtime module namespace reference)