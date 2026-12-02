# vehicle_systems.vehicle_composition

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_systems.vehicle_composition
- **Objects:** 30
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicle_systems.vehicle_composition

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/vehicle_composition.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ATTACHMENT_TYPE_TO_SLOT", 
    "AttachmentType", 
    "BigWorld", 
    "CGF", 
    "Compound", 
    "DESTROYED_VEHICLE_PART_TO_SLOT", 
    "EntitySync", 
    "ExtraSlotsMapItem", 
    "HANGER_POSTFIX", 
    "IS_UE_EDITOR", 
    "Math", 
    "PrefabsMapItem", 
    "TankCollisionPartNames", 
    "TankNodeNames", 
    "TankPartNames", 
    "VEHICLE_PART_TO_SLOT", 
    "VehicleAppearanceComponent", 
    "VehicleSlots", 
    "_DETACHED_TURRET_SLOTS_MAP", 
    "_VEHICLE_SLOTS_MAP", 
    "_getSlotTransform", 
    "absolute_import", 
    "component_constants", 
    "createDetachedTurretComposition", 
    "createVehicleComposition", 
    "enum", 
    "findParentVehicle", 
    "findParentVehicleAppearance", 
    "getCompositionSlotUuid", 
    "getExtraSlotMap", 
    "getObjectSlots", 
    "isPlayerAccount", 
    "math_utils", 
    "removeComposition", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.AttachmentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "GUN_LEFT", 
    "GUN_MANTLET", 
    "GUN_RIGHT", 
    "GUN_SLOTS", 
    "GUN_STATIC", 
    "TURRET", 
    "UNIVERSAL", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "parentSlotName", 
    "slotName", 
    "transform"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem.parentSlotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.ExtraSlotsMapItem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem.slotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.ExtraSlotsMapItem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.ExtraSlotsMapItem.transform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.ExtraSlotsMapItem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.HANGER_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_hanger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.PrefabsMapItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "path", 
    "slot"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.PrefabsMapItem.path

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.PrefabsMapItem"
}

**Additional Topics:** File System and Packages, Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.PrefabsMapItem.slot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.vehicle_composition.PrefabsMapItem"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.TankCollisionPartNames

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
    "WHEEL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.vehicle_composition.TankCollisionPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.vehicle_composition.TankCollisionPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.vehicle_composition.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration, XML and Game Configuration

### vehicle_systems.vehicle_composition.TankPartNames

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

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.vehicle_composition.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.vehicle_composition.TankPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration, XML and Game Configuration

### vehicle_systems.vehicle_composition.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.vehicle_composition.TankPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.vehicle_composition.VehicleAppearanceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, User Interface

### vehicle_systems.vehicle_composition.VehicleSlots

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.VehicleSlots._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.vehicle_composition.VehicleSlots"
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition._getSlotTransform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scale, rotation, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.createDetachedTurretComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Turrets and Guns, Vehicles

### vehicle_systems.vehicle_composition.createVehicleComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.findParentVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.findParentVehicleAppearance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObject)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Customization, Platform and System Integration

### vehicle_systems.vehicle_composition.getCompositionSlotUuid

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameObject, slotName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.getExtraSlotMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDesc, appearance)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.getObjectSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

### vehicle_systems.vehicle_composition.removeComposition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.vehicle_composition.PrefabsMapItem - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.PrefabsMapItem - **DECLARES_PROPERTY** -> vehicle_systems.vehicle_composition.PrefabsMapItem.slot (Runtime property descriptor)
- vehicle_systems.vehicle_composition.PrefabsMapItem - **DECLARES_PROPERTY** -> vehicle_systems.vehicle_composition.PrefabsMapItem.path (Runtime property descriptor)
- vehicle_systems.vehicle_composition.TankCollisionPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.TankCollisionPartNames - **DECLARES_METHOD** -> vehicle_systems.vehicle_composition.TankCollisionPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.vehicle_composition - **IMPORTS** -> enum (Runtime module namespace reference)
- vehicle_systems.vehicle_composition - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- vehicle_systems.vehicle_composition - **IMPORTS** -> EntitySync (Runtime module namespace reference)
- vehicle_systems.vehicle_composition.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.vehicle_composition.AttachmentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem - **DECLARES_PROPERTY** -> vehicle_systems.vehicle_composition.ExtraSlotsMapItem.parentSlotName (Runtime property descriptor)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem - **DECLARES_PROPERTY** -> vehicle_systems.vehicle_composition.ExtraSlotsMapItem.slotName (Runtime property descriptor)
- vehicle_systems.vehicle_composition.ExtraSlotsMapItem - **DECLARES_PROPERTY** -> vehicle_systems.vehicle_composition.ExtraSlotsMapItem.transform (Runtime property descriptor)
- vehicle_systems.vehicle_composition - **IMPORTS** -> math_utils (Runtime module namespace reference)
- vehicle_systems.vehicle_composition - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.vehicle_composition.VehicleAppearanceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.VehicleSlots - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicle_systems.vehicle_composition.VehicleSlots - **DECLARES_METHOD** -> vehicle_systems.vehicle_composition.VehicleSlots._member_type_ (Runtime class dictionary)
- vehicle_systems.vehicle_composition - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.vehicle_composition.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_composition.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.vehicle_composition.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.vehicle_composition.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.vehicle_composition.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.vehicle_composition - **IMPORTS** -> Compound (Runtime module namespace reference)
- vehicle_systems.vehicle_composition - **IMPORTS** -> BigWorld (Runtime module namespace reference)