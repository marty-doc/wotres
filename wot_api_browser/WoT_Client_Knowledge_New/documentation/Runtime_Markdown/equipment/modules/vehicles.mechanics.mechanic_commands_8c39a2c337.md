# vehicles.mechanics.mechanic_commands

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_commands
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_commands

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_commands/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicCommandsListener", 
    "IMechanicCommandsListenerLogic", 
    "MechanicCommandsEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createMechanicCommandsEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_commands.IMechanicCommandsEvents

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

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.IMechanicCommandsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onMechanicCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic.onMechanicCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_createEventsDebugger", 
    "_getComponent", 
    "destroy", 
    "processMechanicCommand"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.processMechanicCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_commands.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_commands.createMechanicCommandsEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.mechanic_commands - **IMPORTS** -> vehicles.mechanics.mechanic_commands.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.processMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListener - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands - **IMPORTS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsEvents - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic.onMechanicCommand (Runtime class dictionary)