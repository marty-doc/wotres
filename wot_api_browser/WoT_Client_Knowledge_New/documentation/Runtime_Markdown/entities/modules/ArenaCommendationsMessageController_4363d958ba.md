# ArenaCommendationsMessageController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ArenaCommendationsMessageController
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:35

## Objects

### ArenaCommendationsMessageController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ArenaCommendationsMessageController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ArenaCommendationsMessageController", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### ArenaCommendationsMessageController.ArenaCommendationsMessageController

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### ArenaCommendationsMessageController.DynamicScriptComponent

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### ArenaCommendationsMessageController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

### ArenaCommendationsMessageController.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

### ArenaCommendationsMessageController.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### ArenaCommendationsMessageController.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

### ArenaCommendationsMessageController.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### ArenaCommendationsMessageController.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### ArenaCommendationsMessageController.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### ArenaCommendationsMessageController.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaCommendationsMessageController.DynamicScriptComponent"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- ArenaCommendationsMessageController.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaCommendationsMessageController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaCommendationsMessageController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaCommendationsMessageController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaCommendationsMessageController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaCommendationsMessageController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaCommendationsMessageController.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_METHOD** -> ArenaCommendationsMessageController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaCommendationsMessageController.DynamicScriptComponent - **DECLARES_PROPERTY** -> ArenaCommendationsMessageController.DynamicScriptComponent._isValid (Runtime property descriptor)
- ArenaCommendationsMessageController.ArenaCommendationsMessageController - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)