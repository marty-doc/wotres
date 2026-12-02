# StoryModeModulesImmunityComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/StoryModeModulesImmunityComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:06

## Objects

### StoryModeModulesImmunityComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/StoryModeModulesImmunityComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "StoryModeModulesImmunityComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent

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

### StoryModeModulesImmunityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeModulesImmunityComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### StoryModeModulesImmunityComponent.StoryModeModulesImmunityComponent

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

- StoryModeModulesImmunityComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeModulesImmunityComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeModulesImmunityComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeModulesImmunityComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeModulesImmunityComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeModulesImmunityComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeModulesImmunityComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_METHOD** -> StoryModeModulesImmunityComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeModulesImmunityComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> StoryModeModulesImmunityComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- StoryModeModulesImmunityComponent.StoryModeModulesImmunityComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)