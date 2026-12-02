# LSBuffInterruptibleComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffInterruptibleComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffInterruptibleComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffInterruptibleComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffInterruptibleComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent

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

### LSBuffInterruptibleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffInterruptibleComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBuffInterruptibleComponent.LSBuffInterruptibleComponent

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

- LSBuffInterruptibleComponent.LSBuffInterruptibleComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffInterruptibleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffInterruptibleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffInterruptibleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffInterruptibleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffInterruptibleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffInterruptibleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffInterruptibleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffInterruptibleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffInterruptibleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)