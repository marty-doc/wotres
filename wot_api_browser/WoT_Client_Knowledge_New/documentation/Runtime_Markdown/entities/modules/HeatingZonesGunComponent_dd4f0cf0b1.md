# HeatingZonesGunComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/HeatingZonesGunComponent
- **Objects:** 64
- **Updated:** 2026-12-02 10:56:54

## Objects

### HeatingZonesGunComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/HeatingZonesGunComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_HEATING_ZONES_COMPONENT_PARAMS", 
    "DEFAULT_HEATING_ZONES_MECHANIC_STATE", 
    "HeatingZonesGunComponent", 
    "HeatingZonesGunComponentParams", 
    "HeatingZonesGunMechanicState", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.DEFAULT_HEATING_ZONES_COMPONENT_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunComponentParams__mediumZonePercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_HeatingZonesGunComponentParams__lowZonePercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.DEFAULT_HEATING_ZONES_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunMechanicState__heatingZoneState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_HeatingZonesGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HeatingZonesGunComponent__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "getComponentParams", 
    "getMechanicState", 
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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent._HeatingZonesGunComponent__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent.set_state

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.HeatingZonesGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromMechanicParams", 
    "lowZonePercent", 
    "mediumZonePercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponentParams.lowZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunComponentParams.mediumZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromComponentStatus", 
    "heatingZoneState", 
    "isComfortZone", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, heatingZoneState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.heatingZoneState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.isComfortZone

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.HeatingZonesGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.IGunMechanicComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.IMechanicStatesComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Maps and Environment

### HeatingZonesGunComponent.ReprInjector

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "HeatingZonesGunComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleMechanicKey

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "HeatingZonesGunComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment, Vehicles

### HeatingZonesGunComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### HeatingZonesGunComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Maps and Environment

### HeatingZonesGunComponent.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- HeatingZonesGunComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- HeatingZonesGunComponent - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState (Instance found in module global namespace)
- HeatingZonesGunComponent - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams (Instance found in module global namespace)
- HeatingZonesGunComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeatingZonesGunComponent.ReprInjector - **DECLARES_METHOD** -> HeatingZonesGunComponent.ReprInjector.simple (Runtime class dictionary)
- HeatingZonesGunComponent.ReprInjector - **DECLARES_METHOD** -> HeatingZonesGunComponent.ReprInjector.withParent (Runtime class dictionary)
- HeatingZonesGunComponent.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- HeatingZonesGunComponent.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.HeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunMechanicState.isTransition (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.HeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.HeatingZonesGunComponent.statesEvents (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent.set_state (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent.getMechanicState (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent._HeatingZonesGunComponent__updateMechanicState (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent._onAppearanceReady (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent._collectComponentParams (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent.onDestroy (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent.getComponentParams (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- HeatingZonesGunComponent.HeatingZonesGunComponent - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.HeatingZonesGunComponent.vehicleMechanicKey (Runtime property descriptor)
- HeatingZonesGunComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams (Runtime class __bases__)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.HeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.HeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- HeatingZonesGunComponent.HeatingZonesGunComponentParams - **DECLARES_METHOD** -> HeatingZonesGunComponent.HeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- HeatingZonesGunComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- HeatingZonesGunComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- HeatingZonesGunComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- HeatingZonesGunComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> HeatingZonesGunComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- HeatingZonesGunComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> HeatingZonesGunComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)