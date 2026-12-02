# SMAbilitiesInterruptComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SMAbilitiesInterruptComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMAbilitiesInterruptComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMAbilitiesInterruptComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMAbilitiesInterruptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent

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

### SMAbilitiesInterruptComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesInterruptComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### SMAbilitiesInterruptComponent.SMAbilitiesInterruptComponent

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

- SMAbilitiesInterruptComponent.SMAbilitiesInterruptComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesInterruptComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesInterruptComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesInterruptComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesInterruptComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesInterruptComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesInterruptComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesInterruptComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMAbilitiesInterruptComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesInterruptComponent.DynamicScriptComponent._isValid (Runtime property descriptor)