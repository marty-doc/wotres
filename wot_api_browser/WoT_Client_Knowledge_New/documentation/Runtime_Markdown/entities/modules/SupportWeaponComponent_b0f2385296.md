# SupportWeaponComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SupportWeaponComponent
- **Objects:** 68
- **Updated:** 2026-12-02 10:57:06

## Objects

### SupportWeaponComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SupportWeaponComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "SECONDARY_GUN_STATE", 
    "SupportWeaponComponent", 
    "SupportWeaponState", 
    "UNKNOWN_GUN_INSTALLATION_INDEX", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.IMechanicCommandsComponent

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

### SupportWeaponComponent.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SupportWeaponComponent.IMechanicComponent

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

### SupportWeaponComponent.IMechanicState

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

### SupportWeaponComponent.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.IMechanicStatesComponent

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

### SupportWeaponComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SupportWeaponComponent.ReprInjector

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

### SupportWeaponComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SECONDARY_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SECONDARY_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SECONDARY_GUN_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_WEAPON_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "getSupportInstallationIndex", 
    "onDestroy", 
    "set_status", 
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

### SupportWeaponComponent.SupportWeaponComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SupportWeaponComponent.SupportWeaponComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent.getSupportInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SupportWeaponComponent.SupportWeaponComponent.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.SupportWeaponState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "SupportWeaponComponent.SupportWeaponState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.SupportWeaponState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.SupportWeaponState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.UNKNOWN_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.VehicleDynamicComponent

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

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### SupportWeaponComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleMechanicCommand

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

### SupportWeaponComponent.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "SupportWeaponComponent.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleMechanicKey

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

### SupportWeaponComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SupportWeaponComponent.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### SupportWeaponComponent.VehicleMechanicKeys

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

### SupportWeaponComponent.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SupportWeaponComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### SupportWeaponComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### SupportWeaponComponent.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- SupportWeaponComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.ReprInjector - **DECLARES_METHOD** -> SupportWeaponComponent.ReprInjector.simple (Runtime class dictionary)
- SupportWeaponComponent.ReprInjector - **DECLARES_METHOD** -> SupportWeaponComponent.ReprInjector.withParent (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_PROPERTY** -> SupportWeaponComponent.SupportWeaponComponent.statesEvents (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent.tryActivate (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent._onAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent.set_status (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent.getMechanicState (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent.onDestroy (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_PROPERTY** -> SupportWeaponComponent.SupportWeaponComponent.commandsEvents (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent.getSupportInstallationIndex (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_PROPERTY** -> SupportWeaponComponent.SupportWeaponComponent.vehicleMechanicKey (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponComponent - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SupportWeaponComponent.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.IMechanicState - **DECLARES_METHOD** -> SupportWeaponComponent.IMechanicState.isTransition (Runtime class dictionary)
- SupportWeaponComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- SupportWeaponComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> SupportWeaponComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponState - **INHERITS** -> SupportWeaponComponent.SupportWeaponState (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- SupportWeaponComponent.SupportWeaponState - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponState.fromComponentStatus (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponState - **DECLARES_PROPERTY** -> SupportWeaponComponent.SupportWeaponState.timeLeft (Runtime property descriptor)
- SupportWeaponComponent.SupportWeaponState - **DECLARES_METHOD** -> SupportWeaponComponent.SupportWeaponState.isTransition (Runtime class dictionary)
- SupportWeaponComponent.SupportWeaponState - **DECLARES_PROPERTY** -> SupportWeaponComponent.SupportWeaponState.progress (Runtime property descriptor)
- SupportWeaponComponent.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- SupportWeaponComponent.VehicleMechanicCommand - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- SupportWeaponComponent.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- SupportWeaponComponent.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- SupportWeaponComponent.SECONDARY_GUN_STATE - **DECLARES_METHOD** -> SupportWeaponComponent.SECONDARY_GUN_STATE.toString (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> SupportWeaponComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- SupportWeaponComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> SupportWeaponComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- SupportWeaponComponent.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> SupportWeaponComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- SupportWeaponComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SupportWeaponComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SupportWeaponComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> SupportWeaponComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- SupportWeaponComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> SupportWeaponComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- SupportWeaponComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)