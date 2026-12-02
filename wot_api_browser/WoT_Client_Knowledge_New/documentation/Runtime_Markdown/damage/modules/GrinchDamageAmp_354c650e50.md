# GrinchDamageAmp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/GrinchDamageAmp
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchDamageAmp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchDamageAmp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDamageAmp", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### GrinchDamageAmp.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageAmp.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageAmp.GrinchDamageAmp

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

**Additional Topics:** Equipment and Consumables

## Relationships

- GrinchDamageAmp.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageAmp.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageAmp.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageAmp.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageAmp.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageAmp.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageAmp.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDamageAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageAmp.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchDamageAmp.GrinchDamageAmp - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)