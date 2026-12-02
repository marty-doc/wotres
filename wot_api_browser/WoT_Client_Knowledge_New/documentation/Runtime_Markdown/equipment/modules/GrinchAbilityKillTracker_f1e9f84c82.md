# GrinchAbilityKillTracker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchAbilityKillTracker
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:51

## Objects

### GrinchAbilityKillTracker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchAbilityKillTracker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchAbilityKillTracker", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchAbilityKillTracker.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicle Physics and Movement

### GrinchAbilityKillTracker.GrinchAbilityKillTracker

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

**Additional Topics:** Vehicle Physics and Movement

## Relationships

- GrinchAbilityKillTracker.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityKillTracker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityKillTracker.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityKillTracker.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityKillTracker.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityKillTracker.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityKillTracker.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchAbilityKillTracker.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchAbilityKillTracker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchAbilityKillTracker.DynamicScriptComponent._isValid (Runtime property descriptor)
- GrinchAbilityKillTracker.GrinchAbilityKillTracker - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)