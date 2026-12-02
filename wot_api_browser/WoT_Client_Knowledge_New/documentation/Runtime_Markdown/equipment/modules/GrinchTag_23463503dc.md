# GrinchTag

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchTag
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchTag

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchTag.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchTag", 
    "absolute_import"
  ]
}

### GrinchTag.DynamicScriptComponent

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

### GrinchTag.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchTag.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchTag.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchTag.GrinchTag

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

- GrinchTag.GrinchTag - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchTag.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchTag.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTag.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchTag.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTag.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchTag.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTag.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchTag.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTag.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchTag.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTag.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchTag.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTag.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchTag.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchTag.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchTag.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchTag.DynamicScriptComponent._isValid (Runtime property descriptor)