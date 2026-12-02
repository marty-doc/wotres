# RocketAccelerationController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/RocketAccelerationController
- **Objects:** 37
- **Updated:** 2026-12-02 10:57:03

## Objects

### RocketAccelerationController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/RocketAccelerationController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Event", 
    "ILifeCycleComponent", 
    "IMechanicComponent", 
    "List", 
    "ROCKET_ACCELERATION_STATE", 
    "ReprInjector", 
    "RocketAccelerationController", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_DEFAULT_OUTFIT", 
    "_logger", 
    "absolute_import", 
    "createComponentLifeCycleEvents", 
    "loadAppearancePrefab", 
    "logging", 
    "noexcept", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### RocketAccelerationController.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### RocketAccelerationController.ILifeCycleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getComponentParams", 
    "lifeCycleEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### RocketAccelerationController.ILifeCycleComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.ILifeCycleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### RocketAccelerationController.ILifeCycleComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.ILifeCycleComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### RocketAccelerationController.IMechanicComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### RocketAccelerationController.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.List"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.ROCKET_ACCELERATION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.ROCKET_ACCELERATION_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.ROCKET_ACCELERATION_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.ReprInjector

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

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_RocketAccelerationController__initAppearance", 
    "_RocketAccelerationController__onLoaded", 
    "_RocketAccelerationController__tryUpdatePrefab", 
    "cleanup", 
    "lifeCycleEvents", 
    "onDestroy", 
    "onLeaveWorld", 
    "sendStateToAllSubscribers", 
    "set_stateStatus", 
    "subscribe", 
    "tryActivate", 
    "unsubscribe", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__initAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path, root, _, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.sendStateToAllSubscribers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.subscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicle Physics and Movement

### RocketAccelerationController.RocketAccelerationController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### RocketAccelerationController.VehicleMechanicKey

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

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### RocketAccelerationController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### RocketAccelerationController.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, Vehicles, Vehicle Physics and Movement

### RocketAccelerationController._DEFAULT_OUTFIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicle Physics and Movement

### RocketAccelerationController.createComponentLifeCycleEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### RocketAccelerationController.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### RocketAccelerationController.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

## Relationships

- RocketAccelerationController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- RocketAccelerationController.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- RocketAccelerationController.List - **DECLARES_METHOD** -> RocketAccelerationController.List._gorg (Runtime class dictionary)
- RocketAccelerationController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.ReprInjector - **DECLARES_METHOD** -> RocketAccelerationController.ReprInjector.simple (Runtime class dictionary)
- RocketAccelerationController.ReprInjector - **DECLARES_METHOD** -> RocketAccelerationController.ReprInjector.withParent (Runtime class dictionary)
- RocketAccelerationController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- RocketAccelerationController.VehicleMechanicKey - **DECLARES_PROPERTY** -> RocketAccelerationController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- RocketAccelerationController - **IMPORTS** -> CGF (Runtime module namespace reference)
- RocketAccelerationController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- RocketAccelerationController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- RocketAccelerationController - **IMPORTS** -> logging (Runtime module namespace reference)
- RocketAccelerationController.RocketAccelerationController - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- RocketAccelerationController.RocketAccelerationController - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- RocketAccelerationController.RocketAccelerationController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__initAppearance (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.tryActivate (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_PROPERTY** -> RocketAccelerationController.RocketAccelerationController.lifeCycleEvents (Runtime property descriptor)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.subscribe (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.sendStateToAllSubscribers (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.onDestroy (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.cleanup (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.onLeaveWorld (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__onLoaded (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_PROPERTY** -> RocketAccelerationController.RocketAccelerationController.vehicleMechanicKey (Runtime property descriptor)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.unsubscribe (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController - **DECLARES_METHOD** -> RocketAccelerationController.RocketAccelerationController.set_stateStatus (Runtime class dictionary)
- RocketAccelerationController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- RocketAccelerationController - **IMPORTS** -> typing (Runtime module namespace reference)
- RocketAccelerationController.ROCKET_ACCELERATION_STATE - **DECLARES_METHOD** -> RocketAccelerationController.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- RocketAccelerationController.ILifeCycleComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.ILifeCycleComponent - **DECLARES_PROPERTY** -> RocketAccelerationController.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- RocketAccelerationController.ILifeCycleComponent - **DECLARES_METHOD** -> RocketAccelerationController.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- RocketAccelerationController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- RocketAccelerationController.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- RocketAccelerationController.Event - **DECLARES_METHOD** -> RocketAccelerationController.Event.clear (Runtime class dictionary)