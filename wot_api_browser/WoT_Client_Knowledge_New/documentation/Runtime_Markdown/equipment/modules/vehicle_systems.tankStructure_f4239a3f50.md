# vehicle_systems.tankStructure

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicle_systems.tankStructure
- **Objects:** 45
- **Updated:** 2026-12-02 11:23:22

## Objects

### vehicle_systems.tankStructure

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/tankStructure.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "CRASHED_SKELETON", 
    "CgfTankNodes", 
    "ColliderTypes", 
    "DetachedTurretPartIndexes", 
    "DetachedTurretPartNames", 
    "Math", 
    "ModelStates", 
    "ModelsSetParams", 
    "TankCollisionPartNames", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankRenderMode", 
    "TankSoundObjectsIndexes", 
    "UNDAMAGED_SKELETON", 
    "VehiclePartName", 
    "VehiclePartsTuple", 
    "_logger", 
    "absolute_import", 
    "getCollisionModelsFromDesc", 
    "getCrashedSkeleton", 
    "getPartModelsFromDesc", 
    "getVehicleAABB", 
    "logging", 
    "namedtuple", 
    "selectItemByTankSize", 
    "typing"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.CRASHED_SKELETON

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "chassis", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "hull", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "turret", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "gun", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Animation, Platform and System Integration

### vehicle_systems.tankStructure.CgfTankNodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TANK_ROOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration, XML and Game Configuration

### vehicle_systems.tankStructure.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.DetachedTurretPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration, Turrets and Guns

### vehicle_systems.tankStructure.DetachedTurretPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.DetachedTurretPartIndexes"
}

**Additional Topics:** Vehicles, Platform and System Integration, Turrets and Guns

### vehicle_systems.tankStructure.DetachedTurretPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration, Turrets and Guns

### vehicle_systems.tankStructure.DetachedTurretPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.DetachedTurretPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration, Turrets and Guns

### vehicle_systems.tankStructure.ModelStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModelsSetParams(skin, state, attachments)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelsSetParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelsSetParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.ModelsSetParams.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.ModelsSetParams"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.TankCollisionPartNames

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

### vehicle_systems.tankStructure.TankCollisionPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.TankCollisionPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.TankNodeNames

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

### vehicle_systems.tankStructure.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.TankPartIndexes"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.TankPartNames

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

### vehicle_systems.tankStructure.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.TankPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration, XML and Game Configuration

### vehicle_systems.tankStructure.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.TankPartNames"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.TankRenderMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ARMOR_WIDTH_COLLISION", 
    "CLIENT_COLLISION", 
    "CRASH", 
    "CRASH_COLLISION", 
    "DISABLE", 
    "NORMAL", 
    "OVERLAY_COLLISION", 
    "SERVER_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration, Graphics and Rendering

### vehicle_systems.tankStructure.TankSoundObjectsIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Sound and Audio, Platform and System Integration

### vehicle_systems.tankStructure.UNDAMAGED_SKELETON

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "chassis", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "hull", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "turret", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "gun", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Animation, Damage and Destruction, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "_IDX_TO_NAME", 
    "_NAME_TO_IDX", 
    "getIdx", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartName.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartName"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartName.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartName"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartsTuple

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehiclePartsTuple(chassis, hull, turret, gun)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.tankStructure.VehiclePartsTuple._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartsTuple._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehiclePartsTuple object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartsTuple._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehiclePartsTuple object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartsTuple.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration, Vehicle Physics and Movement

### vehicle_systems.tankStructure.VehiclePartsTuple.gun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration, Turrets and Guns

### vehicle_systems.tankStructure.VehiclePartsTuple.hull

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.VehiclePartsTuple.turret

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.tankStructure.VehiclePartsTuple"
}

**Additional Topics:** Vehicles, Platform and System Integration, Turrets and Guns

### vehicle_systems.tankStructure._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Vehicles, Logging and Diagnostics, Platform and System Integration

### vehicle_systems.tankStructure.getCollisionModelsFromDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.getCrashedSkeleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Animation, Platform and System Integration

### vehicle_systems.tankStructure.getPartModelsFromDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, modelsSetParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Platform and System Integration

### vehicle_systems.tankStructure.getVehicleAABB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collisions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Platform and System Integration

### vehicle_systems.tankStructure.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Platform and System Integration

## Relationships

- vehicle_systems.tankStructure.DetachedTurretPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.DetachedTurretPartNames - **DECLARES_METHOD** -> vehicle_systems.tankStructure.DetachedTurretPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.TankSoundObjectsIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.ModelsSetParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.tankStructure.ModelsSetParams - **DECLARES_METHOD** -> vehicle_systems.tankStructure.ModelsSetParams._make (Runtime class dictionary)
- vehicle_systems.tankStructure.ModelsSetParams - **DECLARES_METHOD** -> vehicle_systems.tankStructure.ModelsSetParams._replace (Runtime class dictionary)
- vehicle_systems.tankStructure.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.ModelsSetParams.state (Runtime property descriptor)
- vehicle_systems.tankStructure.ModelsSetParams - **DECLARES_METHOD** -> vehicle_systems.tankStructure.ModelsSetParams._asdict (Runtime class dictionary)
- vehicle_systems.tankStructure.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.ModelsSetParams.skin (Runtime property descriptor)
- vehicle_systems.tankStructure.ModelsSetParams - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.ModelsSetParams.attachments (Runtime property descriptor)
- vehicle_systems.tankStructure - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.tankStructure.TankCollisionPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankCollisionPartNames - **DECLARES_METHOD** -> vehicle_systems.tankStructure.TankCollisionPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.CgfTankNodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure - **EXPOSES_RUNTIME_INSTANCE** -> vehicle_systems.tankStructure.VehiclePartsTuple (Instance found in module global namespace)
- vehicle_systems.tankStructure.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankPartIndexes - **DECLARES_METHOD** -> vehicle_systems.tankStructure.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.tankStructure.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.VehiclePartsTuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_systems.tankStructure.VehiclePartsTuple._make (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.VehiclePartsTuple.hull (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_systems.tankStructure.VehiclePartsTuple._replace (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.VehiclePartsTuple.chassis (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_METHOD** -> vehicle_systems.tankStructure.VehiclePartsTuple._asdict (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.VehiclePartsTuple.turret (Runtime property descriptor)
- vehicle_systems.tankStructure.VehiclePartsTuple - **DECLARES_PROPERTY** -> vehicle_systems.tankStructure.VehiclePartsTuple.gun (Runtime property descriptor)
- vehicle_systems.tankStructure - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.tankStructure.DetachedTurretPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.DetachedTurretPartIndexes - **DECLARES_METHOD** -> vehicle_systems.tankStructure.DetachedTurretPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.tankStructure - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.tankStructure.ModelStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure - **EXPOSES_RUNTIME_INSTANCE** -> vehicle_systems.tankStructure.VehiclePartsTuple (Instance found in module global namespace)
- vehicle_systems.tankStructure.VehiclePartName - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.VehiclePartName - **DECLARES_METHOD** -> vehicle_systems.tankStructure.VehiclePartName.getName (Runtime class dictionary)
- vehicle_systems.tankStructure.VehiclePartName - **DECLARES_METHOD** -> vehicle_systems.tankStructure.VehiclePartName.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.tankStructure.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.tankStructure.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.tankStructure.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.tankStructure.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.tankStructure.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.tankStructure.TankRenderMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)