# ArenaInfoComp7BaseComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/ArenaInfoComp7BaseComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:36

## Objects

### ArenaInfoComp7BaseComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/ArenaInfoComp7BaseComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ArenaInfoComp7BaseComponent", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent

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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent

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

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ArenaInfoComp7BaseComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- ArenaInfoComp7BaseComponent.ArenaInfoComp7BaseComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaInfoComp7BaseComponent.DynamicScriptComponent._isValid (Runtime property descriptor)