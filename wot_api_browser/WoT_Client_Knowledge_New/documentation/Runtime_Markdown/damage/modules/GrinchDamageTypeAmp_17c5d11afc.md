# GrinchDamageTypeAmp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/GrinchDamageTypeAmp
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchDamageTypeAmp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchDamageTypeAmp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDamageTypeAmp", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### GrinchDamageTypeAmp.DynamicScriptComponent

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

### GrinchDamageTypeAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageTypeAmp.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageTypeAmp.GrinchDamageTypeAmp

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

- GrinchDamageTypeAmp.GrinchDamageTypeAmp - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageTypeAmp.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageTypeAmp.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageTypeAmp.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageTypeAmp.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageTypeAmp.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageTypeAmp.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageTypeAmp.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageTypeAmp.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDamageTypeAmp.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageTypeAmp.DynamicScriptComponent._isValid (Runtime property descriptor)