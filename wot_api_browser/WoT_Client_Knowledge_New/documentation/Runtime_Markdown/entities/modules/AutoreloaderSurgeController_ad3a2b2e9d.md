# AutoreloaderSurgeController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AutoreloaderSurgeController
- **Objects:** 75
- **Updated:** 2026-12-02 10:56:37

## Objects

### AutoreloaderSurgeController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AutoreloaderSurgeController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AUTORELOADER_SURGE_RESTRICTION", 
    "AUTORELOADER_SURGE_STATE", 
    "AutoreloaderSurgeController", 
    "AutoreloaderSurgeState", 
    "BigWorld", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_LOG_AUTORELOADER_SURGE_DEBUG", 
    "_logger", 
    "absolute_import", 
    "clamp01", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ALREADY_ACTIVE", 
    "CLIP_FULL", 
    "NO_AMMO", 
    "NO_CHARGES", 
    "NO_RESTRICTION", 
    "SHORT_RELOAD_TIME", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTopPriorityRestriction"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION._member_type_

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
  "owner_class": "AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, restrictions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CHARGING", 
    "IN_USE", 
    "MAX_CHARGES", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE._member_type_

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
  "owner_class": "AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### AutoreloaderSurgeController.AutoreloaderSurgeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AutoreloaderSurgeController__updateMechanicState", 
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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController._AutoreloaderSurgeController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.AutoreloaderSurgeController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.AutoreloaderSurgeController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### AutoreloaderSurgeController.AutoreloaderSurgeController.getComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.AutoreloaderSurgeController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController.set_abilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### AutoreloaderSurgeController.AutoreloaderSurgeController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeController"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### AutoreloaderSurgeController.AutoreloaderSurgeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "chargeTime", 
    "fromComponentStatus", 
    "isTransition", 
    "progress"
  ], 
  "bases": [
    "AutoreloaderSurgeController.AutoreloaderSurgeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeState.chargeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.AutoreloaderSurgeState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.AutoreloaderSurgeState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.AutoreloaderSurgeState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.IMechanicCommandsComponent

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.IMechanicCommandsComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### AutoreloaderSurgeController.IMechanicComponent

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.IMechanicState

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.IMechanicState"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.IMechanicStatesComponent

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.IMechanicStatesComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.IMechanicStatesComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### AutoreloaderSurgeController.ReprInjector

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.ReprInjector"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.ReprInjector"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.VehicleDynamicComponent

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

### AutoreloaderSurgeController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Vehicle Customization, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, User Interface

### AutoreloaderSurgeController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleDynamicComponent"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Vehicles

### AutoreloaderSurgeController.VehicleMechanicCommand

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### AutoreloaderSurgeController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AutoreloaderSurgeController.VehicleMechanicCommand"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### AutoreloaderSurgeController.VehicleMechanicKey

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### AutoreloaderSurgeController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AutoreloaderSurgeController.VehicleMechanicKey"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### AutoreloaderSurgeController.VehicleMechanicKeys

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### AutoreloaderSurgeController._LOG_AUTORELOADER_SURGE_DEBUG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### AutoreloaderSurgeController._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### AutoreloaderSurgeController.clamp01

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### AutoreloaderSurgeController.createMechanicPrefabSpawner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### AutoreloaderSurgeController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### AutoreloaderSurgeController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables

## Relationships

- AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE - **DECLARES_METHOD** -> AutoreloaderSurgeController.AUTORELOADER_SURGE_STATE._member_type_ (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeState - **INHERITS** -> AutoreloaderSurgeController.AutoreloaderSurgeState (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeState - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeState.fromComponentStatus (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeState - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.AutoreloaderSurgeState.chargeTime (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeState - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.AutoreloaderSurgeState.progress (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeState - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeState.isTransition (Runtime class dictionary)
- AutoreloaderSurgeController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.ReprInjector - **DECLARES_METHOD** -> AutoreloaderSurgeController.ReprInjector.simple (Runtime class dictionary)
- AutoreloaderSurgeController.ReprInjector - **DECLARES_METHOD** -> AutoreloaderSurgeController.ReprInjector.withParent (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleMechanicCommand - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- AutoreloaderSurgeController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicState - **DECLARES_METHOD** -> AutoreloaderSurgeController.IMechanicState.isTransition (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleMechanicKey - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- AutoreloaderSurgeController - **IMPORTS** -> logging (Runtime module namespace reference)
- AutoreloaderSurgeController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- AutoreloaderSurgeController.VehicleDynamicComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- AutoreloaderSurgeController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.AutoreloaderSurgeController.statesEvents (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController.tryActivate (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController._onAppearanceReady (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController._collectComponentParams (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController._AutoreloaderSurgeController__updateMechanicState (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController.onDestroy (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController.set_abilityState (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.AutoreloaderSurgeController.commandsEvents (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController._onComponentAppearanceUpdate (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.AutoreloaderSurgeController.vehicleMechanicKey (Runtime property descriptor)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController.getComponentParams (Runtime class dictionary)
- AutoreloaderSurgeController.AutoreloaderSurgeController - **DECLARES_METHOD** -> AutoreloaderSurgeController.AutoreloaderSurgeController.getMechanicState (Runtime class dictionary)
- AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION - **DECLARES_METHOD** -> AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION._member_type_ (Runtime class dictionary)
- AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION - **DECLARES_METHOD** -> AutoreloaderSurgeController.AUTORELOADER_SURGE_RESTRICTION.getTopPriorityRestriction (Runtime class dictionary)
- AutoreloaderSurgeController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AutoreloaderSurgeController - **IMPORTS** -> typing (Runtime module namespace reference)
- AutoreloaderSurgeController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AutoreloaderSurgeController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> AutoreloaderSurgeController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- AutoreloaderSurgeController.IMechanicStatesComponent - **DECLARES_METHOD** -> AutoreloaderSurgeController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- AutoreloaderSurgeController - **IMPORTS** -> BigWorld (Runtime module namespace reference)