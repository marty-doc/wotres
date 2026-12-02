# cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters
- **Objects:** 23
- **Updated:** 2026-12-02 10:57:54

## Objects

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/cgf_components/mechanic_components/cyclic_rocket/staged_jet_boosters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "StagedJetBoostersComponentSystem", 
    "StagedJetBoostersController", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController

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

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._collectComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onComponentAppearanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Vehicle Customization, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.attachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.createInputLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Logging and Diagnostics

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.detachInput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicLogState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.left

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.right

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_acceleratorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_stateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.stateController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.tryActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **INHERITS** -> vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **INHERITS** -> cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **INHERITS** -> vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.statesEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.right (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.tryActivate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._collectComponentParams (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.commandsEvents (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onComponentAppearanceUpdate (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicLogState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.attachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.stateController (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._onAppearanceReady (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.detachInput (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController._StagedJetBoostersController__updateMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.getMechanicState (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.onDestroy (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.createInputLogger (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_acceleratorStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_PROPERTY** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.vehicleMechanicKey (Runtime property descriptor)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.left (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersController.set_stateStatus (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem - **DECLARES_METHOD** -> cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters.StagedJetBoostersComponentSystem.update (Runtime class dictionary)
- cgf_components.mechanic_components.cyclic_rocket.staged_jet_boosters - **IMPORTS** -> CGF (Runtime module namespace reference)