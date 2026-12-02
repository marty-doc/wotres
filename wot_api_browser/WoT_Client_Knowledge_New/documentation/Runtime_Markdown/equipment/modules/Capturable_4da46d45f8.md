# Capturable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Capturable
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:45

## Objects

### Capturable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Capturable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Capturable", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### Capturable.Capturable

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

### Capturable.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### Capturable.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Capturable.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Capturable.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

## Relationships

- Capturable.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Capturable.DynamicScriptComponent - **DECLARES_METHOD** -> Capturable.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- Capturable.DynamicScriptComponent - **DECLARES_METHOD** -> Capturable.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- Capturable.DynamicScriptComponent - **DECLARES_PROPERTY** -> Capturable.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- Capturable.DynamicScriptComponent - **DECLARES_PROPERTY** -> Capturable.DynamicScriptComponent.spaceID (Runtime property descriptor)
- Capturable.DynamicScriptComponent - **DECLARES_METHOD** -> Capturable.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- Capturable.DynamicScriptComponent - **DECLARES_PROPERTY** -> Capturable.DynamicScriptComponent.keyName (Runtime property descriptor)
- Capturable.DynamicScriptComponent - **DECLARES_METHOD** -> Capturable.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- Capturable.DynamicScriptComponent - **DECLARES_PROPERTY** -> Capturable.DynamicScriptComponent._isValid (Runtime property descriptor)
- Capturable.Capturable - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)