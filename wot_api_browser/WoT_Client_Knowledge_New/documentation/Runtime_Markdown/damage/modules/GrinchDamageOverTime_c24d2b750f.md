# GrinchDamageOverTime

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/GrinchDamageOverTime
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchDamageOverTime

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchDamageOverTime.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDamageOverTime", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### GrinchDamageOverTime.DynamicScriptComponent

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

### GrinchDamageOverTime.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDamageOverTime.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### GrinchDamageOverTime.GrinchDamageOverTime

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

- GrinchDamageOverTime.GrinchDamageOverTime - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageOverTime.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageOverTime.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageOverTime.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageOverTime.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageOverTime.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageOverTime.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageOverTime.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDamageOverTime.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDamageOverTime.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDamageOverTime.DynamicScriptComponent._isValid (Runtime property descriptor)