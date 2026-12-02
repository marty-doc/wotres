# TemperatureGunController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TemperatureGunController
- **Objects:** 65
- **Updated:** 2026-12-02 10:57:07

## Objects

### TemperatureGunController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TemperatureGunController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_TEMPERATURE_COMPONENT_PARAMS", 
    "DEFAULT_TEMPERATURE_MECHANIC_STATE", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "TemperatureGunAmmoState", 
    "TemperatureGunComponentParams", 
    "TemperatureGunController", 
    "TemperatureGunMechanicState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createTemperatureStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.DEFAULT_TEMPERATURE_COMPONENT_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_TemperatureGunComponentParams__coolingDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__maxTemperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__coolingPerSec", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.DEFAULT_TEMPERATURE_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_isStaticTemperature", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_temperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_updateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_directionFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_coolingSpeed", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_thermalStateID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.IGunMechanicComponent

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

### TemperatureGunController.IMechanicStatesComponent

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

### TemperatureGunController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### TemperatureGunController.ReprInjector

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

### TemperatureGunController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "mechanicState"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunAmmoState.mechanicState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunAmmoState"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "coolingDelay", 
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.TemperatureGunComponentParams.coolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### TemperatureGunController.TemperatureGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.TemperatureGunController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_TemperatureGunController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_stateStatus", 
    "statesEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunController._TemperatureGunController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.TemperatureGunController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### TemperatureGunController.TemperatureGunController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### TemperatureGunController.TemperatureGunController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

### TemperatureGunController.TemperatureGunController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.TemperatureGunController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### TemperatureGunController.TemperatureGunController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TemperatureGunController.TemperatureGunController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.TemperatureGunController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TemperatureGunController.TemperatureGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "getCoolingTime"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic"
  ]
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.TemperatureGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TemperatureGunController.TemperatureGunMechanicState.getCoolingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetTemperature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.TemperatureGunMechanicState"
}

**Additional Topics:** Equipment and Consumables

### TemperatureGunController.VehicleDynamicComponent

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

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### TemperatureGunController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

### TemperatureGunController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TemperatureGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TemperatureGunController.VehicleMechanicKey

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

### TemperatureGunController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TemperatureGunController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TemperatureGunController.VehicleMechanicKeys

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

### TemperatureGunController.createTemperatureStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TemperatureGunController.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### TemperatureGunController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

## Relationships

- TemperatureGunController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TemperatureGunController.TemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams (Runtime class __bases__)
- TemperatureGunController.TemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- TemperatureGunController.TemperatureGunComponentParams - **DECLARES_PROPERTY** -> TemperatureGunController.TemperatureGunComponentParams.coolingDelay (Runtime property descriptor)
- TemperatureGunController.TemperatureGunComponentParams - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunComponentParams.fromMechanicParams (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> TemperatureGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- TemperatureGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TemperatureGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- TemperatureGunController.TemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState (Runtime class __bases__)
- TemperatureGunController.TemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- TemperatureGunController.TemperatureGunMechanicState - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunMechanicState.fromComponentStatus (Runtime class dictionary)
- TemperatureGunController.TemperatureGunMechanicState - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunMechanicState.getCoolingTime (Runtime class dictionary)
- TemperatureGunController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TemperatureGunController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> TemperatureGunController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- TemperatureGunController.IMechanicStatesComponent - **DECLARES_METHOD** -> TemperatureGunController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- TemperatureGunController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams (Instance found in module global namespace)
- TemperatureGunController.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- TemperatureGunController.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- TemperatureGunController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TemperatureGunController.ReprInjector - **DECLARES_METHOD** -> TemperatureGunController.ReprInjector.simple (Runtime class dictionary)
- TemperatureGunController.ReprInjector - **DECLARES_METHOD** -> TemperatureGunController.ReprInjector.withParent (Runtime class dictionary)
- TemperatureGunController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState (Instance found in module global namespace)
- TemperatureGunController - **IMPORTS** -> typing (Runtime module namespace reference)
- TemperatureGunController.TemperatureGunController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- TemperatureGunController.TemperatureGunController - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- TemperatureGunController.TemperatureGunController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController.onCollectAmmoStates (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_PROPERTY** -> TemperatureGunController.TemperatureGunController.statesEvents (Runtime property descriptor)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController.getMechanicState (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController._onAppearanceReady (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController._collectComponentParams (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController.onDestroy (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController._onComponentAvatarUpdate (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController.getComponentParams (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_PROPERTY** -> TemperatureGunController.TemperatureGunController.vehicleMechanicKey (Runtime property descriptor)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController._TemperatureGunController__updateMechanicState (Runtime class dictionary)
- TemperatureGunController.TemperatureGunController - **DECLARES_METHOD** -> TemperatureGunController.TemperatureGunController.set_stateStatus (Runtime class dictionary)
- TemperatureGunController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- TemperatureGunController.VehicleMechanicKey - **DECLARES_PROPERTY** -> TemperatureGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- TemperatureGunController.TemperatureGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- TemperatureGunController.TemperatureGunAmmoState - **DECLARES_PROPERTY** -> TemperatureGunController.TemperatureGunAmmoState.mechanicState (Runtime property descriptor)