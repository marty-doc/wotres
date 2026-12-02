# ConcentrationModeComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/ConcentrationModeComponent
- **Objects:** 66
- **Updated:** 2026-12-02 10:56:47

## Objects

### ConcentrationModeComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ConcentrationModeComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CONCENTRATION_MODE_STATE", 
    "ConcentrationModeComponent", 
    "ConcentrationModeState", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.CONCENTRATION_MODE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DEPLOYING", 
    "DISABLED", 
    "IDLE", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.CONCENTRATION_MODE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.CONCENTRATION_MODE_STATE"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeComponent.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.ConcentrationModeState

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
    "ConcentrationModeComponent.ConcentrationModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ConcentrationModeState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.ConcentrationModeState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicCommandsComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.IMechanicCommandsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.IMechanicComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicState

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.IMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicStatesComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.ReprInjector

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ReprInjector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.ReprInjector"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleDynamicComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleMechanicCommand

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "ConcentrationModeComponent.VehicleMechanicCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleMechanicKey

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ConcentrationModeComponent.VehicleMechanicKey"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.VehicleMechanicKeys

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### ConcentrationModeComponent.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ConcentrationModeComponent.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### ConcentrationModeComponent.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- ConcentrationModeComponent.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.ReprInjector - **DECLARES_METHOD** -> ConcentrationModeComponent.ReprInjector.simple (Runtime class dictionary)
- ConcentrationModeComponent.ReprInjector - **DECLARES_METHOD** -> ConcentrationModeComponent.ReprInjector.withParent (Runtime class dictionary)
- ConcentrationModeComponent.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- ConcentrationModeComponent.VehicleMechanicCommand - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- ConcentrationModeComponent.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicState - **DECLARES_METHOD** -> ConcentrationModeComponent.IMechanicState.isTransition (Runtime class dictionary)
- ConcentrationModeComponent.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- ConcentrationModeComponent.VehicleMechanicKey - **DECLARES_PROPERTY** -> ConcentrationModeComponent.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- ConcentrationModeComponent.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_PROPERTY** -> ConcentrationModeComponent.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- ConcentrationModeComponent.VehicleDynamicComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- ConcentrationModeComponent.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> ConcentrationModeComponent.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- ConcentrationModeComponent.CONCENTRATION_MODE_STATE - **DECLARES_METHOD** -> ConcentrationModeComponent.CONCENTRATION_MODE_STATE.toString (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_PROPERTY** -> ConcentrationModeComponent.ConcentrationModeComponent.statesEvents (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeComponent.tryActivate (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeComponent._onAppearanceReady (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_PROPERTY** -> ConcentrationModeComponent.ConcentrationModeComponent.commandsEvents (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeComponent.getMechanicState (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeComponent.onDestroy (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeComponent.set_status (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeComponent - **DECLARES_PROPERTY** -> ConcentrationModeComponent.ConcentrationModeComponent.vehicleMechanicKey (Runtime property descriptor)
- ConcentrationModeComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- ConcentrationModeComponent.ConcentrationModeState - **INHERITS** -> ConcentrationModeComponent.ConcentrationModeState (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- ConcentrationModeComponent.ConcentrationModeState - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeState.fromComponentStatus (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeState - **DECLARES_PROPERTY** -> ConcentrationModeComponent.ConcentrationModeState.timeLeft (Runtime property descriptor)
- ConcentrationModeComponent.ConcentrationModeState - **DECLARES_METHOD** -> ConcentrationModeComponent.ConcentrationModeState.isTransition (Runtime class dictionary)
- ConcentrationModeComponent.ConcentrationModeState - **DECLARES_PROPERTY** -> ConcentrationModeComponent.ConcentrationModeState.progress (Runtime property descriptor)
- ConcentrationModeComponent.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ConcentrationModeComponent.IMechanicStatesComponent - **DECLARES_PROPERTY** -> ConcentrationModeComponent.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- ConcentrationModeComponent.IMechanicStatesComponent - **DECLARES_METHOD** -> ConcentrationModeComponent.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- ConcentrationModeComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)