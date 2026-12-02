# GrinchInvaderComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/GrinchInvaderComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchInvaderComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchInvaderComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchInvaderComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### GrinchInvaderComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchInvaderComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### GrinchInvaderComponent.GrinchInvaderComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- GrinchInvaderComponent.GrinchInvaderComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchInvaderComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchInvaderComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchInvaderComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchInvaderComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchInvaderComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchInvaderComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchInvaderComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchInvaderComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchInvaderComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchInvaderComponent.DynamicScriptComponent._isValid (Runtime property descriptor)