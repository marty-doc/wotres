# frameworks.wulf.ui_logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.ui_logger
- **Objects:** 12
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.ui_logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/ui_logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PyObjectEntity", 
    "UILogger", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Logging and Diagnostics

### frameworks.wulf.ui_logger.UILogger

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

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.ui_logger.UILogger.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.UILogger"
}

**Additional Topics:** Logging and Diagnostics

### frameworks.wulf.ui_logger.UILogger.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.UILogger"
}

**Additional Topics:** Damage and Destruction, Logging and Diagnostics

### frameworks.wulf.ui_logger.UILogger.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.ui_logger.UILogger"
}

**Additional Topics:** Battle Modes and Scenarios, Logging and Diagnostics

## Relationships

- frameworks.wulf.ui_logger.UILogger - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.ui_logger.UILogger - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.UILogger.destroy (Runtime class dictionary)
- frameworks.wulf.ui_logger.UILogger - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.UILogger.create (Runtime class dictionary)
- frameworks.wulf.ui_logger.UILogger - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.UILogger.getModel (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.ui_logger.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.ui_logger.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.ui_logger.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.ui_logger.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.ui_logger.PyObjectEntity._unbind (Runtime class dictionary)