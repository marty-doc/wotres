# GrinchGhoster

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchGhoster
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchGhoster

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchGhoster.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchGhoster", 
    "absolute_import"
  ]
}

### GrinchGhoster.DynamicScriptComponent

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

### GrinchGhoster.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchGhoster.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchGhoster.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchGhoster.GrinchGhoster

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

- GrinchGhoster.GrinchGhoster - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchGhoster.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchGhoster.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchGhoster.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchGhoster.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchGhoster.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchGhoster.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchGhoster.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchGhoster.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchGhoster.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchGhoster.DynamicScriptComponent._isValid (Runtime property descriptor)