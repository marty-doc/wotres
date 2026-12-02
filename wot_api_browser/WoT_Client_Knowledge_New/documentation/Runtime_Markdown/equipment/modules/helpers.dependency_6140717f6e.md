# helpers.dependency

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.dependency
- **Objects:** 41
- **Updated:** 2026-12-02 11:18:14

## Objects

### helpers.dependency

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/dependency.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "DependencyError", 
    "DependencyManager", 
    "InterfaceType", 
    "SequenceIDGenerator", 
    "SoftException", 
    "_DependencyItem", 
    "_MAX_ORDER_NUMBER", 
    "_RuntimeItem", 
    "_ServiceDescriptor", 
    "_g_manager", 
    "_logger", 
    "_orderGen", 
    "absolute_import", 
    "basestring", 
    "clear", 
    "configure", 
    "descriptor", 
    "functools", 
    "getargspec", 
    "inspect", 
    "instance", 
    "isConfigured", 
    "logging", 
    "replaceInstance", 
    "replace_none_kwargs", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### helpers.dependency.DependencyError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### helpers.dependency.DependencyManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DependencyManager__replacedServices", 
    "_DependencyManager__services", 
    "_validate", 
    "addConfig", 
    "addInstance", 
    "addRuntime", 
    "clear", 
    "getService", 
    "replaceInstance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.DependencyManager._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, class_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

**Additional Topics:** Security and Validation

### helpers.dependency.DependencyManager.addConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

**Additional Topics:** Resources and Configuration

### helpers.dependency.DependencyManager.addInstance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

### helpers.dependency.DependencyManager.addRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

### helpers.dependency.DependencyManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

### helpers.dependency.DependencyManager.getService

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, class_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

### helpers.dependency.DependencyManager.replaceInstance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.DependencyManager"
}

### helpers.dependency.InterfaceType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.dependency.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.dependency.SequenceIDGenerator"
}

### helpers.dependency.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### helpers.dependency._DependencyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_finalizer", 
    "_order", 
    "_service", 
    "clear", 
    "finalize", 
    "order", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency._DependencyItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency._DependencyItem"
}

### helpers.dependency._DependencyItem.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency._DependencyItem"
}

### helpers.dependency._DependencyItem.order

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency._DependencyItem"
}

### helpers.dependency._DependencyItem.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency._DependencyItem"
}

### helpers.dependency._MAX_ORDER_NUMBER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32767

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.dependency._RuntimeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RuntimeItem__creator", 
    "_RuntimeItem__isCreatorInvoked", 
    "clear", 
    "value"
  ], 
  "bases": [
    "helpers.dependency._DependencyItem"
  ]
}

### helpers.dependency._RuntimeItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency._RuntimeItem"
}

### helpers.dependency._RuntimeItem.value

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.dependency._RuntimeItem"
}

### helpers.dependency._ServiceDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ServiceDescriptor__class"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### helpers.dependency._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### helpers.dependency._orderGen

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

### helpers.dependency.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### helpers.dependency.clear

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.dependency.configure

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### helpers.dependency.descriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### helpers.dependency.getargspec

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.dependency.instance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (class_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.dependency.isConfigured

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### helpers.dependency.replaceInstance

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.dependency.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.dependency.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### helpers.dependency.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- helpers.dependency._RuntimeItem - **INHERITS** -> helpers.dependency._DependencyItem (Runtime class __bases__)
- helpers.dependency._RuntimeItem - **DECLARES_METHOD** -> helpers.dependency._RuntimeItem.clear (Runtime class dictionary)
- helpers.dependency._RuntimeItem - **DECLARES_METHOD** -> helpers.dependency._RuntimeItem.value (Runtime class dictionary)
- helpers.dependency.DependencyManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager._validate (Runtime class dictionary)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager.clear (Runtime class dictionary)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager.addInstance (Runtime class dictionary)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager.addConfig (Runtime class dictionary)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager.getService (Runtime class dictionary)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager.replaceInstance (Runtime class dictionary)
- helpers.dependency.DependencyManager - **DECLARES_METHOD** -> helpers.dependency.DependencyManager.addRuntime (Runtime class dictionary)
- helpers.dependency - **IMPORTS** -> functools (Runtime module namespace reference)
- helpers.dependency.DependencyError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- helpers.dependency - **IMPORTS** -> inspect (Runtime module namespace reference)
- helpers.dependency - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- helpers.dependency.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.dependency.SequenceIDGenerator - **DECLARES_PROPERTY** -> helpers.dependency.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- helpers.dependency.SequenceIDGenerator - **DECLARES_METHOD** -> helpers.dependency.SequenceIDGenerator.max (Runtime class dictionary)
- helpers.dependency.SequenceIDGenerator - **DECLARES_METHOD** -> helpers.dependency.SequenceIDGenerator.clear (Runtime class dictionary)
- helpers.dependency.SequenceIDGenerator - **DECLARES_METHOD** -> helpers.dependency.SequenceIDGenerator.next (Runtime class dictionary)
- helpers.dependency.SequenceIDGenerator - **DECLARES_PROPERTY** -> helpers.dependency.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- helpers.dependency - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.dependency.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.dependency.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.dependency - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.dependency.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.dependency._ServiceDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.dependency._DependencyItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.dependency._DependencyItem - **DECLARES_METHOD** -> helpers.dependency._DependencyItem.value (Runtime class dictionary)
- helpers.dependency._DependencyItem - **DECLARES_METHOD** -> helpers.dependency._DependencyItem.finalize (Runtime class dictionary)
- helpers.dependency._DependencyItem - **DECLARES_METHOD** -> helpers.dependency._DependencyItem.clear (Runtime class dictionary)
- helpers.dependency._DependencyItem - **DECLARES_METHOD** -> helpers.dependency._DependencyItem.order (Runtime class dictionary)
- helpers.dependency - **IMPORTS** -> typing (Runtime module namespace reference)