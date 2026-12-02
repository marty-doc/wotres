# synchronous_event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/synchronous_event
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:05

## Objects

### synchronous_event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/synchronous_event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "SynchronousEvent", 
    "absolute_import", 
    "forwardAsFuture", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### synchronous_event.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### synchronous_event.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "synchronous_event.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### synchronous_event.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### synchronous_event.SynchronousEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### synchronous_event.forwardAsFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### synchronous_event.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### synchronous_event.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- synchronous_event.SynchronousEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- synchronous_event.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- synchronous_event.Event - **DECLARES_METHOD** -> synchronous_event.Event.clear (Runtime class dictionary)