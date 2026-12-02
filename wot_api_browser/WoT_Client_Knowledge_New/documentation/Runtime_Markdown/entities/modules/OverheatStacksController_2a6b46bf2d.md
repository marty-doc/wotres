# OverheatStacksController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/OverheatStacksController
- **Objects:** 67
- **Updated:** 2026-12-02 10:57:01

## Objects

### OverheatStacksController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/OverheatStacksController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "OverheatStacksController", 
    "OverheatStacksState", 
    "ReprInjector", 
    "STATE", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_LOG_OVERHEAT_STACKS_DEBUG", 
    "absolute_import", 
    "clamp", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.IMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatStacksController.IMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.IMechanicStatesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatStacksController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatStacksController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### OverheatStacksController.OverheatStacksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_curLevel", 
    "set_delayTimerElapsed", 
    "set_gainState", 
    "set_timeElapsed", 
    "set_timeNextGain", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatStacksController.OverheatStacksController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### OverheatStacksController.OverheatStacksController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### OverheatStacksController.OverheatStacksController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatStacksController.OverheatStacksController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### OverheatStacksController.OverheatStacksController.set_curLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksController.set_delayTimerElapsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables

### OverheatStacksController.OverheatStacksController.set_gainState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksController.set_timeElapsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksController.set_timeNextGain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### OverheatStacksController.OverheatStacksController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### OverheatStacksController.OverheatStacksState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "delayTimerProgress", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "OverheatStacksController.OverheatStacksState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksState.delayTimerProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables

### OverheatStacksController.OverheatStacksState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, curLevel, gainState, timeElapsed, delayTimerElapsed, timeNextGain, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatStacksController.OverheatStacksState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.OverheatStacksState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.OverheatStacksState"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CHARGE_MAX", 
    "CHARGE_MIN", 
    "DT_GAIN", 
    "DT_LOOSE", 
    "DT_PROGRESS_FULL", 
    "DT_PROGRESS_ZERO", 
    "NO_SHELL_IN_CHAMBER", 
    "NULL_STATE", 
    "STACK_GAIN", 
    "STACK_LOOSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.STATE._member_type_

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
  "owner_class": "OverheatStacksController.STATE"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### OverheatStacksController.VehicleDynamicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### OverheatStacksController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

### OverheatStacksController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatStacksController.VehicleMechanicKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### OverheatStacksController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatStacksController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### OverheatStacksController.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, Vehicles

### OverheatStacksController._LOG_OVERHEAT_STACKS_DEBUG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### OverheatStacksController.clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### OverheatStacksController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### OverheatStacksController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

## Relationships

- OverheatStacksController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> OverheatStacksController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- OverheatStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- OverheatStacksController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatStacksController.OverheatStacksState - **INHERITS** -> OverheatStacksController.OverheatStacksState (Runtime class __bases__)
- OverheatStacksController.OverheatStacksState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- OverheatStacksController.OverheatStacksState - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksState.fromComponentStatus (Runtime class dictionary)
- OverheatStacksController.OverheatStacksState - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksState.isTransition (Runtime class dictionary)
- OverheatStacksController.OverheatStacksState - **DECLARES_PROPERTY** -> OverheatStacksController.OverheatStacksState.delayTimerProgress (Runtime property descriptor)
- OverheatStacksController.OverheatStacksState - **DECLARES_PROPERTY** -> OverheatStacksController.OverheatStacksState.progress (Runtime property descriptor)
- OverheatStacksController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatStacksController.ReprInjector - **DECLARES_METHOD** -> OverheatStacksController.ReprInjector.simple (Runtime class dictionary)
- OverheatStacksController.ReprInjector - **DECLARES_METHOD** -> OverheatStacksController.ReprInjector.withParent (Runtime class dictionary)
- OverheatStacksController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatStacksController.IMechanicState - **DECLARES_METHOD** -> OverheatStacksController.IMechanicState.isTransition (Runtime class dictionary)
- OverheatStacksController.STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- OverheatStacksController.STATE - **DECLARES_METHOD** -> OverheatStacksController.STATE._member_type_ (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- OverheatStacksController.OverheatStacksController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- OverheatStacksController.OverheatStacksController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.set_delayTimerElapsed (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_PROPERTY** -> OverheatStacksController.OverheatStacksController.statesEvents (Runtime property descriptor)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.set_curLevel (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.getMechanicState (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.getComponentParams (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.set_timeNextGain (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.set_timeElapsed (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController._collectComponentParams (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.onDestroy (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController.set_gainState (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController._onAppearanceReady (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_METHOD** -> OverheatStacksController.OverheatStacksController._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatStacksController.OverheatStacksController - **DECLARES_PROPERTY** -> OverheatStacksController.OverheatStacksController.vehicleMechanicKey (Runtime property descriptor)
- OverheatStacksController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- OverheatStacksController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- OverheatStacksController - **IMPORTS** -> typing (Runtime module namespace reference)
- OverheatStacksController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- OverheatStacksController.VehicleMechanicKey - **DECLARES_PROPERTY** -> OverheatStacksController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- OverheatStacksController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatStacksController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> OverheatStacksController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- OverheatStacksController.IMechanicStatesComponent - **DECLARES_METHOD** -> OverheatStacksController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- OverheatStacksController - **IMPORTS** -> BigWorld (Runtime module namespace reference)