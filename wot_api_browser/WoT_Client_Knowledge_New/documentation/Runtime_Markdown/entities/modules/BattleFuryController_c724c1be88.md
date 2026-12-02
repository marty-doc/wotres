# BattleFuryController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/BattleFuryController
- **Objects:** 56
- **Updated:** 2026-12-02 10:56:43

## Objects

### BattleFuryController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BattleFuryController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleFuryController", 
    "BattleFuryState", 
    "BigWorld", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables

### BattleFuryController.BattleFuryController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.BattleFuryController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### BattleFuryController.BattleFuryController.set_abilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### BattleFuryController.BattleFuryController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### BattleFuryController.BattleFuryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "duration", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "BattleFuryController.BattleFuryState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryState.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BattleFuryController.BattleFuryState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.BattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.BattleFuryState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.BattleFuryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.IMechanicComponent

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BattleFuryController.IMechanicState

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.IMechanicState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.IMechanicStatesComponent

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BattleFuryController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.IMechanicStatesComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### BattleFuryController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.IMechanicStatesComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### BattleFuryController.ReprInjector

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.ReprInjector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.ReprInjector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.VehicleDynamicComponent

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

### BattleFuryController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### BattleFuryController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### BattleFuryController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFuryController.VehicleDynamicComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### BattleFuryController.VehicleMechanicKey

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### BattleFuryController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BattleFuryController.VehicleMechanicKey"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### BattleFuryController.VehicleMechanicKeys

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### BattleFuryController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BattleFuryController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

## Relationships

- BattleFuryController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> BattleFuryController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- BattleFuryController.VehicleDynamicComponent - **DECLARES_METHOD** -> BattleFuryController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- BattleFuryController.BattleFuryController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- BattleFuryController.BattleFuryController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- BattleFuryController.BattleFuryController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- BattleFuryController.BattleFuryController - **DECLARES_PROPERTY** -> BattleFuryController.BattleFuryController.statesEvents (Runtime property descriptor)
- BattleFuryController.BattleFuryController - **DECLARES_METHOD** -> BattleFuryController.BattleFuryController._onAppearanceReady (Runtime class dictionary)
- BattleFuryController.BattleFuryController - **DECLARES_METHOD** -> BattleFuryController.BattleFuryController.getMechanicState (Runtime class dictionary)
- BattleFuryController.BattleFuryController - **DECLARES_METHOD** -> BattleFuryController.BattleFuryController.onDestroy (Runtime class dictionary)
- BattleFuryController.BattleFuryController - **DECLARES_METHOD** -> BattleFuryController.BattleFuryController.set_abilityState (Runtime class dictionary)
- BattleFuryController.BattleFuryController - **DECLARES_METHOD** -> BattleFuryController.BattleFuryController._onComponentAppearanceUpdate (Runtime class dictionary)
- BattleFuryController.BattleFuryController - **DECLARES_PROPERTY** -> BattleFuryController.BattleFuryController.vehicleMechanicKey (Runtime property descriptor)
- BattleFuryController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleFuryController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleFuryController.ReprInjector - **DECLARES_METHOD** -> BattleFuryController.ReprInjector.simple (Runtime class dictionary)
- BattleFuryController.ReprInjector - **DECLARES_METHOD** -> BattleFuryController.ReprInjector.withParent (Runtime class dictionary)
- BattleFuryController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleFuryController.IMechanicState - **DECLARES_METHOD** -> BattleFuryController.IMechanicState.isTransition (Runtime class dictionary)
- BattleFuryController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- BattleFuryController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- BattleFuryController - **IMPORTS** -> typing (Runtime module namespace reference)
- BattleFuryController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- BattleFuryController.VehicleMechanicKey - **DECLARES_PROPERTY** -> BattleFuryController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- BattleFuryController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleFuryController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> BattleFuryController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- BattleFuryController.IMechanicStatesComponent - **DECLARES_METHOD** -> BattleFuryController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- BattleFuryController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- BattleFuryController.BattleFuryState - **INHERITS** -> BattleFuryController.BattleFuryState (Runtime class __bases__)
- BattleFuryController.BattleFuryState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- BattleFuryController.BattleFuryState - **DECLARES_METHOD** -> BattleFuryController.BattleFuryState.fromComponentStatus (Runtime class dictionary)
- BattleFuryController.BattleFuryState - **DECLARES_METHOD** -> BattleFuryController.BattleFuryState.isTransition (Runtime class dictionary)
- BattleFuryController.BattleFuryState - **DECLARES_PROPERTY** -> BattleFuryController.BattleFuryState.duration (Runtime property descriptor)
- BattleFuryController.BattleFuryState - **DECLARES_PROPERTY** -> BattleFuryController.BattleFuryState.progress (Runtime property descriptor)