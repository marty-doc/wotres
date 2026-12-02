# StoryModeDamageResistsComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/StoryModeDamageResistsComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:06

## Objects

### StoryModeDamageResistsComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/StoryModeDamageResistsComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "StoryModeDamageResistsComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent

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

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeDamageResistsComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeDamageResistsComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, Equipment and Consumables

### StoryModeDamageResistsComponent.StoryModeDamageResistsComponent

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

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- StoryModeDamageResistsComponent.StoryModeDamageResistsComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeDamageResistsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeDamageResistsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeDamageResistsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeDamageResistsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeDamageResistsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeDamageResistsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeDamageResistsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeDamageResistsComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeDamageResistsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)