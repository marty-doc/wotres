# LootableComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LootableComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:59

## Objects

### LootableComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/LootableComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LootableComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent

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

### LootableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LootableComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LootableComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LootableComponent.LootableComponent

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

- LootableComponent.LootableComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LootableComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LootableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LootableComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LootableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LootableComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LootableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LootableComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LootableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LootableComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LootableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LootableComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LootableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LootableComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LootableComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LootableComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LootableComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LootableComponent.DynamicScriptComponent._isValid (Runtime property descriptor)