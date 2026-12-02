# LSBuffAddDynGroupComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffAddDynGroupComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSBuffAddDynGroupComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffAddDynGroupComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffAddDynGroupComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent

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

### LSBuffAddDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddDynGroupComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBuffAddDynGroupComponent.LSBuffAddDynGroupComponent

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

- LSBuffAddDynGroupComponent.LSBuffAddDynGroupComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddDynGroupComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddDynGroupComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddDynGroupComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddDynGroupComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddDynGroupComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddDynGroupComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddDynGroupComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffAddDynGroupComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddDynGroupComponent.DynamicScriptComponent._isValid (Runtime property descriptor)