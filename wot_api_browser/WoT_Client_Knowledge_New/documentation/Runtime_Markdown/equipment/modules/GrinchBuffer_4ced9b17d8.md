# GrinchBuffer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchBuffer
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchBuffer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchBuffer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchBuffer", 
    "absolute_import"
  ]
}

### GrinchBuffer.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchBuffer.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchBuffer.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchBuffer.GrinchBuffer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Relationships

- GrinchBuffer.GrinchBuffer - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchBuffer.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBuffer.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBuffer.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBuffer.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBuffer.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBuffer.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBuffer.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchBuffer.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchBuffer.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchBuffer.DynamicScriptComponent._isValid (Runtime property descriptor)