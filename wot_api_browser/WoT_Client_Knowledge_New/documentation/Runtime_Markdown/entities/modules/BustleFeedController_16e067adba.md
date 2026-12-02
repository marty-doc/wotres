# BustleFeedController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/BustleFeedController
- **Objects:** 100
- **Updated:** 2026-12-02 10:56:45

## Objects

### BustleFeedController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/BustleFeedController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BUSTLE_FEED_STATE", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedController", 
    "BustleFeedState", 
    "DEFAULT_BUSTLE_FEED_PARAMS", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicStatesComponent", 
    "PlayerVehicleInputPredicate", 
    "ReprInjector", 
    "ShotParams", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createBustleFeedStatesEvents", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicSingleInput", 
    "division", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "ifAppearanceReady", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### BustleFeedController.BUSTLE_FEED_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BUSTLE_FEED_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BUSTLE_FEED_STATE"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isLocked=False, isDisabled=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### BustleFeedController.BustleFeedAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### BustleFeedController.BustleFeedAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### BustleFeedController.BustleFeedAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### BustleFeedController.BustleFeedComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedComponentParams.activationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedComponentParams.modifiedShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedComponentParams.shotReloadFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BustleFeedController__updateVehicleGunReloadTime", 
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "getVariableStorageGO", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
    "setVariableStorageGO", 
    "set_reloadStatus", 
    "set_status", 
    "startBustleReload", 
    "statesEvents", 
    "tryActivate", 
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

### BustleFeedController.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

### BustleFeedController.BustleFeedController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### BustleFeedController.BustleFeedController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedController._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BustleFeedController.BustleFeedController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.BustleFeedController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.getVariableStorageGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### BustleFeedController.BustleFeedController.onObserverVehicleDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### BustleFeedController.BustleFeedController.setVariableStorageGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.set_reloadStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.startBustleReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BustleFeedController.BustleFeedController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### BustleFeedController.BustleFeedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedState.isSwitchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.BustleFeedState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.DEFAULT_BUSTLE_FEED_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_BustleFeedComponentParams__activationTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BustleFeedComponentParams__shotReloadFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_BustleFeedComponentParams__modifiedShells", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.IMechanicCommandsComponent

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

### BustleFeedController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### BustleFeedController.IMechanicComponent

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

### BustleFeedController.IMechanicStatesComponent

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

### BustleFeedController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### BustleFeedController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### BustleFeedController.PlayerVehicleInputPredicate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_hasBattleStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### BustleFeedController.PlayerVehicleInputPredicate._hasBattleStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.PlayerVehicleInputPredicate"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Vehicles

### BustleFeedController.ReprInjector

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

### BustleFeedController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.ShotParams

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

### BustleFeedController.VehicleDynamicComponent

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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### BustleFeedController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### BustleFeedController.VehicleMechanicCommand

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

### BustleFeedController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "BustleFeedController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### BustleFeedController.VehicleMechanicKey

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

### BustleFeedController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### BustleFeedController.VehicleMechanicKeys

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

### BustleFeedController.createBustleFeedStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BustleFeedController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BustleFeedController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### BustleFeedController.createMechanicSingleInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, profileName, actionName, inputCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### BustleFeedController.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### BustleFeedController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

### BustleFeedController.ifAppearanceReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### BustleFeedController.ifObservedVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### BustleFeedController.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- BustleFeedController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.PlayerVehicleInputPredicate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.PlayerVehicleInputPredicate - **DECLARES_METHOD** -> BustleFeedController.PlayerVehicleInputPredicate._hasBattleStarted (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- BustleFeedController.BustleFeedAmmoState - **DECLARES_METHOD** -> BustleFeedController.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState - **DECLARES_METHOD** -> BustleFeedController.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState - **DECLARES_METHOD** -> BustleFeedController.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState - **DECLARES_METHOD** -> BustleFeedController.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- BustleFeedController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.ReprInjector - **DECLARES_METHOD** -> BustleFeedController.ReprInjector.simple (Runtime class dictionary)
- BustleFeedController.ReprInjector - **DECLARES_METHOD** -> BustleFeedController.ReprInjector.withParent (Runtime class dictionary)
- BustleFeedController.BustleFeedComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.BustleFeedComponentParams - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams - **DECLARES_METHOD** -> BustleFeedController.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- BustleFeedController.BustleFeedComponentParams - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- BustleFeedController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- BustleFeedController.VehicleMechanicKey - **DECLARES_PROPERTY** -> BustleFeedController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- BustleFeedController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- BustleFeedController.VehicleMechanicCommand - **DECLARES_METHOD** -> BustleFeedController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- BustleFeedController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- BustleFeedController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> BustleFeedController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent - **DECLARES_METHOD** -> BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- BustleFeedController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> BustleFeedController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- BustleFeedController - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams (Instance found in module global namespace)
- BustleFeedController - **IMPORTS** -> weakref (Runtime module namespace reference)
- BustleFeedController.BustleFeedState - **INHERITS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- BustleFeedController.BustleFeedState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- BustleFeedController.BustleFeedState - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedState.timeLeft (Runtime property descriptor)
- BustleFeedController.BustleFeedState - **DECLARES_METHOD** -> BustleFeedController.BustleFeedState.isTransition (Runtime class dictionary)
- BustleFeedController.BustleFeedState - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedState.progress (Runtime property descriptor)
- BustleFeedController.BustleFeedState - **DECLARES_METHOD** -> BustleFeedController.BustleFeedState.isSwitchState (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.onCollectAmmoStates (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedController.statesEvents (Runtime property descriptor)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.getVariableStorageGO (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.tryActivate (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.set_status (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController._collectComponentParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.startBustleReload (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedController.commandsEvents (Runtime property descriptor)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController._onComponentAppearanceUpdate (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.set_reloadStatus (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.onObserverVehicleDataUpdated (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.onCollectShotParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController._onAvatarReady (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController._onAppearanceReady (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.getMechanicState (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.onDestroy (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.getComponentParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController.setVariableStorageGO (Runtime class dictionary)
- BustleFeedController.BustleFeedController - **DECLARES_PROPERTY** -> BustleFeedController.BustleFeedController.vehicleMechanicKey (Runtime property descriptor)
- BustleFeedController.BustleFeedController - **DECLARES_METHOD** -> BustleFeedController.BustleFeedController._onComponentAvatarUpdate (Runtime class dictionary)
- BustleFeedController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- BustleFeedController - **IMPORTS** -> typing (Runtime module namespace reference)
- BustleFeedController.ShotParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BustleFeedController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> BustleFeedController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- BustleFeedController.IMechanicStatesComponent - **DECLARES_METHOD** -> BustleFeedController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_STATE - **DECLARES_METHOD** -> BustleFeedController.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)