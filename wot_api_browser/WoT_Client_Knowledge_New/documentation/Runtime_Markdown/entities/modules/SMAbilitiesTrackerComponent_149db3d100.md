# SMAbilitiesTrackerComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/SMAbilitiesTrackerComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:03

## Objects

### SMAbilitiesTrackerComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/SMAbilitiesTrackerComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "SMAbilitiesTrackerComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SMAbilitiesTrackerComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicle Physics and Movement

### SMAbilitiesTrackerComponent.SMAbilitiesTrackerComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

## Relationships

- SMAbilitiesTrackerComponent.SMAbilitiesTrackerComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesTrackerComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesTrackerComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesTrackerComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesTrackerComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesTrackerComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesTrackerComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_METHOD** -> SMAbilitiesTrackerComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SMAbilitiesTrackerComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> SMAbilitiesTrackerComponent.DynamicScriptComponent._isValid (Runtime property descriptor)