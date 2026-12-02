# LSKafkaVehicleLoggingComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSKafkaVehicleLoggingComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSKafkaVehicleLoggingComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSKafkaVehicleLoggingComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSKafkaVehicleLoggingComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

### LSKafkaVehicleLoggingComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaVehicleLoggingComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Logging and Diagnostics

### LSKafkaVehicleLoggingComponent.LSKafkaVehicleLoggingComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Vehicles

## Relationships

- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSKafkaVehicleLoggingComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSKafkaVehicleLoggingComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSKafkaVehicleLoggingComponent.LSKafkaVehicleLoggingComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)