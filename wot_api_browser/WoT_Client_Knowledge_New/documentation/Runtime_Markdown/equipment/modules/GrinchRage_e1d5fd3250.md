# GrinchRage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchRage
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchRage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchRage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchRage", 
    "absolute_import"
  ]
}

### GrinchRage.DynamicScriptComponent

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

### GrinchRage.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchRage.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRage.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchRage.GrinchRage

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

- GrinchRage.GrinchRage - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchRage.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchRage.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRage.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRage.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRage.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRage.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRage.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRage.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchRage.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRage.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchRage.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRage.DynamicScriptComponent._isValid (Runtime property descriptor)