# system_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/system_events
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:05

## Objects

### system_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/system_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EventsContainer", 
    "SystemEvents", 
    "absolute_import", 
    "g_systemEvents"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_coreIntegration", 
    "_createContextEvent", 
    "_createCoreIntegration", 
    "_createEvent", 
    "_createEventsDebugger", 
    "_createSynchronousEvent", 
    "_createUnsafeEvent", 
    "_debugger", 
    "_eventManager", 
    "attachCoreEvents", 
    "clear", 
    "debugEvents", 
    "destroy", 
    "onEventsContainerDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer._createContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Localization and Text, Platform and System Integration

### system_events.EventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer._createEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Platform and System Integration

### system_events.EventsContainer._createSynchronousEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Platform and System Integration

### system_events.EventsContainer._createUnsafeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer.attachCoreEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.EventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Platform and System Integration

### system_events.EventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "system_events.EventsContainer"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Platform and System Integration

### system_events.SystemEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### system_events.g_systemEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

## Relationships

- system_events - **EXPOSES_RUNTIME_INSTANCE** -> system_events.SystemEvents (Instance found in module global namespace)
- system_events.EventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer._createCoreIntegration (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer.attachCoreEvents (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer.clear (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer._createEventsDebugger (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer._createContextEvent (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer.destroy (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer._createEvent (Runtime class dictionary)
- system_events.EventsContainer - **DECLARES_METHOD** -> system_events.EventsContainer.debugEvents (Runtime class dictionary)
- system_events.SystemEvents - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)