# cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker
- **Objects:** 38
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/mechanic_components/cyclic_rocket/accelerator_status_tracker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AcceleratorStatus", 
    "AcceleratorStatusTrackerComponent", 
    "AcceleratorStatusTrackerComponentSystem", 
    "CGF", 
    "ComponentProperty", 
    "StagedJetBoostersController", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus._member_type_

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
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "target", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Activated", 
    "BoosterAccess", 
    "Deactivated", 
    "Iterate", 
    "Reactions", 
    "_AcceleratorStatusTrackerComponentSystem__update", 
    "commonUpdate", 
    "onAdded", 
    "onProcess", 
    "onRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tracker, status, flag, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, tracker, boosterAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tracker, boosterAccess, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tracker, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.attachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.createInputLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Logging and Diagnostics

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.detachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.left

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.right

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_acceleratorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.stateController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles, Vehicle Physics and Movement

### cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

## Relationships

- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker - **IMPORTS** -> CGF (Runtime module namespace reference)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.index (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.name (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **INHERITS** -> cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.right (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.attachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.stateController (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.detachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.left (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.commonUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem._AcceleratorStatusTrackerComponentSystem__update (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onProcess (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponentSystem.periodUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatus._member_type_ (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.accelerator_status_tracker.AcceleratorStatusTrackerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)