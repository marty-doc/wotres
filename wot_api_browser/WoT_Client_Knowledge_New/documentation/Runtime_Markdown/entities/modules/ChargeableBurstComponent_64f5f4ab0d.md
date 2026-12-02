# ChargeableBurstComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ChargeableBurstComponent
- **Objects:** 75
- **Updated:** 2026-12-02 10:56:45

## Objects

### ChargeableBurstComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ChargeableBurstComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ChargeableBurstAmmoState", 
    "ChargeableBurstComponent", 
    "ChargeableBurstModeState", 
    "DefaultComponentAmmoState", 
    "IGunMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "burstCount", 
    "isBurstActive", 
    "shots"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstAmmoState.burstCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstAmmoState.isBurstActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstAmmoState.shots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_charges", 
    "set_isBurstActive", 
    "set_shots", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.set_charges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.set_isBurstActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.set_shots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeableBurstComponent.ChargeableBurstComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.ChargeableBurstComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.ChargeableBurstModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "ChargeableBurstComponent.ChargeableBurstModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### ChargeableBurstComponent.ChargeableBurstModeState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ChargeableBurstModeState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### ChargeableBurstComponent.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.IGunMechanicComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.IMechanicState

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

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.IMechanicStatesComponent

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

### ChargeableBurstComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeableBurstComponent.IMechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeableBurstComponent.ReprInjector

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

### ChargeableBurstComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeableBurstComponent.VehicleDynamicComponent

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

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### ChargeableBurstComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeableBurstComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleMechanicKey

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeableBurstComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeableBurstComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeableBurstComponent.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### ChargeableBurstComponent.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### ChargeableBurstComponent.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- ChargeableBurstComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> ChargeableBurstComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ChargeableBurstComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ChargeableBurstComponent.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicState - **DECLARES_METHOD** -> ChargeableBurstComponent.IMechanicState.isTransition (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstAmmoState - **DECLARES_PROPERTY** -> ChargeableBurstComponent.ChargeableBurstAmmoState.isBurstActive (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstAmmoState - **DECLARES_PROPERTY** -> ChargeableBurstComponent.ChargeableBurstAmmoState.shots (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstAmmoState - **DECLARES_PROPERTY** -> ChargeableBurstComponent.ChargeableBurstAmmoState.burstCount (Runtime property descriptor)
- ChargeableBurstComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.onCollectAmmoStates (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_PROPERTY** -> ChargeableBurstComponent.ChargeableBurstComponent.statesEvents (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.getMechanicState (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.getComponentParams (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.set_shots (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent._collectComponentParams (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.onDestroy (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent._onAppearanceReady (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.set_isBurstActive (Runtime class dictionary)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_PROPERTY** -> ChargeableBurstComponent.ChargeableBurstComponent.vehicleMechanicKey (Runtime property descriptor)
- ChargeableBurstComponent.ChargeableBurstComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstComponent.set_charges (Runtime class dictionary)
- ChargeableBurstComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.ReprInjector - **DECLARES_METHOD** -> ChargeableBurstComponent.ReprInjector.simple (Runtime class dictionary)
- ChargeableBurstComponent.ReprInjector - **DECLARES_METHOD** -> ChargeableBurstComponent.ReprInjector.withParent (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- ChargeableBurstComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeableBurstComponent.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- ChargeableBurstComponent.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ChargeableBurstComponent.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstModeState - **INHERITS** -> ChargeableBurstComponent.ChargeableBurstModeState (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstModeState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- ChargeableBurstComponent.ChargeableBurstModeState - **DECLARES_METHOD** -> ChargeableBurstComponent.ChargeableBurstModeState.isTransition (Runtime class dictionary)
- ChargeableBurstComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- ChargeableBurstComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ChargeableBurstComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> ChargeableBurstComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ChargeableBurstComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> ChargeableBurstComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ChargeableBurstComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> ChargeableBurstComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ChargeableBurstComponent.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- ChargeableBurstComponent.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)