# LSVehicleDeathOnFall

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/LSVehicleDeathOnFall
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleDeathOnFall

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleDeathOnFall.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleDeathOnFall", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDeathOnFall.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### LSVehicleDeathOnFall.LSVehicleDeathOnFall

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

**Additional Topics:** Vehicles

## Relationships

- LSVehicleDeathOnFall.LSVehicleDeathOnFall - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDeathOnFall.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDeathOnFall.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDeathOnFall.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDeathOnFall.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDeathOnFall.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDeathOnFall.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDeathOnFall.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleDeathOnFall.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleDeathOnFall.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleDeathOnFall.DynamicScriptComponent._isValid (Runtime property descriptor)