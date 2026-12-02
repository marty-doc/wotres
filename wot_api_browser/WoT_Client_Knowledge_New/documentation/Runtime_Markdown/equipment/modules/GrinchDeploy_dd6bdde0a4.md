# GrinchDeploy

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchDeploy
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchDeploy

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchDeploy.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchDeploy", 
    "absolute_import"
  ]
}

### GrinchDeploy.DynamicScriptComponent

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

### GrinchDeploy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchDeploy.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchDeploy.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchDeploy.GrinchDeploy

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

- GrinchDeploy.GrinchDeploy - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchDeploy.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDeploy.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDeploy.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDeploy.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDeploy.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDeploy.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDeploy.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchDeploy.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchDeploy.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchDeploy.DynamicScriptComponent._isValid (Runtime property descriptor)