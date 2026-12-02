# events_containers.components.common.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/events_containers.components.common.events
- **Objects:** 6
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.components.common.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/components/common/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainerDebugger", 
    "absolute_import", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.common.events.ClientComponentEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.common.events.ClientComponentEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.common.events.ClientComponentEventsDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.common.events.ClientEventsContainerDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.common.events.ClientEventsContainerDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.common.events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.common.events.ClientEventsContainerDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.common.events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- events_containers.components.common.events - **IMPORTS** -> weakref (Runtime module namespace reference)
- events_containers.components.common.events.ClientComponentEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- events_containers.components.common.events.ClientComponentEventsDebugger - **DECLARES_METHOD** -> events_containers.components.common.events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.components.common.events.ClientEventsContainerDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- events_containers.components.common.events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> events_containers.components.common.events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- events_containers.components.common.events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> events_containers.components.common.events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)