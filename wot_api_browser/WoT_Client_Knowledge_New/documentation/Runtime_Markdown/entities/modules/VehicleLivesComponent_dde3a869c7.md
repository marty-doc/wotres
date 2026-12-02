# VehicleLivesComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/VehicleLivesComponent
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleLivesComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleLivesComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleLivesComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent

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

### VehicleLivesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleLivesComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.VehicleLivesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "set_lives"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### VehicleLivesComponent.VehicleLivesComponent.set_lives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleLivesComponent.VehicleLivesComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- VehicleLivesComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleLivesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleLivesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleLivesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleLivesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleLivesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleLivesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleLivesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleLivesComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleLivesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleLivesComponent.VehicleLivesComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleLivesComponent.VehicleLivesComponent - **DECLARES_METHOD** -> VehicleLivesComponent.VehicleLivesComponent.set_lives (Runtime class dictionary)