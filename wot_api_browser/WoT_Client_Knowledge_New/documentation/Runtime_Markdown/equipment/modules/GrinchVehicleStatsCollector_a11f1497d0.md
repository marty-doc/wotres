# GrinchVehicleStatsCollector

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GrinchVehicleStatsCollector
- **Objects:** 11
- **Updated:** 2026-12-02 10:56:53

## Objects

### GrinchVehicleStatsCollector

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/GrinchVehicleStatsCollector.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "GrinchVehicleStatsCollector", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent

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

### GrinchVehicleStatsCollector.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVehicleStatsCollector.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### GrinchVehicleStatsCollector.GrinchVehicleStatsCollector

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

- GrinchVehicleStatsCollector.GrinchVehicleStatsCollector - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehicleStatsCollector.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehicleStatsCollector.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehicleStatsCollector.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehicleStatsCollector.DynamicScriptComponent.spaceID (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehicleStatsCollector.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehicleStatsCollector.DynamicScriptComponent.keyName (Runtime property descriptor)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_METHOD** -> GrinchVehicleStatsCollector.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- GrinchVehicleStatsCollector.DynamicScriptComponent - **DECLARES_PROPERTY** -> GrinchVehicleStatsCollector.DynamicScriptComponent._isValid (Runtime property descriptor)