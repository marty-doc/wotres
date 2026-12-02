# RechargeableNitroController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/RechargeableNitroController
- **Objects:** 74
- **Updated:** 2026-12-02 10:57:02

## Objects

### RechargeableNitroController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/RechargeableNitroController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "RECHARGEABLE_NITRO_STATE", 
    "RechargeableNitroController", 
    "RechargeableNitroParams", 
    "RechargeableNitroState", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.IMechanicCommandsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### RechargeableNitroController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### RechargeableNitroController.IMechanicComponent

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

### RechargeableNitroController.IMechanicState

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

### RechargeableNitroController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.IMechanicStatesComponent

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

### RechargeableNitroController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### RechargeableNitroController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### RechargeableNitroController.RECHARGEABLE_NITRO_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "ACTIVE_STATES", 
    "DEPLETING", 
    "DEPLOYING", 
    "DISABLED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "PRIMED", 
    "READY", 
    "READY_STATES", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RECHARGEABLE_NITRO_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RECHARGEABLE_NITRO_STATE"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "alternateOnState", 
    "commandsEvents", 
    "getMechanicState", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "tryActivate", 
    "tryDeactivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### RechargeableNitroController.RechargeableNitroController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### RechargeableNitroController.RechargeableNitroController.alternateOnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### RechargeableNitroController.RechargeableNitroController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### RechargeableNitroController.RechargeableNitroController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController.tryDeactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### RechargeableNitroController.RechargeableNitroParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_RechargeableNitroParams__applyMulModifier", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "addMaxSpeedForwardBonus", 
    "addRotationSpeedBonus", 
    "cooldown", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "reloadTime", 
    "threshold"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modifierType, modifierName, bonusValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroParams"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### RechargeableNitroController.RechargeableNitroState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "RechargeableNitroController.RechargeableNitroState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### RechargeableNitroController.RechargeableNitroState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.RechargeableNitroState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.RechargeableNitroState"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.ReprInjector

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

### RechargeableNitroController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.VehicleDynamicComponent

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

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### RechargeableNitroController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

### RechargeableNitroController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### RechargeableNitroController.VehicleMechanicCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### RechargeableNitroController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "RechargeableNitroController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### RechargeableNitroController.VehicleMechanicKey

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

### RechargeableNitroController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RechargeableNitroController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### RechargeableNitroController.VehicleMechanicKeys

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

### RechargeableNitroController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### RechargeableNitroController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### RechargeableNitroController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### RechargeableNitroController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

## Relationships

- RechargeableNitroController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.RECHARGEABLE_NITRO_STATE - **DECLARES_METHOD** -> RechargeableNitroController.RECHARGEABLE_NITRO_STATE.toString (Runtime class dictionary)
- RechargeableNitroController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.ReprInjector - **DECLARES_METHOD** -> RechargeableNitroController.ReprInjector.simple (Runtime class dictionary)
- RechargeableNitroController.ReprInjector - **DECLARES_METHOD** -> RechargeableNitroController.ReprInjector.withParent (Runtime class dictionary)
- RechargeableNitroController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- RechargeableNitroController.VehicleMechanicCommand - **DECLARES_METHOD** -> RechargeableNitroController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroParams - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroParams._applyMechanicsAttrs (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroParams._RechargeableNitroParams__applyMulModifier (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroParams - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroParams._readMechanicsParams (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroState - **INHERITS** -> RechargeableNitroController.RechargeableNitroState (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroState - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroState.fromComponentStatus (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroState - **DECLARES_PROPERTY** -> RechargeableNitroController.RechargeableNitroState.timeLeft (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroState - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroState.isTransition (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroState - **DECLARES_PROPERTY** -> RechargeableNitroController.RechargeableNitroState.progress (Runtime property descriptor)
- RechargeableNitroController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- RechargeableNitroController.VehicleMechanicKey - **DECLARES_PROPERTY** -> RechargeableNitroController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- RechargeableNitroController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- RechargeableNitroController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- RechargeableNitroController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.IMechanicState - **DECLARES_METHOD** -> RechargeableNitroController.IMechanicState.isTransition (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> RechargeableNitroController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- RechargeableNitroController.VehicleDynamicComponent - **DECLARES_METHOD** -> RechargeableNitroController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- RechargeableNitroController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> RechargeableNitroController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController.alternateOnState (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_PROPERTY** -> RechargeableNitroController.RechargeableNitroController.statesEvents (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController.tryActivate (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController._onAppearanceReady (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController.getMechanicState (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController.tryDeactivate (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController._collectComponentParams (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController.onDestroy (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_PROPERTY** -> RechargeableNitroController.RechargeableNitroController.commandsEvents (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController._onComponentAppearanceUpdate (Runtime class dictionary)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_PROPERTY** -> RechargeableNitroController.RechargeableNitroController.vehicleMechanicKey (Runtime property descriptor)
- RechargeableNitroController.RechargeableNitroController - **DECLARES_METHOD** -> RechargeableNitroController.RechargeableNitroController.set_stateStatus (Runtime class dictionary)
- RechargeableNitroController - **IMPORTS** -> typing (Runtime module namespace reference)
- RechargeableNitroController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- RechargeableNitroController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> RechargeableNitroController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- RechargeableNitroController.IMechanicStatesComponent - **DECLARES_METHOD** -> RechargeableNitroController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- RechargeableNitroController - **IMPORTS** -> BigWorld (Runtime module namespace reference)