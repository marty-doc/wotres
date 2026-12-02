# GrinchRefCounterComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/GrinchRefCounterComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchRefCounterComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchRefCounterComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchRefCounterComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent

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

### GrinchRefCounterComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchRefCounterComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### GrinchRefCounterComponent.GrinchRefCounterComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- GrinchRefCounterComponent.GrinchRefCounterComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchRefCounterComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRefCounterComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRefCounterComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRefCounterComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRefCounterComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRefCounterComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRefCounterComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchRefCounterComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchRefCounterComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchRefCounterComponent.DynamicScriptComponent._isValid (Runtime property descriptor)