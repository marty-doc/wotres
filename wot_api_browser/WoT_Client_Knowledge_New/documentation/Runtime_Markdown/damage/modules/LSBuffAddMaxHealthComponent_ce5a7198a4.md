# LSBuffAddMaxHealthComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/LSBuffAddMaxHealthComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffAddMaxHealthComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffAddMaxHealthComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffAddMaxHealthComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent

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

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffAddMaxHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSBuffAddMaxHealthComponent.LSBuffAddMaxHealthComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffAddMaxHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffAddMaxHealthComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffAddMaxHealthComponent.LSBuffAddMaxHealthComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)