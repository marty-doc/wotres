# AvatarComp7BaseComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarComp7BaseComponent
- **Objects:** 13
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarComp7BaseComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/AvatarComp7BaseComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AvatarComp7BaseComponent", 
    "DynamicScriptComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.AvatarComp7BaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "chooseVehicleForBan", 
    "confirmBanVehicle"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.AvatarComp7BaseComponent.chooseVehicleForBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarComp7BaseComponent.AvatarComp7BaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AvatarComp7BaseComponent.AvatarComp7BaseComponent.confirmBanVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarComp7BaseComponent.AvatarComp7BaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### AvatarComp7BaseComponent.DynamicScriptComponent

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

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### AvatarComp7BaseComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarComp7BaseComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

## Relationships

- AvatarComp7BaseComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarComp7BaseComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarComp7BaseComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarComp7BaseComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarComp7BaseComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarComp7BaseComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarComp7BaseComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_METHOD** -> AvatarComp7BaseComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- AvatarComp7BaseComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> AvatarComp7BaseComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- AvatarComp7BaseComponent.AvatarComp7BaseComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- AvatarComp7BaseComponent.AvatarComp7BaseComponent - **DECLARES_METHOD** -> AvatarComp7BaseComponent.AvatarComp7BaseComponent.confirmBanVehicle (Runtime class dictionary)
- AvatarComp7BaseComponent.AvatarComp7BaseComponent - **DECLARES_METHOD** -> AvatarComp7BaseComponent.AvatarComp7BaseComponent.chooseVehicleForBan (Runtime class dictionary)