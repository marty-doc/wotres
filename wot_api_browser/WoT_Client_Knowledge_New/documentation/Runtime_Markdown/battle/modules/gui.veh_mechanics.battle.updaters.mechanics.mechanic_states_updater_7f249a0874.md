# gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater
- **Objects:** 8
- **Updated:** 2026-12-02 11:17:42

## Objects

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "VehicleMechanicStatesUpdater", 
    "VehicleMechanicUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater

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

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)