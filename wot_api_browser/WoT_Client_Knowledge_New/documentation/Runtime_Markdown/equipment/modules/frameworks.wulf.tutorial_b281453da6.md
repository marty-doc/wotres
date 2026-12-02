# frameworks.wulf.tutorial

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.tutorial
- **Objects:** 13
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.tutorial

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/tutorial.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "PyObjectEntity", 
    "Tutorial", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "typing"
  ]
}

### frameworks.wulf.tutorial.PyObjectEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_PyObjectEntity__cppObject", 
    "_bind", 
    "_unbind", 
    "bind", 
    "isBound", 
    "proxy", 
    "unbind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.tutorial.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.tutorial.Tutorial

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getModel"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

### frameworks.wulf.tutorial.Tutorial.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.Tutorial"
}

### frameworks.wulf.tutorial.Tutorial.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.Tutorial"
}

**Additional Topics:** Damage and Destruction

### frameworks.wulf.tutorial.Tutorial.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.tutorial.Tutorial"
}

**Additional Topics:** Battle Modes and Scenarios

### frameworks.wulf.tutorial._logger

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

## Relationships

- frameworks.wulf.tutorial - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- frameworks.wulf.tutorial - **IMPORTS** -> logging (Runtime module namespace reference)
- frameworks.wulf.tutorial.Tutorial - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.tutorial.Tutorial - **DECLARES_METHOD** -> frameworks.wulf.tutorial.Tutorial.destroy (Runtime class dictionary)
- frameworks.wulf.tutorial.Tutorial - **DECLARES_METHOD** -> frameworks.wulf.tutorial.Tutorial.create (Runtime class dictionary)
- frameworks.wulf.tutorial.Tutorial - **DECLARES_METHOD** -> frameworks.wulf.tutorial.Tutorial.getModel (Runtime class dictionary)
- frameworks.wulf.tutorial - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.tutorial.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.tutorial.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.tutorial.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.tutorial.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.tutorial.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.tutorial.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.tutorial.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.tutorial.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.tutorial.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.tutorial.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.tutorial.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.tutorial.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.tutorial.PyObjectEntity._unbind (Runtime class dictionary)