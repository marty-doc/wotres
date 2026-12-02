# gui.shared.event_bus

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.event_bus
- **Objects:** 31
- **Updated:** 2026-12-02 11:16:25

## Objects

### gui.shared.event_bus

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/event_bus.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AsyncReturn", 
    "EVENT_BUS_SCOPE", 
    "EventBus", 
    "EventPriority", 
    "LOG_CURRENT_EXCEPTION", 
    "SharedEvent", 
    "SharedEventType", 
    "_PriorityQueue", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "defaultdict", 
    "functools", 
    "heapq", 
    "isAsync", 
    "isWgAsync", 
    "logging", 
    "safeExecute", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_bus.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBus__handlers", 
    "_EventBus__restrictions", 
    "_EventBus__verify", 
    "_EventBus__verifyAsyncProcess", 
    "addListener", 
    "addRestriction", 
    "clear", 
    "handleEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus._EventBus__verify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus._EventBus__verifyAsyncProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_bus.EventBus.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus.addRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventBus.removeRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.EventBus"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.EventPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.shared.event_bus.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.SharedEventType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.SharedEventType.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.SharedEventType"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus._PriorityQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "add", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.shared.event_bus._PriorityQueue.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus._PriorityQueue"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.shared.event_bus._PriorityQueue.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus._PriorityQueue"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.shared.event_bus._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.shared.event_bus.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_bus.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.shared.event_bus.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_bus.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_bus.defaultdict"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.isAsync

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_bus.isWgAsync

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_bus.safeExecute

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_bus.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_bus.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_bus.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.shared.event_bus.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.event_bus.defaultdict - **DECLARES_METHOD** -> gui.shared.event_bus.defaultdict.copy (Runtime class dictionary)
- gui.shared.event_bus - **IMPORTS** -> heapq (Runtime module namespace reference)
- gui.shared.event_bus.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.shared.event_bus.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.EventBus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus.clear (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus.addListener (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus.handleEvent (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus.removeRestriction (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus.removeListener (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus.addRestriction (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus._EventBus__verifyAsyncProcess (Runtime class dictionary)
- gui.shared.event_bus.EventBus - **DECLARES_METHOD** -> gui.shared.event_bus.EventBus._EventBus__verify (Runtime class dictionary)
- gui.shared.event_bus._PriorityQueue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus._PriorityQueue - **DECLARES_METHOD** -> gui.shared.event_bus._PriorityQueue.remove (Runtime class dictionary)
- gui.shared.event_bus._PriorityQueue - **DECLARES_METHOD** -> gui.shared.event_bus._PriorityQueue.add (Runtime class dictionary)
- gui.shared.event_bus.EventPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.event_bus.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.event_bus.SharedEventType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.SharedEventType - **DECLARES_METHOD** -> gui.shared.event_bus.SharedEventType.mro (Runtime class dictionary)
- gui.shared.event_bus - **IMPORTS** -> functools (Runtime module namespace reference)