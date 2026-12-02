# StoryModeAvatarComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/StoryModeAvatarComponent
- **Objects:** 16
- **Updated:** 2026-12-02 10:57:06

## Objects

### StoryModeAvatarComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/StoryModeAvatarComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Event", 
    "ScriptComponent", 
    "StoryModeAvatarComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### StoryModeAvatarComponent.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### StoryModeAvatarComponent.ScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "REQUIRED_BONUS_CAP", 
    "_ScriptComponent__checkBonusCaps", 
    "_ScriptComponent__onAvatarReady", 
    "_ScriptComponent__sessionProvider", 
    "_isAvatarReady", 
    "_onAvatarReady", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.StaticScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.ScriptComponent._ScriptComponent__checkBonusCaps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.ScriptComponent._ScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.ScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.ScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.ScriptComponent.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.ScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.ScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.StoryModeAvatarComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "checkPositionForEquipment", 
    "onPositionValidChanged", 
    "onSMAbilityWrongPoint", 
    "set_isPositionValid", 
    "set_wrongApplicationPoint"
  ], 
  "bases": [
    "script_component.ScriptComponent.ScriptComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.StoryModeAvatarComponent.checkPositionForEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentId, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.StoryModeAvatarComponent.onPositionValidChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.StoryModeAvatarComponent.onSMAbilityWrongPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.StoryModeAvatarComponent.set_isPositionValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### StoryModeAvatarComponent.StoryModeAvatarComponent.set_wrongApplicationPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StoryModeAvatarComponent.StoryModeAvatarComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- StoryModeAvatarComponent.StoryModeAvatarComponent - **INHERITS** -> script_component.ScriptComponent.ScriptComponent (Runtime class __bases__)
- StoryModeAvatarComponent.StoryModeAvatarComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.StoryModeAvatarComponent.onSMAbilityWrongPoint (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.StoryModeAvatarComponent.set_wrongApplicationPoint (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.StoryModeAvatarComponent.onPositionValidChanged (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.StoryModeAvatarComponent.checkPositionForEquipment (Runtime class dictionary)
- StoryModeAvatarComponent.StoryModeAvatarComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.StoryModeAvatarComponent.set_isPositionValid (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent - **INHERITS** -> BigWorld.StaticScriptComponent (Runtime class __bases__)
- StoryModeAvatarComponent.ScriptComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.ScriptComponent._onAvatarReady (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent - **DECLARES_PROPERTY** -> StoryModeAvatarComponent.ScriptComponent._isAvatarReady (Runtime property descriptor)
- StoryModeAvatarComponent.ScriptComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.ScriptComponent.onEnterWorld (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.ScriptComponent._ScriptComponent__checkBonusCaps (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.ScriptComponent.onLeaveWorld (Runtime class dictionary)
- StoryModeAvatarComponent.ScriptComponent - **DECLARES_METHOD** -> StoryModeAvatarComponent.ScriptComponent._ScriptComponent__onAvatarReady (Runtime class dictionary)
- StoryModeAvatarComponent.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- StoryModeAvatarComponent.Event - **DECLARES_METHOD** -> StoryModeAvatarComponent.Event.clear (Runtime class dictionary)