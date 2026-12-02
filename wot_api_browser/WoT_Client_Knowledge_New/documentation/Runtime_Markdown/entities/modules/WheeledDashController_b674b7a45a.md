# WheeledDashController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/WheeledDashController
- **Objects:** 72
- **Updated:** 2026-12-02 10:57:11

## Objects

### WheeledDashController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/WheeledDashController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "MECHANIC_STATE", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "WheeledDashController", 
    "WheeledDashState", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicSingleInput", 
    "createMechanicStatesEvents", 
    "createWheeledDashMiscEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.IMechanicCommandsComponent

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

### WheeledDashController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### WheeledDashController.IMechanicComponent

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

### WheeledDashController.IMechanicState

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

**Additional Topics:** Equipment and Consumables

### WheeledDashController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.IMechanicStatesComponent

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

### WheeledDashController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### WheeledDashController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### WheeledDashController.MECHANIC_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.MECHANIC_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.MECHANIC_STATE"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.VehicleDynamicComponent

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

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

### WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### WheeledDashController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

### WheeledDashController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

### WheeledDashController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

### WheeledDashController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### WheeledDashController.VehicleMechanicCommand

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

### WheeledDashController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### WheeledDashController.VehicleMechanicKey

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

### WheeledDashController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### WheeledDashController.VehicleMechanicKeys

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

### WheeledDashController.WheeledDashController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_MODE_STATE", 
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getMechanicState", 
    "impulseEvents", 
    "onDestroy", 
    "onImpulseStarted", 
    "set_publicStatus", 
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

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### WheeledDashController.WheeledDashController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### WheeledDashController.WheeledDashController._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### WheeledDashController.WheeledDashController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### WheeledDashController.WheeledDashController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController.impulseEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### WheeledDashController.WheeledDashController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### WheeledDashController.WheeledDashController.onImpulseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController.set_publicStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController.set_status

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### WheeledDashController.WheeledDashController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.WheeledDashController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### WheeledDashController.WheeledDashState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromComponentStatus", 
    "fromPublicStatus", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "WheeledDashController.WheeledDashState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### WheeledDashController.WheeledDashState.fromPublicStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, publicStatus, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashState"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "WheeledDashController.WheeledDashState"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.WheeledDashState"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.WheeledDashState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "WheeledDashController.WheeledDashState"
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### WheeledDashController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### WheeledDashController.createMechanicSingleInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (component, profileName, actionName, inputCallback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### WheeledDashController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### WheeledDashController.createWheeledDashMiscEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### WheeledDashController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

### WheeledDashController.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- WheeledDashController.WheeledDashState - **INHERITS** -> WheeledDashController.WheeledDashState (Runtime class __bases__)
- WheeledDashController.WheeledDashState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- WheeledDashController.WheeledDashState - **DECLARES_METHOD** -> WheeledDashController.WheeledDashState.fromComponentStatus (Runtime class dictionary)
- WheeledDashController.WheeledDashState - **DECLARES_METHOD** -> WheeledDashController.WheeledDashState.fromPublicStatus (Runtime class dictionary)
- WheeledDashController.WheeledDashState - **DECLARES_PROPERTY** -> WheeledDashController.WheeledDashState.timeLeft (Runtime property descriptor)
- WheeledDashController.WheeledDashState - **DECLARES_METHOD** -> WheeledDashController.WheeledDashState.isTransition (Runtime class dictionary)
- WheeledDashController.WheeledDashState - **DECLARES_PROPERTY** -> WheeledDashController.WheeledDashState.progress (Runtime property descriptor)
- WheeledDashController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- WheeledDashController.VehicleMechanicCommand - **DECLARES_METHOD** -> WheeledDashController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- WheeledDashController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WheeledDashController.IMechanicState - **DECLARES_METHOD** -> WheeledDashController.IMechanicState.isTransition (Runtime class dictionary)
- WheeledDashController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- WheeledDashController.VehicleMechanicKey - **DECLARES_PROPERTY** -> WheeledDashController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- WheeledDashController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- WheeledDashController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- WheeledDashController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- WheeledDashController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- WheeledDashController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- WheeledDashController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- WheeledDashController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> WheeledDashController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- WheeledDashController.VehicleDynamicComponent - **DECLARES_METHOD** -> WheeledDashController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- WheeledDashController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WheeledDashController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> WheeledDashController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- WheeledDashController.WheeledDashController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- WheeledDashController.WheeledDashController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- WheeledDashController.WheeledDashController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- WheeledDashController.WheeledDashController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- WheeledDashController.WheeledDashController - **DECLARES_PROPERTY** -> WheeledDashController.WheeledDashController.statesEvents (Runtime property descriptor)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController.tryActivate (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController._collectComponentParams (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_PROPERTY** -> WheeledDashController.WheeledDashController.commandsEvents (Runtime property descriptor)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController._onComponentAppearanceUpdate (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_PROPERTY** -> WheeledDashController.WheeledDashController.impulseEvents (Runtime property descriptor)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController._onAvatarReady (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController._onAppearanceReady (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController.onImpulseStarted (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController.getMechanicState (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController.onDestroy (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController.set_publicStatus (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_METHOD** -> WheeledDashController.WheeledDashController.set_status (Runtime class dictionary)
- WheeledDashController.WheeledDashController - **DECLARES_PROPERTY** -> WheeledDashController.WheeledDashController.vehicleMechanicKey (Runtime property descriptor)
- WheeledDashController.MECHANIC_STATE - **DECLARES_METHOD** -> WheeledDashController.MECHANIC_STATE.toString (Runtime class dictionary)
- WheeledDashController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WheeledDashController - **IMPORTS** -> typing (Runtime module namespace reference)
- WheeledDashController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- WheeledDashController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> WheeledDashController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- WheeledDashController.IMechanicStatesComponent - **DECLARES_METHOD** -> WheeledDashController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- WheeledDashController - **IMPORTS** -> BigWorld (Runtime module namespace reference)