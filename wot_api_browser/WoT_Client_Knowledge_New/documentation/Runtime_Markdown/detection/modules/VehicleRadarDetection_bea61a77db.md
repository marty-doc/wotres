# VehicleRadarDetection

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Detection and Visibility
- **Identifier:** REPL://module/VehicleRadarDetection
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleRadarDetection

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleRadarDetection.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleRadarDetection", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### VehicleRadarDetection.DynamicScriptComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### VehicleRadarDetection.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRadarDetection.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRadarDetection.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### VehicleRadarDetection.VehicleRadarDetection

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

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- VehicleRadarDetection.VehicleRadarDetection - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleRadarDetection.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRadarDetection.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRadarDetection.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRadarDetection.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRadarDetection.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRadarDetection.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRadarDetection.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRadarDetection.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleRadarDetection.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRadarDetection.DynamicScriptComponent._isValid (Runtime property descriptor)