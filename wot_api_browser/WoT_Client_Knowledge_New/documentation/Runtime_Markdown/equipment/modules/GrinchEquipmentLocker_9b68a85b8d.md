# GrinchEquipmentLocker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchEquipmentLocker
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:52

## Objects

### GrinchEquipmentLocker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchEquipmentLocker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchEquipmentLocker", 
    "absolute_import"
  ]
}

### GrinchEquipmentLocker.DynamicScriptComponent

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

### GrinchEquipmentLocker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface

### GrinchEquipmentLocker.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchEquipmentLocker.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### GrinchEquipmentLocker.GrinchEquipmentLocker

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

- GrinchEquipmentLocker.GrinchEquipmentLocker - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchEquipmentLocker.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchEquipmentLocker.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchEquipmentLocker.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchEquipmentLocker.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchEquipmentLocker.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchEquipmentLocker.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchEquipmentLocker.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchEquipmentLocker.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchEquipmentLocker.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchEquipmentLocker.DynamicScriptComponent._isValid (Runtime property descriptor)