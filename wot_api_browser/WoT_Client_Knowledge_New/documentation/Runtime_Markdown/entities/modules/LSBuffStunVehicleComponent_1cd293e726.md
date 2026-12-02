# LSBuffStunVehicleComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSBuffStunVehicleComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:57

## Objects

### LSBuffStunVehicleComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSBuffStunVehicleComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSBuffStunVehicleComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent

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

### LSBuffStunVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffStunVehicleComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### LSBuffStunVehicleComponent.LSBuffStunVehicleComponent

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

- LSBuffStunVehicleComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffStunVehicleComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffStunVehicleComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffStunVehicleComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffStunVehicleComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffStunVehicleComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffStunVehicleComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSBuffStunVehicleComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffStunVehicleComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSBuffStunVehicleComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffStunVehicleComponent.LSBuffStunVehicleComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)