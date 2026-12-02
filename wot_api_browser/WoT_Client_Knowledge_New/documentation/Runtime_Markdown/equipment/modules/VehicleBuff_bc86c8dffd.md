# VehicleBuff

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VehicleBuff
- **Objects:** 8
- **Updated:** 2026-12-02 10:57:09

## Objects

### VehicleBuff

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VehicleBuff.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "VehicleBuff", 
    "ViewStateComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### VehicleBuff.VehicleBuff

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "view_state_component.ViewStateComponent"
  ]
}

**Additional Topics:** Vehicles

### VehicleBuff.ViewStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_invalidateViewState", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_isActive", 
    "set_timeInterval"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### VehicleBuff.ViewStateComponent._invalidateViewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

**Additional Topics:** User Interface, Entities and Components, Security and Validation, Vehicles

### VehicleBuff.ViewStateComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### VehicleBuff.ViewStateComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

**Additional Topics:** User Interface, Damage and Destruction, Entities and Components, Vehicles

### VehicleBuff.ViewStateComponent.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### VehicleBuff.ViewStateComponent.set_timeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VehicleBuff.ViewStateComponent"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

## Relationships

- VehicleBuff.VehicleBuff - **INHERITS** -> view_state_component.ViewStateComponent (Runtime class __bases__)
- VehicleBuff.ViewStateComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- VehicleBuff.ViewStateComponent - **DECLARES_METHOD** -> VehicleBuff.ViewStateComponent.set_isActive (Runtime class dictionary)
- VehicleBuff.ViewStateComponent - **DECLARES_METHOD** -> VehicleBuff.ViewStateComponent._onAvatarReady (Runtime class dictionary)
- VehicleBuff.ViewStateComponent - **DECLARES_METHOD** -> VehicleBuff.ViewStateComponent._invalidateViewState (Runtime class dictionary)
- VehicleBuff.ViewStateComponent - **DECLARES_METHOD** -> VehicleBuff.ViewStateComponent.onDestroy (Runtime class dictionary)
- VehicleBuff.ViewStateComponent - **DECLARES_METHOD** -> VehicleBuff.ViewStateComponent.set_timeInterval (Runtime class dictionary)