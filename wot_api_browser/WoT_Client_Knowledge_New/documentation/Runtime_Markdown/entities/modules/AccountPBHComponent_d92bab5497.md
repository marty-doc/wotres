# AccountPBHComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AccountPBHComponent
- **Objects:** 9
- **Updated:** 2026-12-02 10:56:35

## Objects

### AccountPBHComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AccountPBHComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AccountPBHComponent", 
    "ScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.AccountPBHComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.ScriptComponent.ScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent._ScriptComponent__checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent._ScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AccountPBHComponent.ScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AccountPBHComponent.ScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- AccountPBHComponent.AccountPBHComponent - **INHERITS** -> script_component.ScriptComponent.ScriptComponent (Runtime class __bases__)
- AccountPBHComponent.ScriptComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- AccountPBHComponent.ScriptComponent - **DECLARES_METHOD** -> AccountPBHComponent.ScriptComponent._onAvatarReady (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent - **DECLARES_PROPERTY** -> AccountPBHComponent.ScriptComponent._isAvatarReady (Runtime property descriptor)
- AccountPBHComponent.ScriptComponent - **DECLARES_METHOD** -> AccountPBHComponent.ScriptComponent.onEnterWorld (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent - **DECLARES_METHOD** -> AccountPBHComponent.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent - **DECLARES_METHOD** -> AccountPBHComponent.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- AccountPBHComponent.ScriptComponent - **DECLARES_METHOD** -> AccountPBHComponent.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)