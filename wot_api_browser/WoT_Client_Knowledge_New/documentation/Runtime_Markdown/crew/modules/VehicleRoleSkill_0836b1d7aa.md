# VehicleRoleSkill

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/VehicleRoleSkill
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:10

## Objects

### VehicleRoleSkill

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/VehicleRoleSkill.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "VehicleRoleSkill", 
    "absolute_import", 
    "fixed_dict"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### VehicleRoleSkill.DynamicScriptComponent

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

### VehicleRoleSkill.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRoleSkill.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRoleSkill.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRoleSkill.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRoleSkill.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRoleSkill.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### VehicleRoleSkill.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### VehicleRoleSkill.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleRoleSkill.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### VehicleRoleSkill.VehicleRoleSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleRoleSkill__updateRoleEquipmentState", 
    "_onAvatarReady", 
    "set_roleEquipmentState"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### VehicleRoleSkill.VehicleRoleSkill._VehicleRoleSkill__updateRoleEquipmentState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.VehicleRoleSkill"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### VehicleRoleSkill.VehicleRoleSkill._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.VehicleRoleSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### VehicleRoleSkill.VehicleRoleSkill.set_roleEquipmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleRoleSkill.VehicleRoleSkill"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- VehicleRoleSkill.VehicleRoleSkill - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleRoleSkill.VehicleRoleSkill - **DECLARES_METHOD** -> VehicleRoleSkill.VehicleRoleSkill.set_roleEquipmentState (Runtime class dictionary)
- VehicleRoleSkill.VehicleRoleSkill - **DECLARES_METHOD** -> VehicleRoleSkill.VehicleRoleSkill._onAvatarReady (Runtime class dictionary)
- VehicleRoleSkill.VehicleRoleSkill - **DECLARES_METHOD** -> VehicleRoleSkill.VehicleRoleSkill._VehicleRoleSkill__updateRoleEquipmentState (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRoleSkill.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRoleSkill.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRoleSkill.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRoleSkill.DynamicScriptComponent.spaceID (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRoleSkill.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRoleSkill.DynamicScriptComponent.keyName (Runtime property descriptor)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_METHOD** -> VehicleRoleSkill.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- VehicleRoleSkill.DynamicScriptComponent - **DECLARES_PROPERTY** -> VehicleRoleSkill.DynamicScriptComponent._isValid (Runtime property descriptor)
- VehicleRoleSkill - **IMPORTS** -> helpers.fixed_dict (Runtime module namespace reference)