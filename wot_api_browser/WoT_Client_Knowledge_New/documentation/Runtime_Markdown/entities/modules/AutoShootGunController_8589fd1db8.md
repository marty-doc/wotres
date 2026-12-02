# AutoShootGunController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AutoShootGunController
- **Objects:** 81
- **Updated:** 2026-12-02 10:56:36

## Objects

### AutoShootGunController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AutoShootGunController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AutoShootDispersionState", 
    "AutoShootGunComponentState", 
    "AutoShootGunController", 
    "AutoShootGunState", 
    "BigWorld", 
    "DEFAULT_GUN_AUTOSHOOT", 
    "IAutoShootDispersionState", 
    "IAutoShootGunComponent", 
    "IAutoShootGunComponentState", 
    "IMechanicComponentLogic", 
    "ReprInjector", 
    "UNKNOWN_GUN_INDEX", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createAutoShootingEvents", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.AutoShootDispersionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromDispersionStatus", 
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.AutoShootDispersionState.fromDispersionStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootDispersionState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.AutoShootDispersionState.getCurrentDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootDispersionState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.AutoShootGunComponentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromComponentStatus", 
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunComponentState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, defaultShotRate, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunComponentState.getDefaultShotRatePerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunComponentState.getGroupShotInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunComponentState.getShotRatePerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunComponentState.isContinuousShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunComponentState.isShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DEFAULT_COMPONENT_STATE", 
    "DEFAULT_DISPERSION_STATE", 
    "_AutoShootGunController__updateComponentState", 
    "_AutoShootGunController__updateDispersionState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentState", 
    "getDispersionState", 
    "onDestroy", 
    "onDiscreteShot", 
    "set_defaultShotRate", 
    "set_dispersionStatus", 
    "set_stateStatus", 
    "shootingEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.AutoShootGunController._AutoShootGunController__updateComponentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunController._AutoShootGunController__updateDispersionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.AutoShootGunController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### AutoShootGunController.AutoShootGunController._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### AutoShootGunController.AutoShootGunController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.AutoShootGunController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

### AutoShootGunController.AutoShootGunController.getComponentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.AutoShootGunController.getDispersionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.AutoShootGunController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### AutoShootGunController.AutoShootGunController.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.AutoShootGunController.set_defaultShotRate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.AutoShootGunController.set_dispersionStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.AutoShootGunController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.AutoShootGunController.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### AutoShootGunController.AutoShootGunController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.AutoShootGunController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AutoShootGunController.AutoShootGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONTINUOUS_SHOOTING", 
    "DELAY_SHOOT", 
    "DISCRETE_SHOOTING", 
    "NAMES", 
    "NONE", 
    "NOT_SHOOT", 
    "SHOOTING_STATES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.DEFAULT_GUN_AUTOSHOOT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "maxShotDispersion", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "groupSize", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "shotDispersionPerShot", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "aimingDelay", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "items.components.component_constants.AutoShoot"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.IAutoShootDispersionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCurrentDispersionFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.IAutoShootDispersionState.getCurrentDispersionFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootDispersionState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### AutoShootGunController.IAutoShootGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getComponentState", 
    "getDispersionState"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponent.getComponentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponent.getDispersionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponent"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getDefaultShotRatePerSecond", 
    "getGroupShotInterval", 
    "getShotRatePerSecond", 
    "isContinuousShooting", 
    "isShooting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponentState.getDefaultShotRatePerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponentState.getGroupShotInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponentState.getShotRatePerSecond

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponentState.isContinuousShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IAutoShootGunComponentState.isShooting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.IAutoShootGunComponentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IMechanicComponentLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IMechanicComponentLogic.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.IMechanicComponentLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AutoShootGunController.IMechanicComponentLogic.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.IMechanicComponentLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.ReprInjector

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

### AutoShootGunController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.UNKNOWN_GUN_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### AutoShootGunController.VehicleDynamicComponent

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

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### AutoShootGunController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

### AutoShootGunController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoShootGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AutoShootGunController.VehicleMechanicKey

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

### AutoShootGunController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoShootGunController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### AutoShootGunController.VehicleMechanicKeys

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

### AutoShootGunController.createAutoShootingEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- AutoShootGunController.IAutoShootGunComponentState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IAutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponentState.isShooting (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> AutoShootGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AutoShootGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoShootGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AutoShootGunController.IMechanicComponentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IMechanicComponentLogic - **DECLARES_PROPERTY** -> AutoShootGunController.IMechanicComponentLogic.isValid (Runtime property descriptor)
- AutoShootGunController.IMechanicComponentLogic - **DECLARES_PROPERTY** -> AutoShootGunController.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- AutoShootGunController.AutoShootGunController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AutoShootGunController.AutoShootGunController - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponent (Runtime class __bases__)
- AutoShootGunController.AutoShootGunController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._onAppearanceReset (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._collectComponentParams (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._onComponentAvatarUpdate (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.set_defaultShotRate (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_PROPERTY** -> AutoShootGunController.AutoShootGunController.shootingEvents (Runtime property descriptor)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.set_dispersionStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._onAvatarReady (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.getDispersionState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._AutoShootGunController__updateDispersionState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.onDestroy (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.getComponentState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._onAppearanceReady (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_PROPERTY** -> AutoShootGunController.AutoShootGunController.vehicleMechanicKey (Runtime property descriptor)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.set_stateStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController.onDiscreteShot (Runtime class dictionary)
- AutoShootGunController.AutoShootGunController - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunController._AutoShootGunController__updateComponentState (Runtime class dictionary)
- AutoShootGunController.AutoShootGunState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoShootGunController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IAutoShootDispersionState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoShootGunController.IAutoShootDispersionState - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- AutoShootGunController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoShootGunController.ReprInjector - **DECLARES_METHOD** -> AutoShootGunController.ReprInjector.simple (Runtime class dictionary)
- AutoShootGunController.ReprInjector - **DECLARES_METHOD** -> AutoShootGunController.ReprInjector.withParent (Runtime class dictionary)
- AutoShootGunController.AutoShootDispersionState - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootDispersionState (Runtime class __bases__)
- AutoShootGunController.AutoShootDispersionState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootDispersionState.fromDispersionStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootDispersionState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootDispersionState.getCurrentDispersionFactor (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponent - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- AutoShootGunController.IAutoShootGunComponent - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponent.getComponentState (Runtime class dictionary)
- AutoShootGunController.IAutoShootGunComponent - **DECLARES_METHOD** -> AutoShootGunController.IAutoShootGunComponent.getDispersionState (Runtime class dictionary)
- AutoShootGunController - **EXPOSES_RUNTIME_INSTANCE** -> items.components.component_constants.AutoShoot (Instance found in module global namespace)
- AutoShootGunController - **IMPORTS** -> typing (Runtime module namespace reference)
- AutoShootGunController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AutoShootGunController.VehicleMechanicKey - **DECLARES_PROPERTY** -> AutoShootGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AutoShootGunController.AutoShootGunComponentState - **INHERITS** -> vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootGunComponentState (Runtime class __bases__)
- AutoShootGunController.AutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunComponentState.isShooting (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunComponentState.isContinuousShooting (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunComponentState.getGroupShotInterval (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunComponentState.fromComponentStatus (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunComponentState.getDefaultShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController.AutoShootGunComponentState - **DECLARES_METHOD** -> AutoShootGunController.AutoShootGunComponentState.getShotRatePerSecond (Runtime class dictionary)
- AutoShootGunController - **IMPORTS** -> BigWorld (Runtime module namespace reference)