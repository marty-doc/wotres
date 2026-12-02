# LowChargeShotController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LowChargeShotController
- **Objects:** 81
- **Updated:** 2026-12-02 10:56:59

## Objects

### LowChargeShotController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/LowChargeShotController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_MECHANIC_STATE", 
    "IGunMechanicComponent", 
    "IMechanicStatesComponent", 
    "LowChargeShotAmmoState", 
    "LowChargeShotController", 
    "LowChargeShotMechanicState", 
    "LowChargeShotReloadingState", 
    "LowChargeShotUILogging", 
    "ReprInjector", 
    "ShotParams", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "almostEqual", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "eventHandler", 
    "getShotPredictionWindow", 
    "getVehicleDescrMechanicParams", 
    "ifObservedVehicle", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.DEFAULT_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.IGunMechanicComponent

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

### LowChargeShotController.IMechanicStatesComponent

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

### LowChargeShotController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### LowChargeShotController.LowChargeShotAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "canShootValidation", 
    "getAmmoMode", 
    "getShootPossibility"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### LowChargeShotController.LowChargeShotAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### LowChargeShotController.LowChargeShotAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_LowChargeShotController__updateMechanicState", 
    "_LowChargeShotController__updateVehicleGunReloadTime", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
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

### LowChargeShotController.LowChargeShotController._LowChargeShotController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController._LowChargeShotController__updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### LowChargeShotController.LowChargeShotController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotController.LowChargeShotController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### LowChargeShotController.LowChargeShotController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### LowChargeShotController.LowChargeShotController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

### LowChargeShotController.LowChargeShotController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotController.LowChargeShotController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### LowChargeShotController.LowChargeShotController.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### LowChargeShotController.LowChargeShotController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### LowChargeShotController.LowChargeShotController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.LowChargeShotController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### LowChargeShotController.LowChargeShotMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "calculateTimeLeft", 
    "duration", 
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotMechanicState.calculateTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotMechanicState.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotController.LowChargeShotMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotReloadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.LowChargeShotUILogging

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LowChargeShotUILogging__onShotBlocked", 
    "_LowChargeShotUILogging__sessionProvider", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribe"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### LowChargeShotController.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### LowChargeShotController.LowChargeShotUILogging.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### LowChargeShotController.LowChargeShotUILogging.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### LowChargeShotController.LowChargeShotUILogging.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### LowChargeShotController.LowChargeShotUILogging.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.LowChargeShotUILogging"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### LowChargeShotController.ReprInjector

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

### LowChargeShotController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.ShotParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "gunIndexDelayed", 
    "predictShooting", 
    "shellKindIdx", 
    "sourceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.VehicleDynamicComponent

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

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### LowChargeShotController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

### LowChargeShotController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LowChargeShotController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LowChargeShotController.VehicleMechanicKey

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

### LowChargeShotController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LowChargeShotController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### LowChargeShotController.VehicleMechanicKeys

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

### LowChargeShotController.almostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### LowChargeShotController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### LowChargeShotController.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### LowChargeShotController.getShotPredictionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roundTripTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### LowChargeShotController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

### LowChargeShotController.ifObservedVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- LowChargeShotController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotController.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- LowChargeShotController.VehicleMechanicKey - **DECLARES_PROPERTY** -> LowChargeShotController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- LowChargeShotController.LowChargeShotAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- LowChargeShotController.LowChargeShotAmmoState - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- LowChargeShotController.LowChargeShotAmmoState - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotAmmoState.getShootPossibility (Runtime class dictionary)
- LowChargeShotController.LowChargeShotAmmoState - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotAmmoState.getAmmoMode (Runtime class dictionary)
- LowChargeShotController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotController.ReprInjector - **DECLARES_METHOD** -> LowChargeShotController.ReprInjector.simple (Runtime class dictionary)
- LowChargeShotController.ReprInjector - **DECLARES_METHOD** -> LowChargeShotController.ReprInjector.withParent (Runtime class dictionary)
- LowChargeShotController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Instance found in module global namespace)
- LowChargeShotController.LowChargeShotController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- LowChargeShotController.LowChargeShotController - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- LowChargeShotController.LowChargeShotController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.onCollectAmmoStates (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_PROPERTY** -> LowChargeShotController.LowChargeShotController.statesEvents (Runtime property descriptor)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._collectComponentParams (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._onComponentAvatarUpdate (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._LowChargeShotController__updateMechanicState (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.onObserverVehicleDataUpdated (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.onCollectShotParams (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._onAvatarReady (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._onAppearanceReady (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.getMechanicState (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.onDestroy (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.getComponentParams (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController._LowChargeShotController__updateVehicleGunReloadTime (Runtime class dictionary)
- LowChargeShotController.LowChargeShotController - **DECLARES_PROPERTY** -> LowChargeShotController.LowChargeShotController.vehicleMechanicKey (Runtime property descriptor)
- LowChargeShotController.LowChargeShotController - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotController.set_stateStatus (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Runtime class __bases__)
- LowChargeShotController.LowChargeShotMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- LowChargeShotController.LowChargeShotMechanicState - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotMechanicState.fromComponentStatus (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotMechanicState.calculateTimeLeft (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotMechanicState.isTransition (Runtime class dictionary)
- LowChargeShotController.LowChargeShotMechanicState - **DECLARES_PROPERTY** -> LowChargeShotController.LowChargeShotMechanicState.duration (Runtime property descriptor)
- LowChargeShotController.LowChargeShotUILogging - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- LowChargeShotController.LowChargeShotUILogging - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- LowChargeShotController.LowChargeShotUILogging - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotUILogging.onEventsContainerDestroy (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotUILogging.subscribe (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotUILogging.onStateTransition (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked (Runtime class dictionary)
- LowChargeShotController.LowChargeShotUILogging - **DECLARES_METHOD** -> LowChargeShotController.LowChargeShotUILogging.onStatePrepared (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> LowChargeShotController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- LowChargeShotController.VehicleDynamicComponent - **DECLARES_METHOD** -> LowChargeShotController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- LowChargeShotController.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- LowChargeShotController.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- LowChargeShotController - **IMPORTS** -> typing (Runtime module namespace reference)
- LowChargeShotController.ShotParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- LowChargeShotController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> LowChargeShotController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- LowChargeShotController.IMechanicStatesComponent - **DECLARES_METHOD** -> LowChargeShotController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- LowChargeShotController - **IMPORTS** -> BigWorld (Runtime module namespace reference)