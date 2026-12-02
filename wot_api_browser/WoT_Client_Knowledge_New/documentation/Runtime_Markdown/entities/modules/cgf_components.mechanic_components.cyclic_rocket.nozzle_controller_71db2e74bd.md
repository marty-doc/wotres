# cgf_components.mechanic_components.cyclic_rocket.nozzle_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.mechanic_components.cyclic_rocket.nozzle_controller
- **Objects:** 45
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/mechanic_components/cyclic_rocket/nozzle_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AcceleratorStatus", 
    "CGF", 
    "ComponentProperty", 
    "CyclicActivatorComponent", 
    "IS_EDITOR", 
    "NozzleActivationSyncComponent", 
    "NozzleController", 
    "NozzleControllerComponentSystem", 
    "PHASED_MECHANIC_STATE", 
    "StagedJetBoostersController", 
    "absolute_import", 
    "division", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus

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

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus._member_type_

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
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "duration", 
    "loopCount", 
    "startOffset"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.loopCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.startOffset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleActivationSyncComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "endOffset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeStateGameObject", 
    "boosterType", 
    "category", 
    "domain", 
    "editorTitle", 
    "endStateGameObject", 
    "failedStateGameObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "NozzleActivated", 
    "NozzleControllerAccess", 
    "NozzleDeactivated", 
    "Reactions", 
    "onAddedNozzle", 
    "onAddedSync", 
    "onRemovedNozzle", 
    "onRemovedSync", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedNozzle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, nozzle, queue, boosterAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, sync, activator, boosterAccess, nozzleAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedNozzle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nozzle, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sync, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE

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

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController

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

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.attachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.createInputLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Logging and Diagnostics

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.detachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.left

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.right

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_acceleratorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.stateController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleActivationSyncComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.PHASED_MECHANIC_STATE.toString (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.index (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.name (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.startOffset (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.loopCount (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.CyclicActivatorComponent.duration (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **INHERITS** -> cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.right (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.attachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.stateController (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.detachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.left (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.AcceleratorStatus._member_type_ (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedNozzle (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedSync (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.update (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onAddedSync (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.nozzle_controller.NozzleControllerComponentSystem.onRemovedNozzle (Runtime class dictionary)