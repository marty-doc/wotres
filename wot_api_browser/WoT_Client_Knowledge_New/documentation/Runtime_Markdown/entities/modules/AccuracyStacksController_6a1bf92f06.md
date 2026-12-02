# AccuracyStacksController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AccuracyStacksController
- **Objects:** 58
- **Updated:** 2026-12-02 10:56:35

## Objects

### AccuracyStacksController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AccuracyStacksController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AccuracyStacksController", 
    "AccuracyStacksState", 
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
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AccuracyStacksController.AccuracyStacksController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.AccuracyStacksController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AccuracyStacksController.AccuracyStacksController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksController.set_abilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### AccuracyStacksController.AccuracyStacksController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.AccuracyStacksController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### AccuracyStacksController.AccuracyStacksState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "AccuracyStacksController.AccuracyStacksState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, stackDuration, speedThreshold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AccuracyStacksController.AccuracyStacksState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.AccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.AccuracyStacksState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.AccuracyStacksState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.IMechanicComponent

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AccuracyStacksController.IMechanicState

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.IMechanicState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.IMechanicStatesComponent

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AccuracyStacksController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.IMechanicStatesComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AccuracyStacksController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.IMechanicStatesComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, User Interface

### AccuracyStacksController.ReprInjector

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.ReprInjector"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.ReprInjector"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.VehicleDynamicComponent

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

### AccuracyStacksController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, User Interface

### AccuracyStacksController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, User Interface

### AccuracyStacksController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccuracyStacksController.VehicleDynamicComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface, Vehicles

### AccuracyStacksController.VehicleMechanicKey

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### AccuracyStacksController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccuracyStacksController.VehicleMechanicKey"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### AccuracyStacksController.VehicleMechanicKeys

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Vehicles

### AccuracyStacksController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AccuracyStacksController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### AccuracyStacksController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Equipment and Consumables

## Relationships

- AccuracyStacksController.AccuracyStacksState - **INHERITS** -> AccuracyStacksController.AccuracyStacksState (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksState - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksState.fromComponentStatus (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksState - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksState.isTransition (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksState - **DECLARES_PROPERTY** -> AccuracyStacksController.AccuracyStacksState.progress (Runtime property descriptor)
- AccuracyStacksController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> AccuracyStacksController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AccuracyStacksController.VehicleDynamicComponent - **DECLARES_METHOD** -> AccuracyStacksController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AccuracyStacksController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.ReprInjector - **DECLARES_METHOD** -> AccuracyStacksController.ReprInjector.simple (Runtime class dictionary)
- AccuracyStacksController.ReprInjector - **DECLARES_METHOD** -> AccuracyStacksController.ReprInjector.withParent (Runtime class dictionary)
- AccuracyStacksController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.IMechanicState - **DECLARES_METHOD** -> AccuracyStacksController.IMechanicState.isTransition (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_PROPERTY** -> AccuracyStacksController.AccuracyStacksController.statesEvents (Runtime property descriptor)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController._collectComponentParams (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController._onAppearanceReady (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController.getMechanicState (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController.onDestroy (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController.set_abilityState (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController.getComponentParams (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_METHOD** -> AccuracyStacksController.AccuracyStacksController._onComponentAppearanceUpdate (Runtime class dictionary)
- AccuracyStacksController.AccuracyStacksController - **DECLARES_PROPERTY** -> AccuracyStacksController.AccuracyStacksController.vehicleMechanicKey (Runtime property descriptor)
- AccuracyStacksController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- AccuracyStacksController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AccuracyStacksController - **IMPORTS** -> typing (Runtime module namespace reference)
- AccuracyStacksController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AccuracyStacksController.VehicleMechanicKey - **DECLARES_PROPERTY** -> AccuracyStacksController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AccuracyStacksController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AccuracyStacksController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> AccuracyStacksController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- AccuracyStacksController.IMechanicStatesComponent - **DECLARES_METHOD** -> AccuracyStacksController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- AccuracyStacksController - **IMPORTS** -> BigWorld (Runtime module namespace reference)