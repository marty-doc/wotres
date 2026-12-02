# CrestMovingController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/CrestMovingController
- **Objects:** 54
- **Updated:** 2026-12-02 10:56:47

## Objects

### CrestMovingController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CrestMovingController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CREST_MOVING_STATE", 
    "CrestMovingController", 
    "CrestMovingState", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_logger", 
    "absolute_import", 
    "createMechanicStatesEvents", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.CREST_MOVING_STATE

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

**Additional Topics:** Equipment and Consumables

### CrestMovingController.CREST_MOVING_STATE._member_type_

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
  "owner_class": "CrestMovingController.CREST_MOVING_STATE"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### CrestMovingController.CREST_MOVING_STATE.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CrestMovingController.CREST_MOVING_STATE"
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.CrestMovingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getMechanicState", 
    "onDestroy", 
    "set_state", 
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

### CrestMovingController.CrestMovingController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### CrestMovingController.CrestMovingController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### CrestMovingController.CrestMovingController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.CrestMovingController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### CrestMovingController.CrestMovingController.set_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.CrestMovingController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### CrestMovingController.CrestMovingController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CrestMovingController.CrestMovingController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### CrestMovingController.CrestMovingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "CrestMovingController.CrestMovingState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.CrestMovingState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### CrestMovingController.CrestMovingState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.CrestMovingState"
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.IMechanicComponent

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

### CrestMovingController.IMechanicState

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

### CrestMovingController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### CrestMovingController.IMechanicStatesComponent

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

### CrestMovingController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### CrestMovingController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CrestMovingController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### CrestMovingController.VehicleDynamicComponent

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

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

### CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### CrestMovingController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

### CrestMovingController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

### CrestMovingController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

### CrestMovingController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CrestMovingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### CrestMovingController.VehicleMechanicKey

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

### CrestMovingController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CrestMovingController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### CrestMovingController.VehicleMechanicKeys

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

### CrestMovingController._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### CrestMovingController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- CrestMovingController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CrestMovingController.CREST_MOVING_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- CrestMovingController.CREST_MOVING_STATE - **DECLARES_PROPERTY** -> CrestMovingController.CREST_MOVING_STATE.isRunning (Runtime property descriptor)
- CrestMovingController.CREST_MOVING_STATE - **DECLARES_METHOD** -> CrestMovingController.CREST_MOVING_STATE._member_type_ (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- CrestMovingController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- CrestMovingController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- CrestMovingController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- CrestMovingController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> CrestMovingController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- CrestMovingController.VehicleDynamicComponent - **DECLARES_METHOD** -> CrestMovingController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- CrestMovingController - **IMPORTS** -> logging (Runtime module namespace reference)
- CrestMovingController.CrestMovingState - **INHERITS** -> CrestMovingController.CrestMovingState (Runtime class __bases__)
- CrestMovingController.CrestMovingState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- CrestMovingController.CrestMovingState - **DECLARES_METHOD** -> CrestMovingController.CrestMovingState.fromComponentStatus (Runtime class dictionary)
- CrestMovingController.CrestMovingState - **DECLARES_METHOD** -> CrestMovingController.CrestMovingState.isTransition (Runtime class dictionary)
- CrestMovingController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CrestMovingController.IMechanicState - **DECLARES_METHOD** -> CrestMovingController.IMechanicState.isTransition (Runtime class dictionary)
- CrestMovingController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- CrestMovingController.CrestMovingController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- CrestMovingController.CrestMovingController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- CrestMovingController.CrestMovingController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- CrestMovingController.CrestMovingController - **DECLARES_PROPERTY** -> CrestMovingController.CrestMovingController.statesEvents (Runtime property descriptor)
- CrestMovingController.CrestMovingController - **DECLARES_METHOD** -> CrestMovingController.CrestMovingController.set_state (Runtime class dictionary)
- CrestMovingController.CrestMovingController - **DECLARES_METHOD** -> CrestMovingController.CrestMovingController._onAppearanceReady (Runtime class dictionary)
- CrestMovingController.CrestMovingController - **DECLARES_METHOD** -> CrestMovingController.CrestMovingController.getMechanicState (Runtime class dictionary)
- CrestMovingController.CrestMovingController - **DECLARES_METHOD** -> CrestMovingController.CrestMovingController.onDestroy (Runtime class dictionary)
- CrestMovingController.CrestMovingController - **DECLARES_METHOD** -> CrestMovingController.CrestMovingController._onComponentAppearanceUpdate (Runtime class dictionary)
- CrestMovingController.CrestMovingController - **DECLARES_PROPERTY** -> CrestMovingController.CrestMovingController.vehicleMechanicKey (Runtime property descriptor)
- CrestMovingController - **IMPORTS** -> typing (Runtime module namespace reference)
- CrestMovingController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- CrestMovingController.VehicleMechanicKey - **DECLARES_PROPERTY** -> CrestMovingController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- CrestMovingController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- CrestMovingController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> CrestMovingController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- CrestMovingController.IMechanicStatesComponent - **DECLARES_METHOD** -> CrestMovingController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- CrestMovingController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- CrestMovingController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)