# Proximity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Proximity
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:02

## Objects

### Proximity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Proximity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "Proximity", 
    "absolute_import"
  ]
}

### Proximity.DynamicScriptComponent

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

### Proximity.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Proximity.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Proximity.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Proximity.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Proximity.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Proximity.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### Proximity.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### Proximity.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Proximity.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### Proximity.Proximity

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

## Relationships

- Proximity.Proximity - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- Proximity.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Proximity.DynamicScriptComponent - **DECLARES_METHOD** -> Proximity.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- Proximity.DynamicScriptComponent - **DECLARES_METHOD** -> Proximity.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- Proximity.DynamicScriptComponent - **DECLARES_PROPERTY** -> Proximity.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- Proximity.DynamicScriptComponent - **DECLARES_PROPERTY** -> Proximity.DynamicScriptComponent.spaceID (Runtime property descriptor)
- Proximity.DynamicScriptComponent - **DECLARES_METHOD** -> Proximity.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- Proximity.DynamicScriptComponent - **DECLARES_PROPERTY** -> Proximity.DynamicScriptComponent.keyName (Runtime property descriptor)
- Proximity.DynamicScriptComponent - **DECLARES_METHOD** -> Proximity.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- Proximity.DynamicScriptComponent - **DECLARES_PROPERTY** -> Proximity.DynamicScriptComponent._isValid (Runtime property descriptor)