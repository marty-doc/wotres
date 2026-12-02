# LowChargeShotPublicController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LowChargeShotPublicController
- **Objects:** 55
- **Updated:** 2026-12-02 10:56:59

## Objects

### LowChargeShotPublicController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/LowChargeShotPublicController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "IMechanicStatesComponent", 
    "IVehicleGunSlotComponent", 
    "LowChargeShotPublicController", 
    "LowChargeShotPublicMechanicState", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createLowChargeShotPublicStatesEvents", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.DEFAULT_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.IMechanicStatesComponent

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

### LowChargeShotPublicController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotPublicController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotPublicController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### LowChargeShotPublicController.IVehicleGunSlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.IVehicleGunSlotComponent.getGunInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.IVehicleGunSlotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.IVehicleGunSlotComponent.getVehicleSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.IVehicleGunSlotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.LowChargeShotPublicController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_LowChargeShotPublicController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicController._LowChargeShotPublicController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotPublicController.LowChargeShotPublicController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### LowChargeShotPublicController.LowChargeShotPublicController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotPublicController.LowChargeShotPublicController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### LowChargeShotPublicController.LowChargeShotPublicMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.LowChargeShotPublicMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotPublicController.LowChargeShotPublicMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.LowChargeShotPublicMechanicState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.ReprInjector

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

### LowChargeShotPublicController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotPublicController.VehicleDynamicComponent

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

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### LowChargeShotPublicController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

### LowChargeShotPublicController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotPublicController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotPublicController.VehicleMechanicKeys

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

### LowChargeShotPublicController.createLowChargeShotPublicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### LowChargeShotPublicController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

## Relationships

- LowChargeShotPublicController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> LowChargeShotPublicController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- LowChargeShotPublicController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicMechanicState.fromComponentStatus (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicMechanicState - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicMechanicState.isTransition (Runtime class dictionary)
- LowChargeShotPublicController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotPublicController.ReprInjector - **DECLARES_METHOD** -> LowChargeShotPublicController.ReprInjector.simple (Runtime class dictionary)
- LowChargeShotPublicController.ReprInjector - **DECLARES_METHOD** -> LowChargeShotPublicController.ReprInjector.withParent (Runtime class dictionary)
- LowChargeShotPublicController.IVehicleGunSlotComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- LowChargeShotPublicController.IVehicleGunSlotComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- LowChargeShotPublicController.IVehicleGunSlotComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- LowChargeShotPublicController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Instance found in module global namespace)
- LowChargeShotPublicController - **IMPORTS** -> typing (Runtime module namespace reference)
- LowChargeShotPublicController.LowChargeShotPublicController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicController - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_PROPERTY** -> LowChargeShotPublicController.LowChargeShotPublicController.statesEvents (Runtime property descriptor)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController._LowChargeShotPublicController__updateMechanicState (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController._collectComponentParams (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController._onAppearanceReady (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController.getMechanicState (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController.onDestroy (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController.getComponentParams (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotPublicController.LowChargeShotPublicController - **DECLARES_METHOD** -> LowChargeShotPublicController.LowChargeShotPublicController.set_stateStatus (Runtime class dictionary)
- LowChargeShotPublicController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotPublicController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> LowChargeShotPublicController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- LowChargeShotPublicController.IMechanicStatesComponent - **DECLARES_METHOD** -> LowChargeShotPublicController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)