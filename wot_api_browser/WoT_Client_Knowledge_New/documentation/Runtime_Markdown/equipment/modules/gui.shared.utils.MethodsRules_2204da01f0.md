# gui.shared.utils.MethodsRules

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.MethodsRules
- **Objects:** 15
- **Updated:** 2026-12-02 11:17:22

## Objects

### gui.shared.utils.MethodsRules

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/MethodsRules.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MethodType", 
    "MethodsRules", 
    "_logger", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "logging"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.MethodType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

instancemethod(function, instance, class)

Create an instance method object.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "im_class", 
    "im_func", 
    "im_self"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.MethodsRules

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.MethodsRules.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.MethodsRules.delay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName, notification, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.utils.MethodsRules.MethodsRules.delayable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.utils.MethodsRules.MethodsRules.isDelayerProcessed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.shared.utils.MethodsRules.MethodsRules.isSkipable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.MethodsRules.processDelayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delayerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface, Platform and System Integration, Timers and Scheduling

### gui.shared.utils.MethodsRules.MethodsRules.skip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.MethodsRules.skipListenerNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.MethodsRules"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.shared.utils.MethodsRules._logger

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

### gui.shared.utils.MethodsRules.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wrapper, wrapped)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.utils.MethodsRules.defaultdict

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.utils.MethodsRules.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.MethodsRules.defaultdict"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.utils.MethodsRules.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.utils.MethodsRules.defaultdict - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.defaultdict.copy (Runtime class dictionary)
- gui.shared.utils.MethodsRules - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.MethodsRules - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.MethodsRules.MethodType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.MethodsRules.MethodsRules - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.delayable (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.delay (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.isSkipable (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.skip (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.clear (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.processDelayer (Runtime class dictionary)
- gui.shared.utils.MethodsRules.MethodsRules - **DECLARES_METHOD** -> gui.shared.utils.MethodsRules.MethodsRules.isDelayerProcessed (Runtime class dictionary)