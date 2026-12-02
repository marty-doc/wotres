# ShellParamsSwitcherController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ShellParamsSwitcherController
- **Objects:** 83
- **Updated:** 2026-12-02 10:57:04

## Objects

### ShellParamsSwitcherController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ShellParamsSwitcherController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS", 
    "DEFAULT_SHELL_PARAMS_SWITCHER_STATE", 
    "IGunMechanicComponent", 
    "IMechanicCommandsComponent", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "ShellParamsSwitcherAmmoState", 
    "ShellParamsSwitcherComponentParams", 
    "ShellParamsSwitcherController", 
    "ShellParamsSwitcherMechanicState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createShellParamsSwitcherStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherComponentParams__shellSubtypes", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.DEFAULT_SHELL_PARAMS_SWITCHER_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherMechanicState__mask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__endTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__shellCD", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__lastActiveShotTimestamp", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__baseState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.IGunMechanicComponent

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.IMechanicCommandsComponent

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.IMechanicCommandsComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### ShellParamsSwitcherController.IMechanicStatesComponent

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.IMechanicStatesComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.IMechanicStatesComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### ShellParamsSwitcherController.ReprInjector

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ReprInjector"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ReprInjector"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherAmmoState"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromMechanicParams", 
    "shellSubtypes"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.shellSubtypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellParamsSwitcherController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onCurrentShellChanged", 
    "onDestroy", 
    "set_publicStatus", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController._ShellParamsSwitcherController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

### ShellParamsSwitcherController.ShellParamsSwitcherController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers

### ShellParamsSwitcherController.ShellParamsSwitcherController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.set_publicStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers

### ShellParamsSwitcherController.ShellParamsSwitcherController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "baseState", 
    "fromComponentStatus", 
    "isActive", 
    "isCritState", 
    "isNoAmmo", 
    "isTransition", 
    "lastActiveShotTimestamp", 
    "mechanicSubtype", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.baseState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, publicStatus, params, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isCritState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isNoAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.mechanicSubtype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.VehicleDynamicComponent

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

### ShellParamsSwitcherController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Vehicle Customization, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Equipment and Consumables, User Interface

### ShellParamsSwitcherController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleDynamicComponent"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Vehicles

### ShellParamsSwitcherController.VehicleMechanicCommand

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### ShellParamsSwitcherController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "ShellParamsSwitcherController.VehicleMechanicCommand"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### ShellParamsSwitcherController.VehicleMechanicKey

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### ShellParamsSwitcherController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ShellParamsSwitcherController.VehicleMechanicKey"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### ShellParamsSwitcherController.VehicleMechanicKeys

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### ShellParamsSwitcherController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers

### ShellParamsSwitcherController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.createShellParamsSwitcherStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers

### ShellParamsSwitcherController.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Ballistics and Shells, Equipment and Consumables

### ShellParamsSwitcherController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Ballistics and Shells, Equipment and Consumables

## Relationships

- ShellParamsSwitcherController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.ReprInjector - **DECLARES_METHOD** -> ShellParamsSwitcherController.ReprInjector.simple (Runtime class dictionary)
- ShellParamsSwitcherController.ReprInjector - **DECLARES_METHOD** -> ShellParamsSwitcherController.ReprInjector.withParent (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleMechanicCommand - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **INHERITS** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.onCollectAmmoStates (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherController.statesEvents (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.tryActivate (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.set_status (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController._collectComponentParams (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController._ShellParamsSwitcherController__updateMechanicState (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherController.commandsEvents (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAppearanceUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.onCurrentShellChanged (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController._onAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.getMechanicState (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.onDestroy (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.set_publicStatus (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController.getComponentParams (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherController.vehicleMechanicKey (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherController - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherController._onComponentAvatarUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherComponentParams - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherComponentParams - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleMechanicKey - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ShellParamsSwitcherController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState (Instance found in module global namespace)
- ShellParamsSwitcherController.ShellParamsSwitcherAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherAmmoState - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherAmmoState.getAmmoMode (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ShellParamsSwitcherController.VehicleDynamicComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ShellParamsSwitcherController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- ShellParamsSwitcherController.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- ShellParamsSwitcherController.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState (Runtime class __bases__)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.fromComponentStatus (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isTransition (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- ShellParamsSwitcherController.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.ShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- ShellParamsSwitcherController - **IMPORTS** -> typing (Runtime module namespace reference)
- ShellParamsSwitcherController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ShellParamsSwitcherController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> ShellParamsSwitcherController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ShellParamsSwitcherController.IMechanicStatesComponent - **DECLARES_METHOD** -> ShellParamsSwitcherController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ShellParamsSwitcherController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams (Instance found in module global namespace)