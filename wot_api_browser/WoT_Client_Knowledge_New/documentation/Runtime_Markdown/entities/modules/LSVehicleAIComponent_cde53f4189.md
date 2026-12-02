# LSVehicleAIComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleAIComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSVehicleAIComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleAIComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleAIComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleAIComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### LSVehicleAIComponent.LSVehicleAIComponent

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSVehicleAIComponent.LSVehicleAIComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleAIComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleAIComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleAIComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleAIComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleAIComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleAIComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleAIComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleAIComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleAIComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleAIComponent.DynamicScriptComponent._isValid (Runtime property descriptor)