# GrinchStealther

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchStealther
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchStealther

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchStealther.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchStealther", 
    "absolute_import"
  ]
}

### GrinchStealther.DynamicScriptComponent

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

### GrinchStealther.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchStealther.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchStealther.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchStealther.GrinchStealther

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

- GrinchStealther.GrinchStealther - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchStealther.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchStealther.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchStealther.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchStealther.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchStealther.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchStealther.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchStealther.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchStealther.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchStealther.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchStealther.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchStealther.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchStealther.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchStealther.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchStealther.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchStealther.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchStealther.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchStealther.DynamicScriptComponent._isValid (Runtime property descriptor)