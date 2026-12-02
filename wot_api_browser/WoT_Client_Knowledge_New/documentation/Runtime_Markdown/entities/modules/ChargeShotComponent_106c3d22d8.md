# ChargeShotComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ChargeShotComponent
- **Objects:** 90
- **Updated:** 2026-12-02 10:56:45

## Objects

### ChargeShotComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ChargeShotComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "ChargeShotAmmoState", 
    "ChargeShotComponent", 
    "ChargeShotState", 
    "DefaultComponentAmmoState", 
    "FLAGS", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "ShotParams", 
    "VEHICLE_SETTING", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "eventHandler", 
    "getShotPredictionWindow", 
    "getVehicleDescrMechanicParams", 
    "ifPlayerVehicle", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.CANT_SHOOT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.ChargeShotAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### ChargeShotComponent.ChargeShotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "_ChargeShotComponent__getCurrentState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onDiscreteShotDone", 
    "set_privateState", 
    "set_publicState", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent._ChargeShotComponent__getCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeShotComponent.ChargeShotComponent.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.onDiscreteShotDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.set_privateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.set_publicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeShotComponent.ChargeShotComponent.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.ChargeShotComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.ChargeShotState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "baseTime", 
    "canStart", 
    "endTime", 
    "flags", 
    "hasCharging", 
    "hasShotBlock", 
    "isGunDestroyed", 
    "isTransition", 
    "level", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotState.progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ChargeShotState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ChargeShotState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.DefaultComponentAmmoState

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

### ChargeShotComponent.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### ChargeShotComponent.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### ChargeShotComponent.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### ChargeShotComponent.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CANT_START_MASK", 
    "CHARGING", 
    "GUN_DESTROYED", 
    "GUN_DIVING", 
    "LAST_SHELL_FIRED", 
    "LOG_AS_DISABLED", 
    "MUST_CANCEL_MASK", 
    "OVERTURN", 
    "PRIVATE_MASK", 
    "PUBLIC_MASK", 
    "RELOADING", 
    "RESPAWN_MASK", 
    "SHOT_BLOCK", 
    "UNDER_PRESSURE", 
    "UNDER_WATER", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.IMechanicCommandsComponent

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

### ChargeShotComponent.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeShotComponent.IMechanicComponent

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

### ChargeShotComponent.IMechanicState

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

### ChargeShotComponent.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.IMechanicStatesComponent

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

### ChargeShotComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeShotComponent.ReprInjector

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

### ChargeShotComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.ShotParams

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

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.VEHICLE_SETTING

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent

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

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### ChargeShotComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleMechanicCommand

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChargeShotComponent.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleMechanicKey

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

### ChargeShotComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ChargeShotComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### ChargeShotComponent.VehicleMechanicKeys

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

### ChargeShotComponent.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeShotComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### ChargeShotComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### ChargeShotComponent.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### ChargeShotComponent.getShotPredictionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roundTripTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### ChargeShotComponent.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### ChargeShotComponent.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- ChargeShotComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.ReprInjector - **DECLARES_METHOD** -> ChargeShotComponent.ReprInjector.simple (Runtime class dictionary)
- ChargeShotComponent.ReprInjector - **DECLARES_METHOD** -> ChargeShotComponent.ReprInjector.withParent (Runtime class dictionary)
- ChargeShotComponent.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- ChargeShotComponent.VehicleMechanicCommand - **DECLARES_METHOD** -> ChargeShotComponent.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- ChargeShotComponent.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.IMechanicState - **DECLARES_METHOD** -> ChargeShotComponent.IMechanicState.isTransition (Runtime class dictionary)
- ChargeShotComponent.FLAGS - **INHERITS** -> constants.BIN_FLAGS (Runtime class __bases__)
- ChargeShotComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ChargeShotComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> ChargeShotComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ChargeShotComponent.ChargeShotComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ChargeShotComponent.ChargeShotComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- ChargeShotComponent.ChargeShotComponent - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- ChargeShotComponent.ChargeShotComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.onCollectAmmoStates (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_PROPERTY** -> ChargeShotComponent.ChargeShotComponent.statesEvents (Runtime property descriptor)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.tryActivate (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent._collectComponentParams (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_PROPERTY** -> ChargeShotComponent.ChargeShotComponent.commandsEvents (Runtime property descriptor)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.onDiscreteShotDone (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.set_publicState (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.onCollectShotParams (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent._onAppearanceReady (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.getMechanicState (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.onDestroy (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.set_privateState (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent._ChargeShotComponent__getCurrentState (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotComponent.getComponentParams (Runtime class dictionary)
- ChargeShotComponent.ChargeShotComponent - **DECLARES_PROPERTY** -> ChargeShotComponent.ChargeShotComponent.vehicleMechanicKey (Runtime property descriptor)
- ChargeShotComponent.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- ChargeShotComponent.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ChargeShotComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ChargeShotComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ChargeShotComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- ChargeShotComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ChargeShotComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> ChargeShotComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ChargeShotComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ChargeShotComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ChargeShotComponent.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> ChargeShotComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- ChargeShotComponent.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- ChargeShotComponent.DefaultComponentAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- ChargeShotComponent.ChargeShotState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- ChargeShotComponent.ChargeShotState - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotState.timeLeft (Runtime class dictionary)
- ChargeShotComponent.ChargeShotState - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotState.isTransition (Runtime class dictionary)
- ChargeShotComponent.ChargeShotState - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotState.progress (Runtime class dictionary)
- ChargeShotComponent.ChargeShotAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- ChargeShotComponent.ChargeShotAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- ChargeShotComponent.ChargeShotAmmoState - **DECLARES_METHOD** -> ChargeShotComponent.ChargeShotAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- ChargeShotComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- ChargeShotComponent.ShotParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChargeShotComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> ChargeShotComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ChargeShotComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> ChargeShotComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ChargeShotComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)