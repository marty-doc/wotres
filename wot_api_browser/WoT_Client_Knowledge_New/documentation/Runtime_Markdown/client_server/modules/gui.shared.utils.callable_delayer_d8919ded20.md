# gui.shared.utils.callable_delayer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.callable_delayer
- **Objects:** 10
- **Updated:** 2026-12-02 11:17:23

## Objects

### gui.shared.utils.callable_delayer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/callable_delayer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CallableDelayer", 
    "Event", 
    "WeakMethodProxy", 
    "absolute_import", 
    "delayUntilParentWindowReady", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Timers and Scheduling

### gui.shared.utils.callable_delayer.CallableDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CallableDelayer__removeWrapper", 
    "_CleanupWrapper", 
    "clear", 
    "delayUntilEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Timers and Scheduling

### gui.shared.utils.callable_delayer.CallableDelayer._CallableDelayer__removeWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Timers and Scheduling

### gui.shared.utils.callable_delayer.CallableDelayer._CleanupWrapper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Timers and Scheduling

### gui.shared.utils.callable_delayer.CallableDelayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Timers and Scheduling

### gui.shared.utils.callable_delayer.CallableDelayer.delayUntilEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, fn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.callable_delayer.CallableDelayer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Python API and Object Model

### gui.shared.utils.callable_delayer.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Python API and Object Model

### gui.shared.utils.callable_delayer.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.callable_delayer.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Python API and Object Model

### gui.shared.utils.callable_delayer.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, Timers and Scheduling

### gui.shared.utils.callable_delayer.delayUntilParentWindowReady

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delayer, view, fn)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

## Relationships

- gui.shared.utils.callable_delayer.CallableDelayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.callable_delayer.CallableDelayer - **DECLARES_METHOD** -> gui.shared.utils.callable_delayer.CallableDelayer._CleanupWrapper (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer - **DECLARES_METHOD** -> gui.shared.utils.callable_delayer.CallableDelayer.delayUntilEvent (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer - **DECLARES_METHOD** -> gui.shared.utils.callable_delayer.CallableDelayer._CallableDelayer__removeWrapper (Runtime class dictionary)
- gui.shared.utils.callable_delayer.CallableDelayer - **DECLARES_METHOD** -> gui.shared.utils.callable_delayer.CallableDelayer.clear (Runtime class dictionary)
- gui.shared.utils.callable_delayer - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.utils.callable_delayer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.callable_delayer.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.callable_delayer.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.shared.utils.callable_delayer.Event - **DECLARES_METHOD** -> gui.shared.utils.callable_delayer.Event.clear (Runtime class dictionary)