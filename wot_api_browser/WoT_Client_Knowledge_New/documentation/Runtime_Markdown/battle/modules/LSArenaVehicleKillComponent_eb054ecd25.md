# LSArenaVehicleKillComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/LSArenaVehicleKillComponent
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:55

## Objects

### LSArenaVehicleKillComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/LSArenaVehicleKillComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSArenaVehicleKillComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent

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

### LSArenaVehicleKillComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### LSArenaVehicleKillComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### LSArenaVehicleKillComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaVehicleKillComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### LSArenaVehicleKillComponent.LSArenaVehicleKillComponent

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

## Relationships

- LSArenaVehicleKillComponent.LSArenaVehicleKillComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaVehicleKillComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaVehicleKillComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaVehicleKillComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaVehicleKillComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaVehicleKillComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaVehicleKillComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_METHOD** -> LSArenaVehicleKillComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaVehicleKillComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> LSArenaVehicleKillComponent.DynamicScriptComponent._isValid (Runtime property descriptor)