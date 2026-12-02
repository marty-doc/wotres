# GrinchAbilityDamageTracker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/GrinchAbilityDamageTracker
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:51

## Objects

### GrinchAbilityDamageTracker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchAbilityDamageTracker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchAbilityDamageTracker", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### GrinchAbilityDamageTracker.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityDamageTracker.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### GrinchAbilityDamageTracker.GrinchAbilityDamageTracker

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

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

## Relationships

- GrinchAbilityDamageTracker.GrinchAbilityDamageTracker - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityDamageTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityDamageTracker.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityDamageTracker.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityDamageTracker.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityDamageTracker.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityDamageTracker.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityDamageTracker.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchAbilityDamageTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityDamageTracker.DynamicScriptComponent._isValid (Runtime property descriptor)