# ImpassableZoneComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/ImpassableZoneComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:54

## Objects

### ImpassableZoneComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ImpassableZoneComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "ImpassableZoneComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ImpassableZoneComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Maps and Environment

### ImpassableZoneComponent.ImpassableZoneComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- ImpassableZoneComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ImpassableZoneComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ImpassableZoneComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ImpassableZoneComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ImpassableZoneComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ImpassableZoneComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ImpassableZoneComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_METHOD** -> ImpassableZoneComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ImpassableZoneComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> ImpassableZoneComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- ImpassableZoneComponent.ImpassableZoneComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)