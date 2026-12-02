# VehicleFamiliar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehicleFamiliar
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleFamiliar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleFamiliar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleFamiliar", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### VehicleFamiliar.DynamicScriptComponent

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

### VehicleFamiliar.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleFamiliar.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleFamiliar.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### VehicleFamiliar.VehicleFamiliar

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

- VehicleFamiliar.VehicleFamiliar - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleFamiliar.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleFamiliar.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleFamiliar.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleFamiliar.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleFamiliar.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleFamiliar.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleFamiliar.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleFamiliar.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleFamiliar.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleFamiliar.DynamicScriptComponent._isValid (Runtime property descriptor)