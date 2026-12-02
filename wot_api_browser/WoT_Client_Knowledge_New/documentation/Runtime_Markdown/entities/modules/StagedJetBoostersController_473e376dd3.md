# StagedJetBoostersController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/StagedJetBoostersController
- **Objects:** 102
- **Updated:** 2026-12-02 10:57:05

## Objects

### StagedJetBoostersController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/StagedJetBoostersController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AcceleratorStatus", 
    "BigWorld", 
    "CMD_CM_SPECIAL_ABILITY", 
    "CMD_CM_VEHICLE_SWITCH_AUTOROTATION", 
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicComponent", 
    "IMechanicInputLoggingComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "IS_CLIENT", 
    "Input", 
    "PHASED_MECHANIC_STATE", 
    "PlayerVehicleInputPredicate", 
    "ReprInjector", 
    "StagedJetBoostersController", 
    "StagedJetBoostersControllerDescriptor", 
    "StagedJetBoostersParams", 
    "StagedJetBoostersState", 
    "TriggerEvent", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_logger", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicInputLogger", 
    "createMechanicStatesEvents", 
    "division", 
    "getVehicleDescrMechanicParams", 
    "ifPlayerVehicle", 
    "logging", 
    "noexcept", 
    "registerReplicableComponent", 
    "skipInEditor", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.AcceleratorStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BOTH", 
    "LEFT", 
    "NONE", 
    "RIGHT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.AcceleratorStatus._member_type_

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
  "owner_class": "StagedJetBoostersController.AcceleratorStatus"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### StagedJetBoostersController.CMD_CM_SPECIAL_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

88

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.CMD_CM_VEHICLE_SWITCH_AUTOROTATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

36

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StagedJetBoostersController.IMechanicCommandsComponent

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

### StagedJetBoostersController.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.IMechanicCommandsComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### StagedJetBoostersController.IMechanicCommandsEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.IMechanicComponent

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

### StagedJetBoostersController.IMechanicInputLoggingComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMechanicLogState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Logging and Diagnostics

### StagedJetBoostersController.IMechanicInputLoggingComponent.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.IMechanicInputLoggingComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Logging and Diagnostics

### StagedJetBoostersController.IMechanicState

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

### StagedJetBoostersController.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.IMechanicState"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.IMechanicStatesComponent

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

### StagedJetBoostersController.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StagedJetBoostersController.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.IMechanicStatesComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### StagedJetBoostersController.IMechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication

### StagedJetBoostersController.PHASED_MECHANIC_STATE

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

### StagedJetBoostersController.PHASED_MECHANIC_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.PHASED_MECHANIC_STATE"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.PlayerVehicleInputPredicate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Vehicles

### StagedJetBoostersController.ReprInjector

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

### StagedJetBoostersController.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_StagedJetBoostersController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "attachInput", 
    "commandsEvents", 
    "createInputLogger", 
    "detachInput", 
    "getMechanicLogState", 
    "getMechanicState", 
    "left", 
    "onDestroy", 
    "right", 
    "set_acceleratorStatus", 
    "set_stateStatus", 
    "stateController", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent", 
    "vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StagedJetBoostersController.StagedJetBoostersController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization

### StagedJetBoostersController.StagedJetBoostersController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface

### StagedJetBoostersController.StagedJetBoostersController.attachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### StagedJetBoostersController.StagedJetBoostersController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.StagedJetBoostersController.createInputLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Logging and Diagnostics

### StagedJetBoostersController.StagedJetBoostersController.detachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### StagedJetBoostersController.StagedJetBoostersController.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.left

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction

### StagedJetBoostersController.StagedJetBoostersController.right

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.set_acceleratorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.stateController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.StagedJetBoostersController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StagedJetBoostersController.StagedJetBoostersControllerDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "left", 
    "right", 
    "stateController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### StagedJetBoostersController.StagedJetBoostersControllerDescriptor.left

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersControllerDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### StagedJetBoostersController.StagedJetBoostersControllerDescriptor.right

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersControllerDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### StagedJetBoostersController.StagedJetBoostersControllerDescriptor.stateController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersControllerDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### StagedJetBoostersController.StagedJetBoostersParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readCustomRotationPoints", 
    "_readMechanicsParams", 
    "customRotationPoints", 
    "deployTime", 
    "duration", 
    "getDefaultMechanicsMiscAttributes", 
    "impulse", 
    "impulseSpeedLimits", 
    "modifiers", 
    "reloadTime", 
    "reuseCount"
  ], 
  "bases": [
    "items.components.shared_components.MechanicsParams"
  ]
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersParams._readCustomRotationPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersParams"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### StagedJetBoostersController.StagedJetBoostersState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "StagedJetBoostersController.StagedJetBoostersState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, acceleratorStatus, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### StagedJetBoostersController.StagedJetBoostersState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.StagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.StagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.StagedJetBoostersState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.StagedJetBoostersState"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.TriggerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### StagedJetBoostersController.TriggerEvent.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.TriggerEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.VehicleDynamicComponent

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

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Platform and System Integration

### StagedJetBoostersController.VehicleDynamicComponent._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._initComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._onComponentAvatarUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.VehicleDynamicComponent._updateComponentAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent._updateComponentAvatar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.VehicleDynamicComponent.isAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.isComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.isObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.lifeCycleEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.onAppearanceComponentsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.onAppearanceReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StagedJetBoostersController.VehicleDynamicComponent.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleDynamicComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### StagedJetBoostersController.VehicleMechanicCommand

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

### StagedJetBoostersController.VehicleMechanicCommand._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "StagedJetBoostersController.VehicleMechanicCommand"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StagedJetBoostersController.VehicleMechanicKey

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

### StagedJetBoostersController.VehicleMechanicKey.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StagedJetBoostersController.VehicleMechanicKey"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StagedJetBoostersController.VehicleMechanicKeys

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

### StagedJetBoostersController._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### StagedJetBoostersController.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.createMechanicInputLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicComponent, *commands)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Logging and Diagnostics

### StagedJetBoostersController.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### StagedJetBoostersController.getVehicleDescrMechanicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StagedJetBoostersController.ifPlayerVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### StagedJetBoostersController.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### StagedJetBoostersController.registerReplicableComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### StagedJetBoostersController.skipInEditor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- StagedJetBoostersController.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.PlayerVehicleInputPredicate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.TriggerEvent - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- StagedJetBoostersController.TriggerEvent - **DECLARES_PROPERTY** -> StagedJetBoostersController.TriggerEvent.name (Runtime property descriptor)
- StagedJetBoostersController.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.ReprInjector - **DECLARES_METHOD** -> StagedJetBoostersController.ReprInjector.simple (Runtime class dictionary)
- StagedJetBoostersController.ReprInjector - **DECLARES_METHOD** -> StagedJetBoostersController.ReprInjector.withParent (Runtime class dictionary)
- StagedJetBoostersController.VehicleMechanicCommand - **INHERITS** -> enum.Enum (Runtime class __bases__)
- StagedJetBoostersController.VehicleMechanicCommand - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleMechanicCommand._member_type_ (Runtime class dictionary)
- StagedJetBoostersController.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.IMechanicState - **DECLARES_METHOD** -> StagedJetBoostersController.IMechanicState.isTransition (Runtime class dictionary)
- StagedJetBoostersController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- StagedJetBoostersController.StagedJetBoostersParams - **INHERITS** -> items.components.shared_components.MechanicsParams (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersParams - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersParams._applyMechanicsAttrs (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersParams - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersParams._readCustomRotationPoints (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersParams - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersParams._readMechanicsParams (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersParams - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- StagedJetBoostersController.VehicleMechanicKey - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- StagedJetBoostersController.VehicleMechanicKey - **DECLARES_PROPERTY** -> StagedJetBoostersController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- StagedJetBoostersController.AcceleratorStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- StagedJetBoostersController.AcceleratorStatus - **DECLARES_METHOD** -> StagedJetBoostersController.AcceleratorStatus._member_type_ (Runtime class dictionary)
- StagedJetBoostersController.IMechanicCommandsEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- StagedJetBoostersController.IMechanicCommandsEvents - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- StagedJetBoostersController.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- StagedJetBoostersController.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- StagedJetBoostersController.VehicleDynamicComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StagedJetBoostersController.VehicleDynamicComponent - **INHERITS** -> events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- StagedJetBoostersController.VehicleDynamicComponent - **INHERITS** -> events_handler.EventsQuery (Runtime class __bases__)
- StagedJetBoostersController.VehicleDynamicComponent - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- StagedJetBoostersController.VehicleDynamicComponent - **INHERITS** -> vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_PROPERTY** -> StagedJetBoostersController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- StagedJetBoostersController.VehicleDynamicComponent - **DECLARES_METHOD** -> StagedJetBoostersController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- StagedJetBoostersController - **IMPORTS** -> logging (Runtime module namespace reference)
- StagedJetBoostersController.StagedJetBoostersControllerDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersControllerDescriptor - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersControllerDescriptor.right (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersControllerDescriptor - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersControllerDescriptor.stateController (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersControllerDescriptor - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersControllerDescriptor.left (Runtime class dictionary)
- StagedJetBoostersController.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> StagedJetBoostersController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- StagedJetBoostersController.PHASED_MECHANIC_STATE - **DECLARES_METHOD** -> StagedJetBoostersController.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- StagedJetBoostersController.IMechanicInputLoggingComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.IMechanicInputLoggingComponent - **DECLARES_METHOD** -> StagedJetBoostersController.IMechanicInputLoggingComponent.getMechanicLogState (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersState - **INHERITS** -> StagedJetBoostersController.StagedJetBoostersState (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersState - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersState.fromComponentStatus (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersState - **DECLARES_PROPERTY** -> StagedJetBoostersController.StagedJetBoostersState.timeLeft (Runtime property descriptor)
- StagedJetBoostersController.StagedJetBoostersState - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersState.isTransition (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersState - **DECLARES_PROPERTY** -> StagedJetBoostersController.StagedJetBoostersState.progress (Runtime property descriptor)
- StagedJetBoostersController.StagedJetBoostersController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersController - **INHERITS** -> cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_PROPERTY** -> StagedJetBoostersController.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.right (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_PROPERTY** -> StagedJetBoostersController.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.attachInput (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.stateController (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.detachInput (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_PROPERTY** -> StagedJetBoostersController.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.left (Runtime class dictionary)
- StagedJetBoostersController.StagedJetBoostersController - **DECLARES_METHOD** -> StagedJetBoostersController.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- StagedJetBoostersController - **IMPORTS** -> typing (Runtime module namespace reference)
- StagedJetBoostersController.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StagedJetBoostersController.IMechanicStatesComponent - **DECLARES_PROPERTY** -> StagedJetBoostersController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- StagedJetBoostersController.IMechanicStatesComponent - **DECLARES_METHOD** -> StagedJetBoostersController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- StagedJetBoostersController - **IMPORTS** -> Input (Runtime module namespace reference)
- StagedJetBoostersController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- StagedJetBoostersController.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- StagedJetBoostersController.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)