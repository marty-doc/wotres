# vehicles.mechanics.mechanic_commands.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_commands.mechanic_interfaces
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_commands.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_commands/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicCommandsEventsLogic", 
    "IMechanicCommandsListener", 
    "IMechanicCommandsListenerLogic", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener"
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener"
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener"
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent.commandsEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEvents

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onMechanicCommand", 
    "processMechanicCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic.processMechanicCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListener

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic.onMechanicCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListener - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic.processMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEvents - **INHERITS** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic.onMechanicCommand (Runtime class dictionary)