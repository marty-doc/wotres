# gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater
- **Objects:** 22
- **Updated:** 2026-12-02 11:17:42

## Objects

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IMechanicPassengerView", 
    "VehicleMechanicPassengerUpdater", 
    "VehicleMechanicUpdater", 
    "VehiclePassengerInfoWatcher", 
    "absolute_import", 
    "eventHandler", 
    "hasVehiclePassengerCtrl", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setVisibleForPassenger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView.setVisibleForPassenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibleForPassenger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleMechanicPassengerUpdater__getVisibleByPassenger", 
    "_VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate", 
    "_VehicleMechanicPassengerUpdater__updateMechanicView", 
    "finalize", 
    "initialize", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater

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

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (passengerInfoWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.hasVehiclePassengerCtrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher - **INHERITS** -> gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView.setVisibleForPassenger (Runtime class dictionary)