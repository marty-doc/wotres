# vehicle_systems.components.shot_damage_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Damage and Destruction
- **Identifier:** REPL://module/vehicle_systems.components.shot_damage_components
- **Objects:** 15
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.shot_damage_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/shot_damage_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "DamageStickerComponent", 
    "DamageStickerSystem", 
    "Math", 
    "ShotDamageComponent", 
    "TankPartNames", 
    "absolute_import", 
    "registerComponent", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.shot_damage_components.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.DamageStickerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "category", 
    "damageSticker", 
    "domain", 
    "editorTitle", 
    "fadeoutTime", 
    "lodDistance", 
    "offset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.DamageStickerSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "Reactions", 
    "StickerActivated", 
    "StickerDeaactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.DamageStickerSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.shot_damage_components.DamageStickerSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.ShotDamageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.shot_damage_components.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.shot_damage_components.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.shot_damage_components.TankPartNames"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.shot_damage_components.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.shot_damage_components.TankPartNames"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, User Interface

### vehicle_systems.components.shot_damage_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- vehicle_systems.components.shot_damage_components - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- vehicle_systems.components.shot_damage_components.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.shot_damage_components.ComponentProperty.index (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.shot_damage_components.ComponentProperty.name (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty - **DECLARES_METHOD** -> vehicle_systems.components.shot_damage_components.ComponentProperty.applyIndex (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.shot_damage_components.ComponentProperty.ownerName (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.ComponentProperty - **DECLARES_PROPERTY** -> vehicle_systems.components.shot_damage_components.ComponentProperty.metadata (Runtime property descriptor)
- vehicle_systems.components.shot_damage_components.DamageStickerSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.DamageStickerSystem - **DECLARES_METHOD** -> vehicle_systems.components.shot_damage_components.DamageStickerSystem.update (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.DamageStickerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.components.shot_damage_components.ShotDamageComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.shot_damage_components.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.shot_damage_components.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.components.shot_damage_components.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.components.shot_damage_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.shot_damage_components - **IMPORTS** -> Math (Runtime module namespace reference)