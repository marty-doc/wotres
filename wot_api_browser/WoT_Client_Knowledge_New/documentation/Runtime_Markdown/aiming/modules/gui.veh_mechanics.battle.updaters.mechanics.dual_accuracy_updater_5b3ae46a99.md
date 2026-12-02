# gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater
- **Objects:** 13
- **Updated:** 2026-12-02 11:17:42

## Objects

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DualAccuracyUpdater", 
    "IDualAccuracyView", 
    "VehicleMechanicKeys", 
    "VehicleMechanicUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DualAccuracyUpdater__onSetDualAccState", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setDualAccuracyState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView.setDualAccuracyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView.setDualAccuracyState (Runtime class dictionary)