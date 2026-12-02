# PoiVehicleComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/PoiVehicleComponent
- **Objects:** 8
- **Updated:** 2026-12-02 10:57:01

## Objects

### PoiVehicleComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/PoiVehicleComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "PoiBaseComponent", 
    "PoiVehicleComponent", 
    "PoiVehicleStateComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiBaseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_POI_GO_NAME", 
    "_PoiBaseComponent__getPoiGameObject", 
    "_PoiBaseComponent__sessionProvider", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiVehicleComponent.PoiBaseComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiBaseComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiVehicleComponent.PoiBaseComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiVehicleComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "PoiBaseComponent.PoiBaseComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiVehicleComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiVehicleComponent.PoiVehicleComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiVehicleComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "PoiVehicleComponent.PoiVehicleComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Vehicles

### PoiVehicleComponent.PoiVehicleStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- PoiVehicleComponent.PoiVehicleComponent - **INHERITS** -> PoiBaseComponent.PoiBaseComponent (Runtime class __bases__)
- PoiVehicleComponent.PoiVehicleComponent - **DECLARES_METHOD** -> PoiVehicleComponent.PoiVehicleComponent._onAvatarReady (Runtime class dictionary)
- PoiVehicleComponent.PoiVehicleComponent - **DECLARES_METHOD** -> PoiVehicleComponent.PoiVehicleComponent.onDestroy (Runtime class dictionary)
- PoiVehicleComponent.PoiVehicleStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- PoiVehicleComponent.PoiBaseComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiVehicleComponent.PoiBaseComponent - **DECLARES_METHOD** -> PoiVehicleComponent.PoiBaseComponent._PoiBaseComponent__getPoiGameObject (Runtime class dictionary)
- PoiVehicleComponent.PoiBaseComponent - **DECLARES_METHOD** -> PoiVehicleComponent.PoiBaseComponent.onDestroy (Runtime class dictionary)
- PoiVehicleComponent - **IMPORTS** -> CGF (Runtime module namespace reference)