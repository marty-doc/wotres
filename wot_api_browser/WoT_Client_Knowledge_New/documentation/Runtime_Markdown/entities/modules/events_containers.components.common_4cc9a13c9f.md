# events_containers.components.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/events_containers.components.common
- **Objects:** 3
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.components.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/components/common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "absolute_import", 
    "events"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### events_containers.components.common.ClientComponentEventsDebugger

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

### events_containers.components.common.ClientComponentEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.components.common.ClientComponentEventsDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- events_containers.components.common - **IMPORTS** -> events_containers.components.common.events (Runtime module namespace reference)
- events_containers.components.common.ClientComponentEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- events_containers.components.common.ClientComponentEventsDebugger - **DECLARES_METHOD** -> events_containers.components.common.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)