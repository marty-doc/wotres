# SecondaryGunComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SecondaryGunComponent
- **Objects:** 43
- **Updated:** 2026-12-02 10:57:04

## Objects

### SecondaryGunComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SecondaryGunComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IGunComponent", 
    "ReprInjector", 
    "SecondaryGunComponent", 
    "VehicleDynamicComponent", 
    "absolute_import", 
    "createGunShootingEvents", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.IGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "shootingEvents"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.IGunComponent.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SecondaryGunComponent.IGunComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SecondaryGunComponent.ReprInjector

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

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "getGunInstallationIndex", 
    "onDestroy", 
    "onDiscreteShot", 
    "onMultiShot", 
    "shootingEvents"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent.getGunInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent.onMultiShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SecondaryGunComponent.SecondaryGunComponent.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SecondaryGunComponent.SecondaryGunComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SecondaryGunComponent.VehicleDynamicComponent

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

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### SecondaryGunComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SecondaryGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SecondaryGunComponent.createGunShootingEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- SecondaryGunComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> SecondaryGunComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- SecondaryGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SecondaryGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- SecondaryGunComponent.IGunComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- SecondaryGunComponent.IGunComponent - **DECLARES_PROPERTY** -> SecondaryGunComponent.IGunComponent.shootingEvents (Runtime property descriptor)
- SecondaryGunComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SecondaryGunComponent.ReprInjector - **DECLARES_METHOD** -> SecondaryGunComponent.ReprInjector.simple (Runtime class dictionary)
- SecondaryGunComponent.ReprInjector - **DECLARES_METHOD** -> SecondaryGunComponent.ReprInjector.withParent (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- SecondaryGunComponent.SecondaryGunComponent - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_METHOD** -> SecondaryGunComponent.SecondaryGunComponent._onAppearanceReady (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_METHOD** -> SecondaryGunComponent.SecondaryGunComponent._onAppearanceReset (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_METHOD** -> SecondaryGunComponent.SecondaryGunComponent.onDestroy (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_METHOD** -> SecondaryGunComponent.SecondaryGunComponent.onMultiShot (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_METHOD** -> SecondaryGunComponent.SecondaryGunComponent.getGunInstallationIndex (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_METHOD** -> SecondaryGunComponent.SecondaryGunComponent.onDiscreteShot (Runtime class dictionary)
- SecondaryGunComponent.SecondaryGunComponent - **DECLARES_PROPERTY** -> SecondaryGunComponent.SecondaryGunComponent.shootingEvents (Runtime property descriptor)
- SecondaryGunComponent - **IMPORTS** -> typing (Runtime module namespace reference)