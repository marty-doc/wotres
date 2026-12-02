# LSBuffRadiusAoEComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffRadiusAoEComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffRadiusAoEComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffRadiusAoEComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffRadiusAoEComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent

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

### LSBuffRadiusAoEComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffRadiusAoEComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### LSBuffRadiusAoEComponent.LSBuffRadiusAoEComponent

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

- LSBuffRadiusAoEComponent.LSBuffRadiusAoEComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffRadiusAoEComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffRadiusAoEComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffRadiusAoEComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffRadiusAoEComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffRadiusAoEComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffRadiusAoEComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffRadiusAoEComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffRadiusAoEComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffRadiusAoEComponent.DynamicScriptComponent._isValid (Runtime property descriptor)