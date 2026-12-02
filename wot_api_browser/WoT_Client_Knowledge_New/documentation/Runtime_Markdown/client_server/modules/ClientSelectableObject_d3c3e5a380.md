# ClientSelectableObject

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/ClientSelectableObject
- **Objects:** 23
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientSelectableObject

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ClientSelectableObject.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ClientSelectableObject", 
    "ColliderTypes", 
    "ISelectableObject", 
    "SoundGroups", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject._getCollisionModelsPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableObject.ClientSelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableObject.ClientSelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableObject.ClientSelectableObject.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ClientSelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ClientSelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ISelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "enabled", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ISelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableObject.ISelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ISelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ISelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableObject.ISelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ISelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableObject.ISelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ISelectableObject"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ClientSelectableObject.ISelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ISelectableObject"
}

**Additional Topics:** Equipment and Consumables

### ClientSelectableObject.ISelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableObject.ISelectableObject"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- ClientSelectableObject.ClientSelectableObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ClientSelectableObject.ClientSelectableObject - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableObject.ClientSelectableObject - **DECLARES_PROPERTY** -> ClientSelectableObject.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableObject.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableObject - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- ClientSelectableObject - **IMPORTS** -> CGF (Runtime module namespace reference)
- ClientSelectableObject.ISelectableObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableObject.ISelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ISelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableObject.ISelectableObject - **DECLARES_PROPERTY** -> ClientSelectableObject.ISelectableObject.enabled (Runtime property descriptor)
- ClientSelectableObject.ISelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ISelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableObject.ISelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ISelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableObject.ISelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ISelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableObject.ISelectableObject - **DECLARES_METHOD** -> ClientSelectableObject.ISelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableObject - **IMPORTS** -> SoundGroups (Runtime module namespace reference)