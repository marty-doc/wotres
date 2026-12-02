# GrinchHighlighter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchHighlighter
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchHighlighter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchHighlighter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchHighlighter", 
    "absolute_import"
  ]
}

### GrinchHighlighter.DynamicScriptComponent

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

### GrinchHighlighter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchHighlighter.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchHighlighter.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchHighlighter.GrinchHighlighter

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

- GrinchHighlighter.GrinchHighlighter - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchHighlighter.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchHighlighter.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchHighlighter.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchHighlighter.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchHighlighter.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchHighlighter.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchHighlighter.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchHighlighter.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchHighlighter.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchHighlighter.DynamicScriptComponent._isValid (Runtime property descriptor)