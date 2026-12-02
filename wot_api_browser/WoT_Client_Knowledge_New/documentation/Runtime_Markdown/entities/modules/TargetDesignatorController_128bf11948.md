# TargetDesignatorController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TargetDesignatorController
- **Objects:** 68
- **Updated:** 2026-12-02 10:57:07

## Objects

### TargetDesignatorController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TargetDesignatorController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "STATE", 
    "TargetDesignatorController", 
    "TargetDesignatorState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.IMechanicCommandsComponent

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

### TargetDesignatorController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### TargetDesignatorController.IMechanicComponent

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

### TargetDesignatorController.IMechanicState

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

### TargetDesignatorController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.IMechanicStatesComponent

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

### TargetDesignatorController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TargetDesignatorController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### TargetDesignatorController.ReprInjector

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

### TargetDesignatorController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "PRE_BATTLE", 
    "READY"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_TargetDesignatorController__updateState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onDestroy", 
    "set_abilityState", 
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

### TargetDesignatorController.TargetDesignatorController._TargetDesignatorController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TargetDesignatorController.TargetDesignatorController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### TargetDesignatorController.TargetDesignatorController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TargetDesignatorController.TargetDesignatorController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### TargetDesignatorController.TargetDesignatorController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController.set_abilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TargetDesignatorController.TargetDesignatorController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.TargetDesignatorController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TargetDesignatorController.TargetDesignatorState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "baseTime", 
    "baseTimeLeft", 
    "endTime", 
    "isTransition", 
    "params", 
    "progress", 
    "startTime", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorState.baseTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorState.progress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.TargetDesignatorState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.TargetDesignatorState"
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.VehicleDynamicComponent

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

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

### TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### TargetDesignatorController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

### TargetDesignatorController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

### TargetDesignatorController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

### TargetDesignatorController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### TargetDesignatorController.VehicleMechanicCommand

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

### TargetDesignatorController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetDesignatorController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TargetDesignatorController.VehicleMechanicKey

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

### TargetDesignatorController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### TargetDesignatorController.VehicleMechanicKeys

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

### TargetDesignatorController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TargetDesignatorController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### TargetDesignatorController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### TargetDesignatorController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables

## Relationships

- TargetDesignatorController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TargetDesignatorController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TargetDesignatorController.ReprInjector - **DECLARES_METHOD** -> TargetDesignatorController.ReprInjector.simple (Runtime class dictionary)
- TargetDesignatorController.ReprInjector - **DECLARES_METHOD** -> TargetDesignatorController.ReprInjector.withParent (Runtime class dictionary)
- TargetDesignatorController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- TargetDesignatorController.VehicleMechanicCommand - **DECLARES_METHOD** -> TargetDesignatorController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- TargetDesignatorController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TargetDesignatorController.IMechanicState - **DECLARES_METHOD** -> TargetDesignatorController.IMechanicState.isTransition (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- TargetDesignatorController.TargetDesignatorState - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorState.timeLeft (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorState - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorState.baseTimeLeft (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorState - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorState.isTransition (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorState - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorState.progress (Runtime class dictionary)
- TargetDesignatorController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- TargetDesignatorController.VehicleMechanicKey - **DECLARES_PROPERTY** -> TargetDesignatorController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- TargetDesignatorController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- TargetDesignatorController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- TargetDesignatorController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TargetDesignatorController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- TargetDesignatorController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- TargetDesignatorController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- TargetDesignatorController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> TargetDesignatorController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- TargetDesignatorController.VehicleDynamicComponent - **DECLARES_METHOD** -> TargetDesignatorController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- TargetDesignatorController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TargetDesignatorController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> TargetDesignatorController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- TargetDesignatorController - **IMPORTS** -> typing (Runtime module namespace reference)
- TargetDesignatorController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TargetDesignatorController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> TargetDesignatorController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- TargetDesignatorController.IMechanicStatesComponent - **DECLARES_METHOD** -> TargetDesignatorController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- TargetDesignatorController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- TargetDesignatorController.TargetDesignatorController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- TargetDesignatorController.TargetDesignatorController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- TargetDesignatorController.TargetDesignatorController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- TargetDesignatorController.TargetDesignatorController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_PROPERTY** -> TargetDesignatorController.TargetDesignatorController.statesEvents (Runtime property descriptor)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController.tryActivate (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController._onAppearanceReady (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController._TargetDesignatorController__updateState (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController.getMechanicState (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController._collectComponentParams (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController.onDestroy (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController.set_abilityState (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_PROPERTY** -> TargetDesignatorController.TargetDesignatorController.commandsEvents (Runtime property descriptor)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController._onComponentAppearanceUpdate (Runtime class dictionary)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_PROPERTY** -> TargetDesignatorController.TargetDesignatorController.vehicleMechanicKey (Runtime property descriptor)
- TargetDesignatorController.TargetDesignatorController - **DECLARES_METHOD** -> TargetDesignatorController.TargetDesignatorController.getComponentParams (Runtime class dictionary)