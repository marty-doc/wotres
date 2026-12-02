# GrinchExpirable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchExpirable
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchExpirable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchExpirable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "DynamicScriptComponent", 
    "GrinchExpirable", 
    "absolute_import"
  ]
}

### GrinchExpirable.DynamicScriptComponent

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

### GrinchExpirable.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchExpirable.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchExpirable.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchExpirable.GrinchExpirable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Relationships

- GrinchExpirable.GrinchExpirable - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchExpirable.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchExpirable.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchExpirable.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchExpirable.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchExpirable.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchExpirable.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchExpirable.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchExpirable.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchExpirable.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchExpirable.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchExpirable - **IMPORTS** -> CGF (Runtime module namespace reference)