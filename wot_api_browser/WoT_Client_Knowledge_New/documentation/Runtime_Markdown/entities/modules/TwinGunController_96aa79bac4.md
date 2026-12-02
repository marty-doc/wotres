# TwinGunController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TwinGunController
- **Objects:** 81
- **Updated:** 2026-12-02 10:57:07

## Objects

### TwinGunController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TwinGunController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AppearanceState", 
    "DUPLET_GUN_INDEXES_TUPLE", 
    "DefaultComponentAmmoState", 
    "IMechanicComponentLogic", 
    "ITwinShootGunComponent", 
    "ReprInjector", 
    "ShotParams", 
    "TwinGunAmmoState", 
    "TwinGunController", 
    "VehicleDynamicComponent", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createTwinShootingEvents", 
    "eventHandler", 
    "ifAppearanceReady", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.AppearanceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### TwinGunController.AppearanceState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.AppearanceState"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Localization and Text

### TwinGunController.DefaultComponentAmmoState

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

### TwinGunController.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### TwinGunController.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### TwinGunController.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### TwinGunController.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.DefaultComponentAmmoState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.IMechanicComponentLogic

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

### TwinGunController.IMechanicComponentLogic.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.IMechanicComponentLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.IMechanicComponentLogic.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.IMechanicComponentLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.ITwinShootGunComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode"
  ], 
  "bases": [
    "vehicles.parts.guns.common.guns_interfaces.IGunComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.ITwinShootGunComponent.getActiveGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.ITwinShootGunComponent.getAfterShotDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### TwinGunController.ITwinShootGunComponent.getNextGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.ITwinShootGunComponent.isDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.ITwinShootGunComponent"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### TwinGunController.ReprInjector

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

### TwinGunController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.ShotParams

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

### TwinGunController.TwinGunAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getShotsAmount"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunAmmoState"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "_TwinGunController__updateActiveGunIndexes", 
    "_TwinGunController__updateNextGunIndexes", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onComponentAppearanceUpdate", 
    "getActiveGunIndexes", 
    "getAfterShotDelay", 
    "getComponentParams", 
    "getNextGunIndexes", 
    "isDoubleBarrelMode", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onDiscreteShot", 
    "onDoubleShot", 
    "set_activeGunIndexes", 
    "set_nextGunIndexes", 
    "shootingEvents", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController._TwinGunController__updateActiveGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController._TwinGunController__updateNextGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.TwinGunController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### TwinGunController.TwinGunController._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### TwinGunController.TwinGunController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### TwinGunController.TwinGunController.getActiveGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.getAfterShotDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### TwinGunController.TwinGunController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TwinGunController.TwinGunController.getNextGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.isDoubleBarrelMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### TwinGunController.TwinGunController.onCollectAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.onCollectShotParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### TwinGunController.TwinGunController.onDiscreteShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.onDoubleShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.set_activeGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.set_nextGunIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables

### TwinGunController.TwinGunController.shootingEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TwinGunController.TwinGunController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.TwinGunController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TwinGunController.VehicleDynamicComponent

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

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### TwinGunController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

### TwinGunController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TwinGunController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TwinGunController.VehicleMechanicKey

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

### TwinGunController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TwinGunController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TwinGunController.VehicleMechanicKeys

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

### TwinGunController.createTwinShootingEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TwinGunController.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### TwinGunController.ifAppearanceReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

## Relationships

- TwinGunController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TwinGunController.AppearanceState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- TwinGunController.AppearanceState - **DECLARES_METHOD** -> TwinGunController.AppearanceState._member_type_ (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> TwinGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- TwinGunController.VehicleDynamicComponent - **DECLARES_METHOD** -> TwinGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- TwinGunController.IMechanicComponentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TwinGunController.IMechanicComponentLogic - **DECLARES_PROPERTY** -> TwinGunController.IMechanicComponentLogic.isValid (Runtime property descriptor)
- TwinGunController.IMechanicComponentLogic - **DECLARES_PROPERTY** -> TwinGunController.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- TwinGunController.TwinGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- TwinGunController.TwinGunAmmoState - **DECLARES_METHOD** -> TwinGunController.TwinGunAmmoState.getShotsAmount (Runtime class dictionary)
- TwinGunController.TwinGunController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- TwinGunController.TwinGunController - **INHERITS** -> vehicles.parts.guns.twin_shoot.guns_interfaces.ITwinShootGunComponent (Runtime class __bases__)
- TwinGunController.TwinGunController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.onCollectAmmoStates (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.getActiveGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController._onAppearanceReset (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController._collectComponentParams (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.onCollectShotParams (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_PROPERTY** -> TwinGunController.TwinGunController.shootingEvents (Runtime property descriptor)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.onDoubleShot (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController._TwinGunController__updateActiveGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.set_activeGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.getComponentParams (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.getAfterShotDelay (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.set_nextGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.onDestroy (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.getNextGunIndexes (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController._onAppearanceReady (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.isDoubleBarrelMode (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_PROPERTY** -> TwinGunController.TwinGunController.vehicleMechanicKey (Runtime property descriptor)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController.onDiscreteShot (Runtime class dictionary)
- TwinGunController.TwinGunController - **DECLARES_METHOD** -> TwinGunController.TwinGunController._TwinGunController__updateNextGunIndexes (Runtime class dictionary)
- TwinGunController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TwinGunController.ReprInjector - **DECLARES_METHOD** -> TwinGunController.ReprInjector.simple (Runtime class dictionary)
- TwinGunController.ReprInjector - **DECLARES_METHOD** -> TwinGunController.ReprInjector.withParent (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- TwinGunController.DefaultComponentAmmoState - **DECLARES_METHOD** -> TwinGunController.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent - **INHERITS** -> vehicles.parts.guns.common.guns_interfaces.IGunComponent (Runtime class __bases__)
- TwinGunController.ITwinShootGunComponent - **DECLARES_METHOD** -> TwinGunController.ITwinShootGunComponent.getNextGunIndexes (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent - **DECLARES_METHOD** -> TwinGunController.ITwinShootGunComponent.getActiveGunIndexes (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent - **DECLARES_METHOD** -> TwinGunController.ITwinShootGunComponent.isDoubleBarrelMode (Runtime class dictionary)
- TwinGunController.ITwinShootGunComponent - **DECLARES_METHOD** -> TwinGunController.ITwinShootGunComponent.getAfterShotDelay (Runtime class dictionary)
- TwinGunController - **IMPORTS** -> typing (Runtime module namespace reference)
- TwinGunController.ShotParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TwinGunController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- TwinGunController.VehicleMechanicKey - **DECLARES_PROPERTY** -> TwinGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)