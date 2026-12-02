# frameworks.wulf.resource_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frameworks.wulf.resource_manager
- **Objects:** 15
- **Updated:** 2026-12-02 10:58:58

## Objects

### frameworks.wulf.resource_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/frameworks/wulf/resource_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "PyObjectEntity", 
    "ResourceManager", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity._bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity._unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity.bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cppObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity.isBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.PyObjectEntity.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.PyObjectEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Resources and Configuration

### frameworks.wulf.resource_manager.ResourceManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "create", 
    "destroy", 
    "getImagePath", 
    "getRootNode", 
    "getSoundEffectId", 
    "getTranslatedText"
  ], 
  "bases": [
    "frameworks.wulf.py_object_binder.PyObjectEntity"
  ]
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.resource_manager.ResourceManager.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager"
}

**Additional Topics:** Resources and Configuration

### frameworks.wulf.resource_manager.ResourceManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager"
}

**Additional Topics:** Damage and Destruction, Resources and Configuration

### frameworks.wulf.resource_manager.ResourceManager.getImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### frameworks.wulf.resource_manager.ResourceManager.getRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frameworks.wulf.resource_manager.ResourceManager.getSoundEffectId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager"
}

**Additional Topics:** Sound and Audio, Visual Effects, Resources and Configuration

### frameworks.wulf.resource_manager.ResourceManager.getTranslatedText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frameworks.wulf.resource_manager.ResourceManager"
}

**Additional Topics:** Localization and Text, Resources and Configuration

## Relationships

- frameworks.wulf.resource_manager.ResourceManager - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- frameworks.wulf.resource_manager.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.ResourceManager.getTranslatedText (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.ResourceManager.getRootNode (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.ResourceManager.getSoundEffectId (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.ResourceManager.destroy (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.ResourceManager.getImagePath (Runtime class dictionary)
- frameworks.wulf.resource_manager.ResourceManager - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.ResourceManager.create (Runtime class dictionary)
- frameworks.wulf.resource_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- frameworks.wulf.resource_manager.PyObjectEntity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frameworks.wulf.resource_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.PyObjectEntity.unbind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.PyObjectEntity.isBound (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.PyObjectEntity.bind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity - **DECLARES_PROPERTY** -> frameworks.wulf.resource_manager.PyObjectEntity.proxy (Runtime property descriptor)
- frameworks.wulf.resource_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.PyObjectEntity._bind (Runtime class dictionary)
- frameworks.wulf.resource_manager.PyObjectEntity - **DECLARES_METHOD** -> frameworks.wulf.resource_manager.PyObjectEntity._unbind (Runtime class dictionary)