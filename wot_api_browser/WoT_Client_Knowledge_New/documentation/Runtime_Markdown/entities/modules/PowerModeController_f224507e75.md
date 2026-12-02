# PowerModeController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PowerModeController
- **Objects:** 62
- **Updated:** 2026-12-02 10:57:02

## Objects

### PowerModeController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PowerModeController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "POWER_MODE_STATE", 
    "PowerModeController", 
    "PowerModeState", 
    "ReprInjector", 
    "VEHICLE_UPDATE_INTERVAL", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "clamp01", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.IMechanicComponent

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PowerModeController.IMechanicState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.IMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.IMechanicStatesComponent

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PowerModeController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.IMechanicStatesComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PowerModeController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.IMechanicStatesComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### PowerModeController.POWER_MODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_MODES", 
    "MAX_MODE", 
    "NOT_ACTIVE", 
    "PREPARING", 
    "STATIC_MODES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_PowerModeController__updateMechanicState", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "set_timeInfo", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeController._PowerModeController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### PowerModeController.PowerModeController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.PowerModeController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### PowerModeController.PowerModeController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeController.set_timeInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### PowerModeController.PowerModeController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### PowerModeController.PowerModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "activeProgress", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "PowerModeController.PowerModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeState.activeProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### PowerModeController.PowerModeState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.PowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.PowerModeState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.PowerModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.ReprInjector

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.VEHICLE_UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.03

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### PowerModeController.VehicleDynamicComponent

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

### PowerModeController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### PowerModeController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables, User Interface

### PowerModeController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PowerModeController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### PowerModeController.VehicleMechanicKey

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### PowerModeController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PowerModeController.VehicleMechanicKey"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### PowerModeController.VehicleMechanicKeys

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### PowerModeController.clamp01

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### PowerModeController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### PowerModeController.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- PowerModeController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PowerModeController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- PowerModeController.VehicleMechanicKey - **DECLARES_PROPERTY** -> PowerModeController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- PowerModeController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PowerModeController.ReprInjector - **DECLARES_METHOD** -> PowerModeController.ReprInjector.simple (Runtime class dictionary)
- PowerModeController.ReprInjector - **DECLARES_METHOD** -> PowerModeController.ReprInjector.withParent (Runtime class dictionary)
- PowerModeController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PowerModeController.IMechanicState - **DECLARES_METHOD** -> PowerModeController.IMechanicState.isTransition (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> PowerModeController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- PowerModeController.VehicleDynamicComponent - **DECLARES_METHOD** -> PowerModeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- PowerModeController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- PowerModeController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- PowerModeController - **IMPORTS** -> typing (Runtime module namespace reference)
- PowerModeController.PowerModeState - **INHERITS** -> PowerModeController.PowerModeState (Runtime class __bases__)
- PowerModeController.PowerModeState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- PowerModeController.PowerModeState - **DECLARES_METHOD** -> PowerModeController.PowerModeState.fromComponentStatus (Runtime class dictionary)
- PowerModeController.PowerModeState - **DECLARES_METHOD** -> PowerModeController.PowerModeState.isTransition (Runtime class dictionary)
- PowerModeController.PowerModeState - **DECLARES_PROPERTY** -> PowerModeController.PowerModeState.progress (Runtime property descriptor)
- PowerModeController.PowerModeState - **DECLARES_PROPERTY** -> PowerModeController.PowerModeState.activeProgress (Runtime property descriptor)
- PowerModeController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PowerModeController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> PowerModeController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- PowerModeController.IMechanicStatesComponent - **DECLARES_METHOD** -> PowerModeController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- PowerModeController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- PowerModeController.PowerModeController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- PowerModeController.PowerModeController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- PowerModeController.PowerModeController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- PowerModeController.PowerModeController - **DECLARES_PROPERTY** -> PowerModeController.PowerModeController.statesEvents (Runtime property descriptor)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController._onAppearanceReady (Runtime class dictionary)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController.onDestroy (Runtime class dictionary)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController.getMechanicState (Runtime class dictionary)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController._PowerModeController__updateMechanicState (Runtime class dictionary)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController._onComponentAppearanceUpdate (Runtime class dictionary)
- PowerModeController.PowerModeController - **DECLARES_PROPERTY** -> PowerModeController.PowerModeController.vehicleMechanicKey (Runtime property descriptor)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController.set_timeInfo (Runtime class dictionary)
- PowerModeController.PowerModeController - **DECLARES_METHOD** -> PowerModeController.PowerModeController.set_stateStatus (Runtime class dictionary)