# GrinchJumpComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchJumpComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchJumpComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchJumpComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchJumpComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent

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

### GrinchJumpComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchJumpComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchJumpComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchJumpComponent.GrinchJumpComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- GrinchJumpComponent.GrinchJumpComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchJumpComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchJumpComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchJumpComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchJumpComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchJumpComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchJumpComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchJumpComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchJumpComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchJumpComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchJumpComponent.DynamicScriptComponent._isValid (Runtime property descriptor)