# vehicle_systems.model_assembler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicle_systems.model_assembler
- **Objects:** 101
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.model_assembler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/model_assembler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 92, 
  "attribute_names": [
    "AttachmentLogic", 
    "BigWorld", 
    "CGF", 
    "DEFAULT_MAX_LOD_PRIORITY", 
    "DecalMap", 
    "GenericComponents", 
    "HullAimingController", 
    "IS_DEVELOPMENT", 
    "IS_UE_EDITOR", 
    "Math", 
    "SoftException", 
    "SplineTracks", 
    "TankCollisionPartNames", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TankRenderMode", 
    "VehicleDamageState", 
    "Vehicular", 
    "WWISE", 
    "_AREA_LOD_FOR_NONSIMPLE_TRACKS", 
    "_DEFAULT_LOD_INDEX", 
    "_INFINITY", 
    "_PHYSICAL_TRACKS_LOD_SETTINGS", 
    "_PHYSICAL_TRACKS_MAX_COUNT", 
    "_PHYSICAL_TRACKS_MAX_DISTANCE", 
    "_ROOT_NODE_NAME", 
    "_SPLINE_TRACKS_MAX_COUNT", 
    "_WHEEL_TO_TRACE_RATIO", 
    "_createNameListByTemplate", 
    "_logger", 
    "absolute_import", 
    "assembleBurnoutProcessor", 
    "assembleCollisionObstaclesCollector", 
    "assembleCustomLogicComponents", 
    "assembleDrivetrain", 
    "assembleGunLinkedNodesAnimator", 
    "assembleHullAimingController", 
    "assembleLeveredSuspensionIfNeed", 
    "assemblePhysicalTracks", 
    "assembleSimpleTracks", 
    "assembleSizePhysicalTrack", 
    "assembleSplineTracks", 
    "assembleSuspensionIfNeed", 
    "assembleSuspensionSound", 
    "assembleTerrainMatKindSensor", 
    "assembleTessellationCollisionSensor", 
    "assembleTracks", 
    "assembleTracksContext", 
    "assembleVehicleAudition", 
    "assembleVehicleTraces", 
    "assembleWaterSensor", 
    "attachModels", 
    "collisionIdxToTrackPairIdx", 
    "component_constants", 
    "createGeneralWheelsAnimator", 
    "createTankWheelsAnimator", 
    "createTrackNodesAnimator", 
    "createVehicleFilter", 
    "createWheelsAnimator", 
    "division", 
    "getCollisionModelsFromDesc", 
    "getPartModelsFromDesc", 
    "loadAppearancePrefab", 
    "logging", 
    "material_kinds", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "prepareCollisionAssembler", 
    "prepareCompoundAssembler", 
    "range", 
    "setLodSettings", 
    "setupCollisions", 
    "setupSplineTracks", 
    "setupTracksFashion", 
    "shared_components", 
    "trackPairIdxToCollisionIdx", 
    "typing", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.AttachmentLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "FLAGS", 
    "FLAG_ANIMATION", 
    "FLAG_PART", 
    "PREFAB", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.DEFAULT_MAX_LOD_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.HullAimingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.HullAimingController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.HullAimingController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### vehicle_systems.model_assembler.HullAimingController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.HullAimingController.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleFilter, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.HullAimingController"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.SplineTracks

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SplineTracks(left, right)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "left", 
    "right"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.SplineTracks._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.SplineTracks._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SplineTracks object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.SplineTracks._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SplineTracks object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.SplineTracks.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.SplineTracks.right

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.SplineTracks"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.TankCollisionPartNames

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.TankCollisionPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.TankCollisionPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.TankNodeNames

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, XML and Game Configuration

### vehicle_systems.model_assembler.TankPartIndexes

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.TankPartIndexes"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.TankPartNames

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, XML and Game Configuration

### vehicle_systems.model_assembler.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.TankPartNames"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.TankRenderMode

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

**Additional Topics:** Vehicles, Equipment and Consumables, Platform and System Integration, Graphics and Rendering

### vehicle_systems.model_assembler.VehicleDamageState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "MODEL_STATE_NAMES", 
    "_VehicleDamageState__healthToStateMap", 
    "_VehicleDamageState__stateToModelEffectsMap", 
    "effect", 
    "getState", 
    "getStateParams", 
    "isAlive", 
    "isCrewActive", 
    "isCrewDeath", 
    "isCurrentModelDamaged", 
    "isCurrentModelExploded", 
    "isCurrentModelUndamaged", 
    "isDamagedModel", 
    "isExplodedModel", 
    "isSubmersionDeath", 
    "isUndamagedModel", 
    "modelState", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.effect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.VehicleDamageState.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (health, isCrewActive, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.getStateParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isCrewActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.VehicleDamageState.isCrewDeath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelDamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelExploded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelUndamaged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isDamagedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isExplodedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isSubmersionDeath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.isUndamagedModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.VehicleDamageState.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, health, isCrewActive, isUnderWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.VehicleDamageState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler._AREA_LOD_FOR_NONSIMPLE_TRACKS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler._DEFAULT_LOD_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler._INFINITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler._PHYSICAL_TRACKS_LOD_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "maxLodDistance", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "maxPriority", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.components.shared_components.LodSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, Vehicles

### vehicle_systems.model_assembler._PHYSICAL_TRACKS_MAX_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler._PHYSICAL_TRACKS_MAX_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler._ROOT_NODE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

V

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, XML and Game Configuration

### vehicle_systems.model_assembler._SPLINE_TRACKS_MAX_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler._WHEEL_TO_TRACE_RATIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.75

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler._createNameListByTemplate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (startIndex, template, count)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleBurnoutProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, cgfQueue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Equipment and Consumables, Vehicles

### vehicle_systems.model_assembler.assembleCollisionObstaclesCollector

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, desc, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleCustomLogicComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, typeDescriptor, attachments, modelAnimators, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.model_assembler.assembleDrivetrain

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, isPlayerVehicle, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleGunLinkedNodesAnimator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleHullAimingController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.assembleLeveredSuspensionIfNeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, tessellationCollisionSensor, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assemblePhysicalTracks

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assembleSimpleTracks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, appearance, tracks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assembleSizePhysicalTrack

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assembleSplineTracks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, appearance, splineTracksImpl, tracks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assembleSuspensionIfNeed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, collisionObstaclesCollector, tessellationCollisionSensor, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assembleSuspensionSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, isPlayer, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleTerrainMatKindSensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleTessellationCollisionSensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleTracks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceRefs, vehicleDesc, appearance, splineTracksImpl, instantWarmup, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.assembleTracksContext

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, appearance, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleVehicleAudition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isPlayer, appearance, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleVehicleTraces

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, vehicleFilter, wheelsAnimator, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.assembleWaterSensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, appearance, spaceID, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.attachModels

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.collisionIdxToTrackPairIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collisionIdx, typeDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.createGeneralWheelsAnimator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, colliderType, typeDescriptor, wheelsState, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.createTankWheelsAnimator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, typeDescriptor, splineTracks, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Animation, Equipment and Consumables, Platform and System Integration

### vehicle_systems.model_assembler.createTrackNodesAnimator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, typeDescriptor, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.createVehicleFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescriptor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.createWheelsAnimator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, colliderType, typeDescriptor, wheelsState, splineTracks, queue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.getCollisionModelsFromDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.getPartModelsFromDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, modelsSetParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.loadAppearancePrefab

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.prepareCollisionAssembler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, isTurretDetached, worldID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.prepareCompoundAssembler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.model_assembler.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.model_assembler.range"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.setLodSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (appearance, component)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, Vehicles

### vehicle_systems.model_assembler.setupCollisions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, collisions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### vehicle_systems.model_assembler.setupSplineTracks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fashion, vDesc, chassisModel, prereqs, modelsSet)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.setupTracksFashion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, fashion)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.trackPairIdxToCollisionIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (trackPairIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles, Vehicle Physics and Movement

### vehicle_systems.model_assembler.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.model_assembler.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler - **IMPORTS** -> WWISE (Runtime module namespace reference)
- vehicle_systems.model_assembler.TankCollisionPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankCollisionPartNames - **DECLARES_METHOD** -> vehicle_systems.model_assembler.TankCollisionPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.model_assembler - **IMPORTS** -> helpers.DecalMap (Runtime module namespace reference)
- vehicle_systems.model_assembler.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.model_assembler - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.model_assembler - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.model_assembler - **IMPORTS** -> items.components.shared_components (Runtime module namespace reference)
- vehicle_systems.model_assembler.HullAimingController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.model_assembler.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.model_assembler.HullAimingController.destroy (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.model_assembler.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.model_assembler.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.model_assembler.HullAimingController.setData (Runtime class dictionary)
- vehicle_systems.model_assembler - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- vehicle_systems.model_assembler.AttachmentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler - **IMPORTS** -> math (Runtime module namespace reference)
- vehicle_systems.model_assembler.TankRenderMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.SplineTracks - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.model_assembler.SplineTracks - **DECLARES_METHOD** -> vehicle_systems.model_assembler.SplineTracks._make (Runtime class dictionary)
- vehicle_systems.model_assembler.SplineTracks - **DECLARES_METHOD** -> vehicle_systems.model_assembler.SplineTracks._replace (Runtime class dictionary)
- vehicle_systems.model_assembler.SplineTracks - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.SplineTracks.right (Runtime property descriptor)
- vehicle_systems.model_assembler.SplineTracks - **DECLARES_METHOD** -> vehicle_systems.model_assembler.SplineTracks._asdict (Runtime class dictionary)
- vehicle_systems.model_assembler.SplineTracks - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.SplineTracks.left (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.modelState (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_METHOD** -> vehicle_systems.model_assembler.VehicleDamageState.getState (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isAlive (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_METHOD** -> vehicle_systems.model_assembler.VehicleDamageState.isDamagedModel (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_METHOD** -> vehicle_systems.model_assembler.VehicleDamageState.update (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.effect (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelUndamaged (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_METHOD** -> vehicle_systems.model_assembler.VehicleDamageState.getStateParams (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isSubmersionDeath (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelExploded (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_METHOD** -> vehicle_systems.model_assembler.VehicleDamageState.isUndamagedModel (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isCrewDeath (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.state (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isCrewActive (Runtime property descriptor)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_METHOD** -> vehicle_systems.model_assembler.VehicleDamageState.isExplodedModel (Runtime class dictionary)
- vehicle_systems.model_assembler.VehicleDamageState - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.VehicleDamageState.isCurrentModelDamaged (Runtime property descriptor)
- vehicle_systems.model_assembler - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.model_assembler - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicle_systems.model_assembler - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- vehicle_systems.model_assembler - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- vehicle_systems.model_assembler.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankPartIndexes - **DECLARES_METHOD** -> vehicle_systems.model_assembler.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.model_assembler - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- vehicle_systems.model_assembler.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- vehicle_systems.model_assembler - **EXPOSES_RUNTIME_INSTANCE** -> items.components.shared_components.LodSettings (Instance found in module global namespace)
- vehicle_systems.model_assembler - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.model_assembler.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.model_assembler.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.model_assembler.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- vehicle_systems.model_assembler.TankPartNames - **DECLARES_METHOD** -> vehicle_systems.model_assembler.TankPartNames.getIdx (Runtime class dictionary)
- vehicle_systems.model_assembler - **IMPORTS** -> math_utils (Runtime module namespace reference)
- vehicle_systems.model_assembler - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicle_systems.model_assembler.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- vehicle_systems.model_assembler.range - **DECLARES_METHOD** -> vehicle_systems.model_assembler.range.count (Runtime class dictionary)
- vehicle_systems.model_assembler.range - **DECLARES_METHOD** -> vehicle_systems.model_assembler.range.index (Runtime class dictionary)
- vehicle_systems.model_assembler.range - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.range.stop (Runtime property descriptor)
- vehicle_systems.model_assembler.range - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.range.start (Runtime property descriptor)
- vehicle_systems.model_assembler.range - **DECLARES_PROPERTY** -> vehicle_systems.model_assembler.range.step (Runtime property descriptor)
- vehicle_systems.model_assembler.range - **DECLARES_METHOD** -> vehicle_systems.model_assembler.range._newrange__getitem_slice (Runtime class dictionary)