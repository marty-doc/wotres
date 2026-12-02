# SMRemovableDynGroupComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SMRemovableDynGroupComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMRemovableDynGroupComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMRemovableDynGroupComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMRemovableDynGroupComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent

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

### SMRemovableDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMRemovableDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMRemovableDynGroupComponent.SMRemovableDynGroupComponent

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

- SMRemovableDynGroupComponent.SMRemovableDynGroupComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMRemovableDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMRemovableDynGroupComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMRemovableDynGroupComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMRemovableDynGroupComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMRemovableDynGroupComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMRemovableDynGroupComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMRemovableDynGroupComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMRemovableDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMRemovableDynGroupComponent.DynamicScriptComponent._isValid (Runtime property descriptor)