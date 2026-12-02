# SMSound3DObjectComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Sound and Audio
- **Identifier:** REPL://module/SMSound3DObjectComponent
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:04

## Objects

### SMSound3DObjectComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMSound3DObjectComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMSound3DObjectComponent", 
    "SoundGroups", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent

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

### SMSound3DObjectComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.SMSound3DObjectComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SOUND_OBJ_NAME_PATTERN", 
    "onDestroy", 
    "soundObject"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.SMSound3DObjectComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMSound3DObjectComponent.SMSound3DObjectComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### SMSound3DObjectComponent.SMSound3DObjectComponent.soundObject

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMSound3DObjectComponent.SMSound3DObjectComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- SMSound3DObjectComponent.SMSound3DObjectComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DObjectComponent.SMSound3DObjectComponent - **DECLARES_METHOD** -> SMSound3DObjectComponent.SMSound3DObjectComponent.onDestroy (Runtime class dictionary)
- SMSound3DObjectComponent.SMSound3DObjectComponent - **DECLARES_PROPERTY** -> SMSound3DObjectComponent.SMSound3DObjectComponent.soundObject (Runtime property descriptor)
- SMSound3DObjectComponent - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- SMSound3DObjectComponent - **IMPORTS** -> typing (Runtime module namespace reference)
- SMSound3DObjectComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMSound3DObjectComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMSound3DObjectComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMSound3DObjectComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMSound3DObjectComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMSound3DObjectComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMSound3DObjectComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMSound3DObjectComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMSound3DObjectComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMSound3DObjectComponent.DynamicScriptComponent._isValid (Runtime property descriptor)