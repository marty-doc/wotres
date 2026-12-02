# VehicleCircle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehicleCircle
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleCircle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleCircle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleCircle", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### VehicleCircle.DynamicScriptComponent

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

### VehicleCircle.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleCircle.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleCircle.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### VehicleCircle.VehicleCircle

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

- VehicleCircle.VehicleCircle - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleCircle.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleCircle.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleCircle.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleCircle.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleCircle.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleCircle.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleCircle.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleCircle.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleCircle.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleCircle.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleCircle.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleCircle.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleCircle.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleCircle.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleCircle.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleCircle.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleCircle.DynamicScriptComponent._isValid (Runtime property descriptor)