# LSKafkaLoggingComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSKafkaLoggingComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSKafkaLoggingComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSKafkaLoggingComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSKafkaLoggingComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaLoggingComponent.LSKafkaLoggingComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- LSKafkaLoggingComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaLoggingComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaLoggingComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaLoggingComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaLoggingComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaLoggingComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaLoggingComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaLoggingComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSKafkaLoggingComponent.LSKafkaLoggingComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)