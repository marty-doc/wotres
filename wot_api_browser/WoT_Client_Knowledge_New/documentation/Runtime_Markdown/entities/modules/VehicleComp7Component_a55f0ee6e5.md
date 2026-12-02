# VehicleComp7Component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleComp7Component
- **Objects:** 11
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleComp7Component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/VehicleComp7Component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleComp7Component", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent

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

### VehicleComp7Component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleComp7Component.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### VehicleComp7Component.VehicleComp7Component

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

- VehicleComp7Component.VehicleComp7Component - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleComp7Component.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleComp7Component.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleComp7Component.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleComp7Component.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleComp7Component.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleComp7Component.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleComp7Component.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleComp7Component.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleComp7Component.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleComp7Component.DynamicScriptComponent._isValid (Runtime property descriptor)