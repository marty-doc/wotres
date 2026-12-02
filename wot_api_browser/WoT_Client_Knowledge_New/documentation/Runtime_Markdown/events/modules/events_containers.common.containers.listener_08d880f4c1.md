# events_containers.common.containers.listener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/events_containers.common.containers.listener
- **Objects:** 14
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.common.containers.listener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/common/containers/listener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ContainersListener", 
    "EventsHandler", 
    "IClientEventsContainerListener", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.listener.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.listener.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.ContainersListener"
}

### events_containers.common.containers.listener.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.ContainersListener"
}

### events_containers.common.containers.listener.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_subscribeToEvents", 
    "_unsubscribeFromEvents", 
    "onEventsContainerDestroy", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_containers.common.containers.listener.EventsHandler._subscribeToEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.EventsHandler"
}

### events_containers.common.containers.listener.EventsHandler._unsubscribeFromEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.EventsHandler"
}

### events_containers.common.containers.listener.EventsHandler.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.EventsHandler"
}

### events_containers.common.containers.listener.EventsHandler.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.EventsHandler"
}

### events_containers.common.containers.listener.EventsHandler.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.EventsHandler"
}

### events_containers.common.containers.listener.IClientEventsContainerListener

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

### events_containers.common.containers.listener.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.IClientEventsContainerListener"
}

### events_containers.common.containers.listener.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.IClientEventsContainerListener"
}

### events_containers.common.containers.listener.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.listener.IClientEventsContainerListener"
}

## Relationships

- events_containers.common.containers.listener.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.listener.EventsHandler - **DECLARES_METHOD** -> events_containers.common.containers.listener.EventsHandler.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler - **DECLARES_METHOD** -> events_containers.common.containers.listener.EventsHandler.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler - **DECLARES_METHOD** -> events_containers.common.containers.listener.EventsHandler._subscribeToEvents (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler - **DECLARES_METHOD** -> events_containers.common.containers.listener.EventsHandler.onEventsContainerDestroy (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler - **DECLARES_METHOD** -> events_containers.common.containers.listener.EventsHandler._unsubscribeFromEvents (Runtime class dictionary)
- events_containers.common.containers.listener.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.listener.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.listener.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.listener.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.listener.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.listener.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- events_containers.common.containers.listener.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.common.containers.listener.ContainersListener - **DECLARES_METHOD** -> events_containers.common.containers.listener.ContainersListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.ContainersListener - **DECLARES_METHOD** -> events_containers.common.containers.listener.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener - **IMPORTS** -> typing (Runtime module namespace reference)