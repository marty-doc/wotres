# events_debugger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/events_debugger
- **Objects:** 8
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_debugger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/events_debugger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "EventsDebugger", 
    "LOG_DEBUG_DEV", 
    "_iterEventNames", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger.EventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_buildDebugString", 
    "_getDebugPrefix", 
    "_iterEventNames", 
    "_shouldHandle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger.EventsDebugger._buildDebugString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_debugger.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger.EventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_debugger.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger.EventsDebugger._iterEventNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_debugger.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger.EventsDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_debugger.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_debugger._iterEventNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (events)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

## Relationships

- events_debugger.EventsDebugger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_debugger.EventsDebugger - **DECLARES_METHOD** -> events_debugger.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_debugger.EventsDebugger - **DECLARES_METHOD** -> events_debugger.EventsDebugger._buildDebugString (Runtime class dictionary)
- events_debugger.EventsDebugger - **DECLARES_METHOD** -> events_debugger.EventsDebugger._shouldHandle (Runtime class dictionary)
- events_debugger.EventsDebugger - **DECLARES_METHOD** -> events_debugger.EventsDebugger._iterEventNames (Runtime class dictionary)