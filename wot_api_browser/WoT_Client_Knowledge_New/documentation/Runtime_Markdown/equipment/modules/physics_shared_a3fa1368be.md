# physics_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/physics_shared
- **Objects:** 235
- **Updated:** 2026-12-02 11:22:28

## Objects

### physics_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/physics_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 159, 
  "attribute_names": [
    "ALLOWED_PENETRATION", 
    "ANCHOR_CONST_FRACTION", 
    "ANCHOR_MAX_REACTION_FACTOR", 
    "ANCHOR_VEL_FACTOR", 
    "ARENA_BOUNDS_FRICTION_HOR", 
    "ARENA_BOUNDS_FRICTION_VERT", 
    "Any", 
    "BODY_HEIGHT", 
    "BigWorld", 
    "CLEARANCE", 
    "CLEARANCE_MAX", 
    "CLEARANCE_MIN", 
    "CLEARANCE_RATIO_LONG", 
    "CLEARANCE_TO_LENGTH_MAX", 
    "CLEARANCE_TO_LENGTH_MIN", 
    "CMY_MAX", 
    "CMY_MID", 
    "CMY_MIN", 
    "CONTACT_ENERGY_POW", 
    "CONTACT_ENERGY_POW2", 
    "CONTACT_FRICTION_DESTRUCTIBLES", 
    "CONTACT_FRICTION_EXTRA", 
    "CONTACT_FRICTION_STATICS", 
    "CONTACT_FRICTION_TERRAIN", 
    "CONTACT_FRICTION_VEHICLES", 
    "CONTACT_PENETRATION", 
    "DYN_RATIO_MAX", 
    "DYN_RATIO_MID", 
    "DYN_RATIO_MIN", 
    "ENGINE_RADIUS", 
    "FREEZE_ACCEL_EPSILON", 
    "FREEZE_ANG_ACCEL_EPSILON", 
    "FREEZE_ANG_VEL_EPSILON", 
    "FREEZE_VEL_EPSILON", 
    "FRICTION_RATIO", 
    "G", 
    "GRAVITY_FACTOR", 
    "GRAVITY_FACTOR_SCALED", 
    "HALF_SERVER_TICK", 
    "HARD_RATIO_MAX", 
    "HARD_RATIO_MIN", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "KMH_TO_MS", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MID_SOLVING_ITERATIONS", 
    "Math", 
    "NUM_ITERATIONS", 
    "NUM_ITERATIONS_ACCURATE", 
    "NUM_SPRINGS_LONG", 
    "NUM_SPRINGS_NORMAL", 
    "NUM_SUBSTEPS", 
    "NUM_SUBSTEPS_IN_DETAILED_MODE", 
    "NUM_SUBSTEPS_IN_STANDARD_MODE", 
    "PHYSICAL_INF", 
    "RESTITUTION", 
    "ROLLER_CONTACT_IGNORE_ANGLE", 
    "ROLLER_FRICTION_ANGLE_MAX", 
    "ROLLER_FRICTION_ANGLE_MIN", 
    "ROLLER_FRICTION_GAIN_MAX", 
    "ROLLER_FRICTION_GAIN_MIN", 
    "ROLLER_HORIZONTAL_SURFACE_ANGLE", 
    "ROLLER_REACTION_COEFF_FOR_STATIC", 
    "SERVER_TICK_LENGTH", 
    "SHOT_PREDICTION_BUFFER", 
    "SIDE_MOVEMENT_THRESHOLD", 
    "SLOPE_FRICTION_FUNC_DEF", 
    "SLOPE_FRICTION_FUNC_VAL", 
    "SLOPE_FRICTION_MODELS_FUNC_VAL", 
    "SUSP_COMPRESSION_MAX", 
    "SUSP_COMPRESSION_MAX_MASS", 
    "SUSP_COMPRESSION_MIN", 
    "SUSP_COMPRESSION_MIN_MASS", 
    "TRACKS_PENETRATION", 
    "TRACK_LENGTH_MAX", 
    "TRACK_LENGTH_MIN", 
    "TRACK_SCROLL_LIMITS", 
    "USE_PSEUDO_CONTACTS", 
    "USE_SSE_SOLVER_IN_DETAILED_MODE", 
    "USE_SSE_SOLVER_IN_STANDARD_MODE", 
    "VEHICLE_ON_BODY_DEFAULT_FRICTION", 
    "VEHICLE_ON_OBSTACLE_COLLISION_BOX_MIN_HEIGHT", 
    "VEHICLE_PHYSICS_TYPE", 
    "VehicleDescrType", 
    "VehicleDescriptor", 
    "WARMSTARTING_THRESHOLD", 
    "WARMSTARTING_VEHICLE_STATICS", 
    "WARMSTARTING_VEHICLE_VEHICLE", 
    "WEIGHT_SCALE", 
    "WIDTH_LONG", 
    "WIDTH_VERY_LONG", 
    "ZERO_VECTOR3", 
    "_ABSOLUTE_SPEED_LIMIT", 
    "_ALLOWER_RPM_EXCESS_UNBOUNDED", 
    "_DEFAULT_FAKE_GEARBOX_SETTINGS", 
    "_LOG_INIT_PARAMS", 
    "_SIMULATION_Y_BOUND", 
    "_clamp", 
    "_computeCenterOfMassShift", 
    "_computeHardRatio", 
    "_computeSuspCompression", 
    "_computeTrackLength", 
    "_cosDeg", 
    "_powerCurve", 
    "_sinDeg", 
    "absolute_import", 
    "applyRotationAndPowerFactors", 
    "applyVehDescrMiscFactors", 
    "collections", 
    "computeBarrelLocalPoint", 
    "configureModelShapePhysics", 
    "configurePhysics", 
    "configurePhysicsMode", 
    "copy", 
    "decodeRestrictedValueFromUint", 
    "decodeTrackScrolling", 
    "division", 
    "encodeRestrictedValueToUint", 
    "encodeTrackScrolling", 
    "g_confUpdaters", 
    "getAppliedGravityMultiplier", 
    "getDeafultVehicleModelXPhysicsCfg", 
    "getDefaultChassisXPhysicsCfg", 
    "getDefaultTankVehicleXPhysicsShapeCfg", 
    "getDefaultTankXPhysicsCfg", 
    "getDefaultVehicleXPhysicsCfg", 
    "getDefaultVehicleXPhysicsShapeCfg", 
    "getDefaultWheeledChassisXPhysicsCfg", 
    "getDefaultWheeledTechXPhysicsCfg", 
    "getDefaultWheeledVehicleModelXPhysicsCfg", 
    "getDefaultWheeledVehicleXPhysicsShapeCfg", 
    "getShootTimeCorrection", 
    "getShotPredictionWindow", 
    "init", 
    "initVehiclePhysicsClient", 
    "initVehiclePhysicsEditor", 
    "initVehiclePhysicsForced", 
    "initVehiclePhysicsServer", 
    "linearInterpolate", 
    "math", 
    "setTrackBitToBitMask", 
    "updateCommonConf", 
    "updateConf", 
    "updatePhysics", 
    "updatePhysicsCfg", 
    "vehicles", 
    "viewitems", 
    "xrange"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ALLOWED_PENETRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Penetration and Ricochets, Vehicle Physics and Movement

### physics_shared.ANCHOR_CONST_FRACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ANCHOR_MAX_REACTION_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ANCHOR_VEL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ARENA_BOUNDS_FRICTION_HOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Logic

### physics_shared.ARENA_BOUNDS_FRICTION_VERT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Logic

### physics_shared.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.BODY_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CLEARANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.75

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CLEARANCE_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CLEARANCE_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.55

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CLEARANCE_RATIO_LONG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CLEARANCE_TO_LENGTH_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.112

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CLEARANCE_TO_LENGTH_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.085

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CMY_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CMY_MID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CMY_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-0.15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.CONTACT_ENERGY_POW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication, Vehicle Physics and Movement

### physics_shared.CONTACT_ENERGY_POW2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.75

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication, Vehicle Physics and Movement

### physics_shared.CONTACT_FRICTION_DESTRUCTIBLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Social Features and Communication

### physics_shared.CONTACT_FRICTION_EXTRA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Social Features and Communication

### physics_shared.CONTACT_FRICTION_STATICS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Social Features and Communication

### physics_shared.CONTACT_FRICTION_TERRAIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Maps and Environment, Social Features and Communication

### physics_shared.CONTACT_FRICTION_VEHICLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Social Features and Communication, Vehicles

### physics_shared.CONTACT_PENETRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Penetration and Ricochets, Social Features and Communication, Vehicle Physics and Movement

### physics_shared.DYN_RATIO_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

21.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.DYN_RATIO_MID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.DYN_RATIO_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ENGINE_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.02

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.FREEZE_ACCEL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.FREEZE_ANG_ACCEL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.35

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.FREEZE_ANG_VEL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.06

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.FREEZE_VEL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.FRICTION_RATIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.G

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9.81

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.GRAVITY_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells, Vehicle Physics and Movement

### physics_shared.GRAVITY_FACTOR_SCALED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.00125

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells, Vehicle Physics and Movement

### physics_shared.HALF_SERVER_TICK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicle Physics and Movement

### physics_shared.HARD_RATIO_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.52

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.HARD_RATIO_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Vehicle Physics and Movement

### physics_shared.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.KMH_TO_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.27778

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicle Physics and Movement

### physics_shared.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicle Physics and Movement

### physics_shared.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.MID_SOLVING_ITERATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.NUM_ITERATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.NUM_ITERATIONS_ACCURATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.NUM_SPRINGS_LONG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.NUM_SPRINGS_NORMAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.NUM_SUBSTEPS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.NUM_SUBSTEPS_IN_DETAILED_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Physics and Movement

### physics_shared.NUM_SUBSTEPS_IN_STANDARD_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Physics and Movement

### physics_shared.PHYSICAL_INF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.RESTITUTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ROLLER_CONTACT_IGNORE_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Vehicle Physics and Movement

### physics_shared.ROLLER_FRICTION_ANGLE_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

45.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ROLLER_FRICTION_ANGLE_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ROLLER_FRICTION_GAIN_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ROLLER_FRICTION_GAIN_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ROLLER_HORIZONTAL_SURFACE_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.ROLLER_REACTION_COEFF_FOR_STATIC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicle Physics and Movement

### physics_shared.SHOT_PREDICTION_BUFFER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.SIDE_MOVEMENT_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.005

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.SUSP_COMPRESSION_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.88

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.SUSP_COMPRESSION_MAX_MASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.SUSP_COMPRESSION_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.85

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.SUSP_COMPRESSION_MIN_MASS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.TRACKS_PENETRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Penetration and Ricochets

### physics_shared.TRACK_LENGTH_MAX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.TRACK_LENGTH_MIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.USE_PSEUDO_CONTACTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication, Vehicle Physics and Movement

### physics_shared.USE_SSE_SOLVER_IN_DETAILED_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Physics and Movement

### physics_shared.USE_SSE_SOLVER_IN_STANDARD_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Physics and Movement

### physics_shared.VEHICLE_ON_BODY_DEFAULT_FRICTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement, Vehicles

### physics_shared.VEHICLE_ON_OBSTACLE_COLLISION_BOX_MIN_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.VEHICLE_PHYSICS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "TANK", 
    "WHEELED_TECH"
  ], 
  "bases": []
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.VehicleDescrType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevicesLayouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__computeWeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Visual Effects, Python API and Object Model

### physics_shared.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__installGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### physics_shared.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turrets, chassis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunID, turretPositionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hullDescr, callable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Client-Server Communication, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunShotPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, turretPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, XML and Game Configuration, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor._rebuildOptDevSlotsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor._updateSupplySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.activeGunShotIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.activeGunShotPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.activeTurretPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.applyDescrModifyAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.applyModificationsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.applyOptDevFactorsForAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, factors, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### physics_shared.VehicleDescriptor.boundingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.chassisCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Python API and Object Model, XML and Game Configuration

### physics_shared.VehicleDescriptor.clipReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.computeBaseInvisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crewFactor, camouflageId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Detection and Visibility, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.customRoleSlotTypeId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.defaultMaxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.getComponentsByType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### physics_shared.VehicleDescriptor.getCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getHitTesterManagers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getMaxRepairCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getModificationsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getOptDevSupplySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getPostProgressionDynAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.getPostProgressionModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Progression and Economy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.getShot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.gunReloadExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.hasAutoSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.hasBurnout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasBurst

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasDualAccuracy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.hasHydraulicChassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Python API and Object Model, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasRocketAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Python API and Object Model, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasSiegeMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Python API and Object Model, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasStagedJetBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasTurboshaftEngine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.hasWheeledDash

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.installComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### physics_shared.VehicleDescriptor.installCustomRoleSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.installEnhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.installModifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.installOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.installOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### physics_shared.VehicleDescriptor.installTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.isAutoShootGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isDualgunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.isPitchHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Python API and Object Model, XML and Game Configuration

### physics_shared.VehicleDescriptor.isTwinGunVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isUnlimitedClipVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isWheeledOnMoveRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isWheeledVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.isYawHullAimingAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.iterOptDevsWithSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.keepPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Damage and Destruction, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.maxHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.mayInstallComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Python API and Object Model

### physics_shared.VehicleDescriptor.mayInstallOptDevsSequence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevSequence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.mayInstallOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### physics_shared.VehicleDescriptor.mayInstallTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Turrets and Guns, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.maySwapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### physics_shared.VehicleDescriptor.minHullAimingPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Aiming and Accuracy, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.modifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.prerequisites

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.rebuildAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.removeOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### physics_shared.VehicleDescriptor.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.rollingFriction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement, Python API and Object Model, XML and Game Configuration

### physics_shared.VehicleDescriptor.setCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, camouflageID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicle Customization, Vehicles, Detection and Visibility, Python API and Object Model

### physics_shared.VehicleDescriptor.setPlayerEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, emblemID, startTime, durationDays)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Python API and Object Model, Vehicle Physics and Movement, XML and Game Configuration

### physics_shared.VehicleDescriptor.setPlayerInscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, inscriptionID, startTime, durationDays, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Vehicle Customization, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.shootExtraName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles, Localization and Text, Python API and Object Model, Vehicle Physics and Movement

### physics_shared.VehicleDescriptor.swapOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "physics_shared.VehicleDescriptor"
}

**Additional Topics:** Vehicles

### physics_shared.WARMSTARTING_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.WARMSTARTING_VEHICLE_STATICS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.WARMSTARTING_VEHICLE_VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.WEIGHT_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.WIDTH_LONG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.WIDTH_VERY_LONG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._ABSOLUTE_SPEED_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._ALLOWER_RPM_EXCESS_UNBOUNDED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._LOG_INIT_PARAMS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._SIMULATION_Y_BOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minBound, arg, maxBound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._computeCenterOfMassShift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mass, enginePower)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._computeHardRatio

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clearance, length)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._computeSuspCompression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._computeTrackLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clearance, length)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._cosDeg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (angle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._powerCurve

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arg, argMin, argMid, argMax, valMin, valMid, valMax)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared._sinDeg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (angle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.applyRotationAndPowerFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.applyVehDescrMiscFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeDescr, mode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.computeBarrelLocalPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, turretYaw, gunPitch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.configureModelShapePhysics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg, typeDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Vehicle Physics and Movement

### physics_shared.configurePhysics

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (physics, baseCfg, typeDescr, gravityFactor, updateSiegeModeFromCfg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Physics and Movement

### physics_shared.configurePhysicsMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg, typeDesc, gravityFactor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, Vehicle Physics and Movement

### physics_shared.decodeRestrictedValueFromUint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code, bits, minBound, maxBound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.decodeTrackScrolling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.encodeRestrictedValueToUint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (angle, bits, minBound, maxBound)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.encodeTrackScrolling

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (leftScroll, rightScroll)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.getAppliedGravityMultiplier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (physics, typeDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Vehicle Physics and Movement

### physics_shared.getDeafultVehicleModelXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles, Vehicle Physics and Movement

### physics_shared.getDefaultChassisXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.getDefaultTankVehicleXPhysicsShapeCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.getDefaultTankXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.getDefaultVehicleXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.getDefaultVehicleXPhysicsShapeCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.getDefaultWheeledChassisXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.getDefaultWheeledTechXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.getDefaultWheeledVehicleModelXPhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles, Vehicle Physics and Movement

### physics_shared.getDefaultWheeledVehicleXPhysicsShapeCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.getShootTimeCorrection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roundTripTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.getShotPredictionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roundTripTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### physics_shared.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.initVehiclePhysicsClient

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (physics, typeDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### physics_shared.initVehiclePhysicsEditor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (physics, typeDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.initVehiclePhysicsForced

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (physics, typeDesc, forcedCfg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Vehicle Physics and Movement

### physics_shared.initVehiclePhysicsServer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (physics, typeDesc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicles, Vehicle Physics and Movement

### physics_shared.linearInterpolate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arg, argMin, argMax, valMin, valMax)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.setTrackBitToBitMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bitMask, trackPairIdx, isLeft)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.updateCommonConf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.updateConf

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.updatePhysics

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.updatePhysicsCfg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseCfg, typeDesc, cfg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### physics_shared.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### physics_shared.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

## Relationships

- physics_shared.VehicleDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installTurret (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasBurst (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getShot (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.maxHealth (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installComponent (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.modifications (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.objectSlots (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getCost (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installModifications (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.role (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.hasTag (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.prerequisites (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.getDevices (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- physics_shared.VehicleDescriptor - **DECLARES_METHOD** -> physics_shared.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- physics_shared.VehicleDescriptor - **DECLARES_PROPERTY** -> physics_shared.VehicleDescriptor.hasCharge (Runtime property descriptor)
- physics_shared - **IMPORTS** -> Math (Runtime module namespace reference)
- physics_shared - **IMPORTS** -> collections (Runtime module namespace reference)
- physics_shared - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- physics_shared - **IMPORTS** -> copy (Runtime module namespace reference)
- physics_shared.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- physics_shared - **IMPORTS** -> math (Runtime module namespace reference)
- physics_shared - **IMPORTS** -> items.vehicles (Runtime module namespace reference)