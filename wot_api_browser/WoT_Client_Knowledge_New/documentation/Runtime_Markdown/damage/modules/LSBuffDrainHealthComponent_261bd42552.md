# LSBuffDrainHealthComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/LSBuffDrainHealthComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffDrainHealthComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffDrainHealthComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffDrainHealthComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent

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

### LSBuffDrainHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffDrainHealthComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSBuffDrainHealthComponent.LSBuffDrainHealthComponent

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

- LSBuffDrainHealthComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDrainHealthComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDrainHealthComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDrainHealthComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDrainHealthComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDrainHealthComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDrainHealthComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffDrainHealthComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffDrainHealthComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffDrainHealthComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffDrainHealthComponent.LSBuffDrainHealthComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)