# Autodestroy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/Autodestroy
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:36

## Objects

### Autodestroy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/Autodestroy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Autodestroy", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### Autodestroy.Autodestroy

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

### Autodestroy.DynamicScriptComponent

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

### Autodestroy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### Autodestroy.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Autodestroy.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- Autodestroy.Autodestroy - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- Autodestroy.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Autodestroy.DynamicScriptComponent - **DECLARES_METHOD** -> Autodestroy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent - **DECLARES_METHOD** -> Autodestroy.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent - **DECLARES_PROPERTY** -> Autodestroy.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent - **DECLARES_PROPERTY** -> Autodestroy.DynamicScriptComponent.spaceID (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent - **DECLARES_METHOD** -> Autodestroy.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent - **DECLARES_PROPERTY** -> Autodestroy.DynamicScriptComponent.keyName (Runtime property descriptor)
- Autodestroy.DynamicScriptComponent - **DECLARES_METHOD** -> Autodestroy.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- Autodestroy.DynamicScriptComponent - **DECLARES_PROPERTY** -> Autodestroy.DynamicScriptComponent._isValid (Runtime property descriptor)