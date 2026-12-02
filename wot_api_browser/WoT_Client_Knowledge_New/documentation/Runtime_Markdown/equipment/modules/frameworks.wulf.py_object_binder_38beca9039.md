# frameworks.wulf.py_object_binder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.py_object_binder
- **Objects:** 10
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.py_object_binder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/py_object_binder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PyObjectEntity", 
    "getObject", 
    "getProxy"
  ]
}

### frameworks.wulf.py_object_binder.PyObjectEntity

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

### frameworks.wulf.py_object_binder.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.py_object_binder.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.py_object_binder.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.py_object_binder.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.py_object_binder.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.py_object_binder.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.py_object_binder.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### frameworks.wulf.py_object_binder.getObject

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frameworks.wulf.py_object_binder.getProxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frameworks.wulf.py_object_binder.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.py_object_binder.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.py_object_binder.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.py_object_binder.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.py_object_binder.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.py_object_binder.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.py_object_binder.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.py_object_binder.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.py_object_binder.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.py_object_binder.PyObjectEntity._unbind (Runtime class dictionary)