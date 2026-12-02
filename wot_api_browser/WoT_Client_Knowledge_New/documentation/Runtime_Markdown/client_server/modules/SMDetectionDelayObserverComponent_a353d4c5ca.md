# SMDetectionDelayObserverComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/SMDetectionDelayObserverComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMDetectionDelayObserverComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMDetectionDelayObserverComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMDetectionDelayObserverComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent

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

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Detection and Visibility, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Detection and Visibility, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Detection and Visibility, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Detection and Visibility, Entities and Components, Equipment and Consumables

### SMDetectionDelayObserverComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### SMDetectionDelayObserverComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMDetectionDelayObserverComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Detection and Visibility, Entities and Components, Equipment and Consumables

### SMDetectionDelayObserverComponent.SMDetectionDelayObserverComponent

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

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- SMDetectionDelayObserverComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObserverComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObserverComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObserverComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObserverComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObserverComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObserverComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMDetectionDelayObserverComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMDetectionDelayObserverComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMDetectionDelayObserverComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- SMDetectionDelayObserverComponent.SMDetectionDelayObserverComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)