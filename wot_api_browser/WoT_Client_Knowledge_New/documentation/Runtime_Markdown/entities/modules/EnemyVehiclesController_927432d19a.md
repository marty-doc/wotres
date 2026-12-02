# EnemyVehiclesController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/EnemyVehiclesController
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:50

## Objects

### EnemyVehiclesController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/EnemyVehiclesController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "EnemyVehiclesController", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### EnemyVehiclesController.DynamicScriptComponent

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

### EnemyVehiclesController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### EnemyVehiclesController.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

### EnemyVehiclesController.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### EnemyVehiclesController.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### EnemyVehiclesController.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### EnemyVehiclesController.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "EnemyVehiclesController.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### EnemyVehiclesController.EnemyVehiclesController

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

- EnemyVehiclesController.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_METHOD** -> EnemyVehiclesController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_METHOD** -> EnemyVehiclesController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_PROPERTY** -> EnemyVehiclesController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_PROPERTY** -> EnemyVehiclesController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_METHOD** -> EnemyVehiclesController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_PROPERTY** -> EnemyVehiclesController.DynamicScriptComponent.keyName (Runtime property descriptor)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_METHOD** -> EnemyVehiclesController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- EnemyVehiclesController.DynamicScriptComponent - **DECLARES_PROPERTY** -> EnemyVehiclesController.DynamicScriptComponent._isValid (Runtime property descriptor)
- EnemyVehiclesController.EnemyVehiclesController - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)