# CaptureControl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/CaptureControl
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:45

## Objects

### CaptureControl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CaptureControl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CaptureControl", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

### CaptureControl.CaptureControl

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

### CaptureControl.DynamicScriptComponent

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

### CaptureControl.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### CaptureControl.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CaptureControl.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

## Relationships

- CaptureControl.CaptureControl - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- CaptureControl.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- CaptureControl.DynamicScriptComponent - **DECLARES_METHOD** -> CaptureControl.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent - **DECLARES_METHOD** -> CaptureControl.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent - **DECLARES_PROPERTY** -> CaptureControl.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent - **DECLARES_PROPERTY** -> CaptureControl.DynamicScriptComponent.spaceID (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent - **DECLARES_METHOD** -> CaptureControl.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent - **DECLARES_PROPERTY** -> CaptureControl.DynamicScriptComponent.keyName (Runtime property descriptor)
- CaptureControl.DynamicScriptComponent - **DECLARES_METHOD** -> CaptureControl.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- CaptureControl.DynamicScriptComponent - **DECLARES_PROPERTY** -> CaptureControl.DynamicScriptComponent._isValid (Runtime property descriptor)