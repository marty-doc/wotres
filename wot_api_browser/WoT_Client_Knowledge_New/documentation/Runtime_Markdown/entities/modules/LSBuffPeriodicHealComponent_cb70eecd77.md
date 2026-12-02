# LSBuffPeriodicHealComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffPeriodicHealComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:56

## Objects

### LSBuffPeriodicHealComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffPeriodicHealComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffPeriodicHealComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffPeriodicHealComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Timers and Scheduling

### LSBuffPeriodicHealComponent.LSBuffPeriodicHealComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

## Relationships

- LSBuffPeriodicHealComponent.LSBuffPeriodicHealComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffPeriodicHealComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffPeriodicHealComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffPeriodicHealComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffPeriodicHealComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffPeriodicHealComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffPeriodicHealComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffPeriodicHealComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffPeriodicHealComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffPeriodicHealComponent.DynamicScriptComponent._isValid (Runtime property descriptor)