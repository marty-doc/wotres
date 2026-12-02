# cgf_components.crest_moving_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.crest_moving_manager
- **Objects:** 23
- **Updated:** 2026-12-02 10:57:53

## Objects

### cgf_components.crest_moving_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/crest_moving_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "CREST_MOVING_STATE", 
    "CrestMovingEffectsComponent", 
    "CrestMovingEffectsSystem", 
    "TYPE_CHECKING", 
    "VehicleMechanicKeys", 
    "VehiclesTrackingWatcher", 
    "_logger", 
    "absolute_import", 
    "getVehicleEntityByVehicleGameObject", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CREST_MOVING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "RUNNING_DOWN", 
    "RUNNING_UP", 
    "STOPPED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isRunning"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CREST_MOVING_STATE._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CREST_MOVING_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.crest_moving_manager.CREST_MOVING_STATE.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_manager.CREST_MOVING_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateTransition", 
    "soundMoveDown", 
    "soundMoveUp", 
    "soundStopDown", 
    "soundStopUp"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentCatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EffectsActivated", 
    "EffectsDeactivated", 
    "Reactions", 
    "_CrestMovingEffectsSystem__onStateChanged", 
    "_CrestMovingEffectsSystem__startMoving", 
    "_CrestMovingEffectsSystem__stopActiveSound", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsComponent, previousState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsComponent, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem"
}

**Additional Topics:** Sound and Audio, Visual Effects, Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.crest_moving_manager.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.crest_moving_manager.VehicleMechanicKeys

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

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher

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

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.crest_moving_manager._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### cgf_components.crest_moving_manager.getVehicleEntityByVehicleGameObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleGameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- cgf_components.crest_moving_manager.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_manager.CREST_MOVING_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- cgf_components.crest_moving_manager.CREST_MOVING_STATE - **DECLARES_PROPERTY** -> cgf_components.crest_moving_manager.CREST_MOVING_STATE.isRunning (Runtime property descriptor)
- cgf_components.crest_moving_manager.CREST_MOVING_STATE - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CREST_MOVING_STATE._member_type_ (Runtime class dictionary)
- cgf_components.crest_moving_manager - **IMPORTS** -> logging (Runtime module namespace reference)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent - **INHERITS** -> vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onStateTransition (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem - **INHERITS** -> gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsSystem.update (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem - **DECLARES_METHOD** -> cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving (Runtime class dictionary)
- cgf_components.crest_moving_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.crest_moving_manager - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)