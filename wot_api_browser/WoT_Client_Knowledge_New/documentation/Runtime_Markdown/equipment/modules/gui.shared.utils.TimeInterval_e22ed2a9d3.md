# gui.shared.utils.TimeInterval

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.TimeInterval
- **Objects:** 12
- **Updated:** 2026-12-02 11:17:23

## Objects

### gui.shared.utils.TimeInterval

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/TimeInterval.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "SafeEvent", 
    "TimeInterval", 
    "TimeIntervalEvent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.SafeEvent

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

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.TimeInterval.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval"
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval"
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval"
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval"
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeInterval"
}

**Additional Topics:** User Interface

### gui.shared.utils.TimeInterval.TimeIntervalEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TimeIntervalEvent__timeInterval", 
    "_timeCallback", 
    "clear", 
    "hasListeners"
  ], 
  "bases": [
    "Event.SafeEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.TimeInterval.TimeIntervalEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeIntervalEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.TimeInterval.TimeIntervalEvent.hasListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.TimeInterval.TimeIntervalEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.utils.TimeInterval._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.shared.utils.TimeInterval.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.TimeInterval.TimeInterval - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeInterval.stop (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeInterval.isStarted (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeInterval.start (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeInterval - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeInterval.restart (Runtime class dictionary)
- gui.shared.utils.TimeInterval - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.TimeInterval.TimeIntervalEvent - **INHERITS** -> Event.SafeEvent (Runtime class __bases__)
- gui.shared.utils.TimeInterval.TimeIntervalEvent - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeIntervalEvent.clear (Runtime class dictionary)
- gui.shared.utils.TimeInterval.TimeIntervalEvent - **DECLARES_METHOD** -> gui.shared.utils.TimeInterval.TimeIntervalEvent.hasListeners (Runtime class dictionary)
- gui.shared.utils.TimeInterval - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.TimeInterval - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.utils.TimeInterval.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- gui.shared.utils.TimeInterval - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.TimeInterval - **IMPORTS** -> BigWorld (Runtime module namespace reference)