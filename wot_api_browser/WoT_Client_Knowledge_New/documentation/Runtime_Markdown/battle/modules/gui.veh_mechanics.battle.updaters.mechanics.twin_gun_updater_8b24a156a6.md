# gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater
- **Objects:** 13
- **Updated:** 2026-12-02 11:17:43

## Objects

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_mechanics/battle/updaters/mechanics/twin_gun_updater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ITwinGunView", 
    "TwinGunUpdater", 
    "VehicleMechanicKeys", 
    "VehicleMechanicUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setDoubleBarrelMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView.setDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TwinGunUpdater__onActiveGunsUpdate", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater._TwinGunUpdater__onActiveGunsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater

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

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.ITwinGunView.setDoubleBarrelMode (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater - **INHERITS** -> gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater - **DECLARES_METHOD** -> gui.veh_mechanics.battle.updaters.mechanics.twin_gun_updater.TwinGunUpdater._TwinGunUpdater__onActiveGunsUpdate (Runtime class dictionary)