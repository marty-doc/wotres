# DualAccuracy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/DualAccuracy
- **Objects:** 50
- **Updated:** 2026-12-02 10:56:49

## Objects

### DualAccuracy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DualAccuracy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DUAL_ACCURACY_STATE", 
    "DualAccuracy", 
    "Event", 
    "IGunMechanicComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_DEFAULT_ACCURACY_FACTOR", 
    "absolute_import", 
    "division"
  ]
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DUAL_ACCURACY_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "NONE", 
    "NOT_ACTIVE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DUAL_ACCURACY_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DUAL_ACCURACY_STATE"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DualAccuracy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getCurrentDualAccuracyFactor", 
    "getDualAccuracyFactor", 
    "isActive", 
    "onDestroy", 
    "set_state", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DualAccuracy._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.DualAccuracy._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.DualAccuracy._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.DualAccuracy.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.DualAccuracy.getCurrentDualAccuracyFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DualAccuracy.getDualAccuracyFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DualAccuracy.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DualAccuracy.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### DualAccuracy.DualAccuracy.set_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.DualAccuracy.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DualAccuracy.DualAccuracy"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### DualAccuracy.IGunMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.ReprInjector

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

### DualAccuracy.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### DualAccuracy.VehicleDynamicComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### DualAccuracy.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### DualAccuracy.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DualAccuracy.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### DualAccuracy.VehicleMechanicKey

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

### DualAccuracy.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DualAccuracy.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### DualAccuracy.VehicleMechanicKeys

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

### DualAccuracy._DEFAULT_ACCURACY_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- DualAccuracy.DUAL_ACCURACY_STATE - **DECLARES_METHOD** -> DualAccuracy.DUAL_ACCURACY_STATE.toString (Runtime class dictionary)
- DualAccuracy.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- DualAccuracy.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- DualAccuracy.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DualAccuracy.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DualAccuracy.ReprInjector - **DECLARES_METHOD** -> DualAccuracy.ReprInjector.simple (Runtime class dictionary)
- DualAccuracy.ReprInjector - **DECLARES_METHOD** -> DualAccuracy.ReprInjector.withParent (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_PROPERTY** -> DualAccuracy.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- DualAccuracy.VehicleDynamicComponent - **DECLARES_METHOD** -> DualAccuracy.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- DualAccuracy.DualAccuracy - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy.set_state (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy.getComponentParams (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy.getDualAccuracyFactor (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy._collectComponentParams (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy.onDestroy (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy.getCurrentDualAccuracyFactor (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy._onComponentAppearanceUpdate (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_PROPERTY** -> DualAccuracy.DualAccuracy.vehicleMechanicKey (Runtime property descriptor)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy.isActive (Runtime class dictionary)
- DualAccuracy.DualAccuracy - **DECLARES_METHOD** -> DualAccuracy.DualAccuracy._onComponentAvatarUpdate (Runtime class dictionary)
- DualAccuracy.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- DualAccuracy.VehicleMechanicKey - **DECLARES_PROPERTY** -> DualAccuracy.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- DualAccuracy - **IMPORTS** -> Event (Runtime module namespace reference)