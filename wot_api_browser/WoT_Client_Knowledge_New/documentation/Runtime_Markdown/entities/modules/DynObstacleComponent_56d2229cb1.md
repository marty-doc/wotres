# DynObstacleComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/DynObstacleComponent
- **Objects:** 13
- **Updated:** 2026-12-02 10:56:49

## Objects

### DynObstacleComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DynObstacleComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "DynObstacleComponent", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "Physics", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynObstacleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynObstacleComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DynObstacleComponent.DynObstacleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynObstacleComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DynObstacleComponent.DynObstacleComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DynObstacleComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DynObstacleComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- DynObstacleComponent - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- DynObstacleComponent.DynObstacleComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- DynObstacleComponent.DynObstacleComponent - **DECLARES_METHOD** -> DynObstacleComponent.DynObstacleComponent.onDestroy (Runtime class dictionary)
- DynObstacleComponent.DynObstacleComponent - **DECLARES_METHOD** -> DynObstacleComponent.DynObstacleComponent._onAvatarReady (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> DynObstacleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> DynObstacleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> DynObstacleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> DynObstacleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> DynObstacleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> DynObstacleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> DynObstacleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- DynObstacleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> DynObstacleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- DynObstacleComponent - **IMPORTS** -> Physics (Runtime module namespace reference)
- DynObstacleComponent - **IMPORTS** -> CGF (Runtime module namespace reference)