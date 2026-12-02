# NetworkEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/NetworkEntity
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:00

## Objects

### NetworkEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/NetworkEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "LOG_DEBUG_DEV", 
    "NetworkEntity", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Networking and Protocols

### NetworkEntity.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Networking and Protocols

### NetworkEntity.NetworkEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_NetworkEntity__processAddComponent", 
    "_NetworkEntity__processRemoveComponent", 
    "gameObject", 
    "ignoreEntityGOSync", 
    "isConnected", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Networking and Protocols

### NetworkEntity.NetworkEntity._NetworkEntity__processAddComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (go, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### NetworkEntity.NetworkEntity._NetworkEntity__processRemoveComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (go, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### NetworkEntity.NetworkEntity.gameObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Networking and Protocols

### NetworkEntity.NetworkEntity.isConnected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Networking and Protocols

### NetworkEntity.NetworkEntity.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Networking and Protocols

### NetworkEntity.NetworkEntity.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### NetworkEntity.NetworkEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Networking and Protocols

### NetworkEntity.NetworkEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "NetworkEntity.NetworkEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Networking and Protocols

## Relationships

- NetworkEntity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- NetworkEntity.NetworkEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- NetworkEntity.NetworkEntity - **DECLARES_PROPERTY** -> NetworkEntity.NetworkEntity.gameObject (Runtime property descriptor)
- NetworkEntity.NetworkEntity - **DECLARES_METHOD** -> NetworkEntity.NetworkEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- NetworkEntity.NetworkEntity - **DECLARES_METHOD** -> NetworkEntity.NetworkEntity.onDynamicComponentCreated (Runtime class dictionary)
- NetworkEntity.NetworkEntity - **DECLARES_PROPERTY** -> NetworkEntity.NetworkEntity.isConnected (Runtime property descriptor)
- NetworkEntity.NetworkEntity - **DECLARES_METHOD** -> NetworkEntity.NetworkEntity.onLeaveWorld (Runtime class dictionary)
- NetworkEntity.NetworkEntity - **DECLARES_METHOD** -> NetworkEntity.NetworkEntity._NetworkEntity__processRemoveComponent (Runtime class dictionary)
- NetworkEntity.NetworkEntity - **DECLARES_METHOD** -> NetworkEntity.NetworkEntity.onEnterWorld (Runtime class dictionary)
- NetworkEntity.NetworkEntity - **DECLARES_METHOD** -> NetworkEntity.NetworkEntity._NetworkEntity__processAddComponent (Runtime class dictionary)
- NetworkEntity - **IMPORTS** -> CGF (Runtime module namespace reference)