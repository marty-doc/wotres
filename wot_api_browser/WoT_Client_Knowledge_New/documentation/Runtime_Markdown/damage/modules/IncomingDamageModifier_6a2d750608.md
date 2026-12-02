# IncomingDamageModifier

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/IncomingDamageModifier
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:55

## Objects

### IncomingDamageModifier

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/IncomingDamageModifier.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IncomingDamageModifier", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### IncomingDamageModifier.DynamicScriptComponent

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

### IncomingDamageModifier.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "IncomingDamageModifier.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### IncomingDamageModifier.IncomingDamageModifier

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

## Relationships

- IncomingDamageModifier.IncomingDamageModifier - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- IncomingDamageModifier.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_METHOD** -> IncomingDamageModifier.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_METHOD** -> IncomingDamageModifier.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_PROPERTY** -> IncomingDamageModifier.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_PROPERTY** -> IncomingDamageModifier.DynamicScriptComponent.spaceID (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_METHOD** -> IncomingDamageModifier.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_PROPERTY** -> IncomingDamageModifier.DynamicScriptComponent.keyName (Runtime property descriptor)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_METHOD** -> IncomingDamageModifier.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- IncomingDamageModifier.DynamicScriptComponent - **DECLARES_PROPERTY** -> IncomingDamageModifier.DynamicScriptComponent._isValid (Runtime property descriptor)