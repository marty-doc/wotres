# DebuffController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/DebuffController
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:49

## Objects

### DebuffController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DebuffController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DebuffController", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### DebuffController.DebuffController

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

**Additional Topics:** Equipment and Consumables

### DebuffController.DynamicScriptComponent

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

### DebuffController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebuffController.DynamicScriptComponent"
}

### DebuffController.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

### DebuffController.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DebuffController.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebuffController.DynamicScriptComponent"
}

### DebuffController.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DebuffController.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebuffController.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### DebuffController.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebuffController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### DebuffController.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebuffController.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- DebuffController.DebuffController - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- DebuffController.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DebuffController.DynamicScriptComponent - **DECLARES_METHOD** -> DebuffController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- DebuffController.DynamicScriptComponent - **DECLARES_METHOD** -> DebuffController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- DebuffController.DynamicScriptComponent - **DECLARES_PROPERTY** -> DebuffController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- DebuffController.DynamicScriptComponent - **DECLARES_PROPERTY** -> DebuffController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- DebuffController.DynamicScriptComponent - **DECLARES_METHOD** -> DebuffController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- DebuffController.DynamicScriptComponent - **DECLARES_PROPERTY** -> DebuffController.DynamicScriptComponent.keyName (Runtime property descriptor)
- DebuffController.DynamicScriptComponent - **DECLARES_METHOD** -> DebuffController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- DebuffController.DynamicScriptComponent - **DECLARES_PROPERTY** -> DebuffController.DynamicScriptComponent._isValid (Runtime property descriptor)