# GrinchVehiclePlanRunner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchVehiclePlanRunner
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchVehiclePlanRunner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchVehiclePlanRunner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchVehiclePlanRunner", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent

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

### GrinchVehiclePlanRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehiclePlanRunner.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### GrinchVehiclePlanRunner.GrinchVehiclePlanRunner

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

- GrinchVehiclePlanRunner.GrinchVehiclePlanRunner - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehiclePlanRunner.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehiclePlanRunner.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehiclePlanRunner.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehiclePlanRunner.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehiclePlanRunner.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehiclePlanRunner.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehiclePlanRunner.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchVehiclePlanRunner.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehiclePlanRunner.DynamicScriptComponent._isValid (Runtime property descriptor)