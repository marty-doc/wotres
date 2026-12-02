# events_containers.common.containers.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/events_containers.common.containers.interfaces
- **Objects:** 12
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.common.containers.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/common/containers/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainerListener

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainerListener"
}

### events_containers.common.containers.interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainerListener"
}

### events_containers.common.containers.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainerListener"
}

## Relationships

- events_containers.common.containers.interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> events_containers.common.containers.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- events_containers.common.containers.interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)