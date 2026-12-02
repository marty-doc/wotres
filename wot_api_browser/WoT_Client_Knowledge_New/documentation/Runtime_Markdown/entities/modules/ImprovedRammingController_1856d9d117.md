# ImprovedRammingController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ImprovedRammingController
- **Objects:** 38
- **Updated:** 2026-12-02 10:56:54

## Objects

### ImprovedRammingController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ImprovedRammingController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IMechanicComponent", 
    "ImprovedRammingController", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### ImprovedRammingController.IMechanicComponent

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

### ImprovedRammingController.ImprovedRammingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### ImprovedRammingController.ImprovedRammingController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImprovedRammingController.ImprovedRammingController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ImprovedRammingController.ReprInjector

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

### ImprovedRammingController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### ImprovedRammingController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### ImprovedRammingController.VehicleDynamicComponent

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

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### ImprovedRammingController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

### ImprovedRammingController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImprovedRammingController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ImprovedRammingController.VehicleMechanicKey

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

### ImprovedRammingController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImprovedRammingController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ImprovedRammingController.VehicleMechanicKeys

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

## Relationships

- ImprovedRammingController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> ImprovedRammingController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ImprovedRammingController.VehicleDynamicComponent - **DECLARES_METHOD** -> ImprovedRammingController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ImprovedRammingController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ImprovedRammingController.ReprInjector - **DECLARES_METHOD** -> ImprovedRammingController.ReprInjector.simple (Runtime class dictionary)
- ImprovedRammingController.ReprInjector - **DECLARES_METHOD** -> ImprovedRammingController.ReprInjector.withParent (Runtime class dictionary)
- ImprovedRammingController.ImprovedRammingController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ImprovedRammingController.ImprovedRammingController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- ImprovedRammingController.ImprovedRammingController - **DECLARES_PROPERTY** -> ImprovedRammingController.ImprovedRammingController.vehicleMechanicKey (Runtime property descriptor)
- ImprovedRammingController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ImprovedRammingController.VehicleMechanicKey - **DECLARES_PROPERTY** -> ImprovedRammingController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ImprovedRammingController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- ImprovedRammingController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)