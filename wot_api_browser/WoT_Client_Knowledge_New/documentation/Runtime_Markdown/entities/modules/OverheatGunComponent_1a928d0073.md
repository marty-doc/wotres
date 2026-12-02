# OverheatGunComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/OverheatGunComponent
- **Objects:** 72
- **Updated:** 2026-12-02 10:57:01

## Objects

### OverheatGunComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/OverheatGunComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_OVERHEAT_COMPONENT_PARAMS", 
    "DEFAULT_OVERHEAT_MECHANIC_STATE", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "OverheatGunAmmoState", 
    "OverheatGunComponent", 
    "OverheatGunComponentParams", 
    "OverheatGunMechanicState", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.DEFAULT_OVERHEAT_COMPONENT_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OverheatGunComponentParams__overheatOffPercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatOffThreshold", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatWarnPercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.DEFAULT_OVERHEAT_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_OverheatGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
    }, 
    {
      "name": "_OverheatGunMechanicState__overheatState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.IGunMechanicComponent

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

### OverheatGunComponent.IMechanicStatesComponent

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

### OverheatGunComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### OverheatGunComponent.OverheatGunAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OverheatGunAmmoState__sessionProvider", 
    "canShootValidation", 
    "getSpecialReloadMessage"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### OverheatGunComponent.OverheatGunAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_OverheatGunComponent__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_state", 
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

### OverheatGunComponent.OverheatGunComponent._OverheatGunComponent__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent.set_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### OverheatGunComponent.OverheatGunComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.OverheatGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponentParams.overheatOffPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponentParams.overheatOffThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunComponentParams.overheatWarnPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "isTransition", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overheatState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunMechanicState.isOverheated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunMechanicState.overheatState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.OverheatGunMechanicState.overheatTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, temperatureGunState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.OverheatGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.ReprInjector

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

### OverheatGunComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.VehicleDynamicComponent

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

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### OverheatGunComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "OverheatGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleMechanicKey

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

### OverheatGunComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OverheatGunComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### OverheatGunComponent.VehicleMechanicKeys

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

### OverheatGunComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### OverheatGunComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### OverheatGunComponent.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### OverheatGunComponent.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

## Relationships

- OverheatGunComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> OverheatGunComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- OverheatGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> OverheatGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- OverheatGunComponent.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- OverheatGunComponent.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- OverheatGunComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatGunComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> OverheatGunComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- OverheatGunComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> OverheatGunComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponent - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent.onCollectAmmoStates (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunComponent.statesEvents (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent.set_state (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent.getMechanicState (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent.getComponentParams (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent._collectComponentParams (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent.onDestroy (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent._onComponentAvatarUpdate (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent._onAppearanceReady (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunComponent.vehicleMechanicKey (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponent - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponent._OverheatGunComponent__updateMechanicState (Runtime class dictionary)
- OverheatGunComponent.OverheatGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState (Runtime class __bases__)
- OverheatGunComponent.OverheatGunMechanicState - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- OverheatGunComponent.OverheatGunMechanicState - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- OverheatGunComponent.OverheatGunMechanicState - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunMechanicState.isOverheated (Runtime property descriptor)
- OverheatGunComponent.OverheatGunMechanicState - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunMechanicState.overheatState (Runtime property descriptor)
- OverheatGunComponent.OverheatGunMechanicState - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunMechanicState.isTransition (Runtime class dictionary)
- OverheatGunComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- OverheatGunComponent.ReprInjector - **DECLARES_METHOD** -> OverheatGunComponent.ReprInjector.simple (Runtime class dictionary)
- OverheatGunComponent.ReprInjector - **DECLARES_METHOD** -> OverheatGunComponent.ReprInjector.withParent (Runtime class dictionary)
- OverheatGunComponent - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams (Instance found in module global namespace)
- OverheatGunComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- OverheatGunComponent.OverheatGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams (Runtime class __bases__)
- OverheatGunComponent.OverheatGunComponentParams - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponentParams - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponentParams - **DECLARES_PROPERTY** -> OverheatGunComponent.OverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- OverheatGunComponent.OverheatGunComponentParams - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- OverheatGunComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- OverheatGunComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> OverheatGunComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- OverheatGunComponent - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState (Instance found in module global namespace)
- OverheatGunComponent.OverheatGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- OverheatGunComponent.OverheatGunAmmoState - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunAmmoState.canShootValidation (Runtime class dictionary)
- OverheatGunComponent.OverheatGunAmmoState - **DECLARES_METHOD** -> OverheatGunComponent.OverheatGunAmmoState.getSpecialReloadMessage (Runtime class dictionary)