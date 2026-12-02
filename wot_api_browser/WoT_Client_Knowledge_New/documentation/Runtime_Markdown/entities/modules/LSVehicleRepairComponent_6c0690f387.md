# LSVehicleRepairComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/LSVehicleRepairComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:58

## Objects

### LSVehicleRepairComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSVehicleRepairComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSVehicleRepairComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent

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

### LSVehicleRepairComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleRepairComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### LSVehicleRepairComponent.LSVehicleRepairComponent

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

- LSVehicleRepairComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleRepairComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleRepairComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleRepairComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleRepairComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleRepairComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleRepairComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSVehicleRepairComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleRepairComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSVehicleRepairComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleRepairComponent.LSVehicleRepairComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)